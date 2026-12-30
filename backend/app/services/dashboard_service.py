from typing import Optional, List, Dict, Any
from uuid import UUID
from datetime import date, datetime, timedelta
import calendar
from sqlalchemy.orm import Session
from sqlalchemy import and_, select, or_
from fastapi import HTTPException, status

from app.models.company import Company
from app.models.engineer import Engineer
from app.models.schedule import Schedule
from app.models.visa import Visa
from app.models.travel import Travel
from app.schemas.dashboard import (
    DashboardMetricsResponse,
    KPIStats,
    DeploymentTrendMonth,
    StatusDistributionItem,
    CountryDistributionItem,
    RecentActivityItem,
    ActionChecklistItem,
    ActiveFabsSummaryResponse,
    FabSummaryItem,
)

def get_dashboard_metrics(
    db: Session,
    company_id: Optional[UUID] = None,
    company_ids: Optional[List[UUID]] = None,
    site_ids: Optional[List[UUID]] = None,
    include_unassigned_vishay: bool = False,
) -> DashboardMetricsResponse:
    """
    Compute operational dashboard metrics backed by real PostgreSQL data.
    Supports single company_id, list of company_ids, or Master All Data (None).
    """
    today = date.today()

    target_cids = company_ids
    if target_cids is None and company_id is not None:
        target_cids = [company_id]

    # 1. Base Queries with Company Filtering
    eng_stmt = select(Engineer)
    sch_stmt = select(Schedule).join(Engineer, Schedule.engineer_id == Engineer.engineer_id)
    visa_stmt = select(Visa).join(Engineer, Visa.engineer_id == Engineer.engineer_id)
    trv_stmt = select(Travel).join(Schedule, Travel.schedule_id == Schedule.schedule_id).join(Engineer, Schedule.engineer_id == Engineer.engineer_id)

    if target_cids is not None:
        eng_stmt = eng_stmt.where(Engineer.company_id.in_(target_cids))
        sch_stmt = sch_stmt.where(Engineer.company_id.in_(target_cids))
        visa_stmt = visa_stmt.where(Engineer.company_id.in_(target_cids))
        trv_stmt = trv_stmt.where(Engineer.company_id.in_(target_cids))

    from app.services.auth_service import get_vishay_company_ids
    vishay_company_ids = get_vishay_company_ids(db, list(target_cids) if target_cids is not None else None)
    if vishay_company_ids and site_ids is not None:
        engineer_site_scope = or_(
            ~Engineer.company_id.in_(vishay_company_ids),
            Engineer.primary_site_id.in_(site_ids),
            Engineer.engineer_id.in_(
                select(Schedule.engineer_id).where(Schedule.site_id.in_(site_ids))
            ),
        )
        if include_unassigned_vishay:
            engineer_site_scope = or_(
                engineer_site_scope,
                Engineer.primary_site_id.is_(None),
            )
        schedule_site_scope = or_(
            ~Engineer.company_id.in_(vishay_company_ids),
            Schedule.site_id.in_(site_ids),
        )
        if include_unassigned_vishay:
            schedule_site_scope = or_(
                schedule_site_scope,
                and_(
                    Engineer.company_id.in_(vishay_company_ids),
                    Schedule.site_id.is_(None),
                ),
            )
        eng_stmt = eng_stmt.where(engineer_site_scope)
        sch_stmt = sch_stmt.where(schedule_site_scope)
        visa_stmt = visa_stmt.where(engineer_site_scope)
        trv_stmt = trv_stmt.where(schedule_site_scope)

    engineers = list(db.scalars(eng_stmt).all())
    schedules = list(db.scalars(sch_stmt).all())
    visas = list(db.scalars(visa_stmt).all())
    travels = list(db.scalars(trv_stmt).all())

    # 3. KPI Computations
    total_engineers = len(engineers)

    def is_pto_schedule(s) -> bool:
        stype = (s.support_type or '').strip().lower()
        remarks = (s.remarks or '').strip().lower()
        return 'pto' in stype or 'loa' in stype or 'pto' in remarks or 'loa' in remarks

    # Active non-PTO / non-LOA / non-cancelled deployment engineer IDs
    active_sched_eng_ids = set()
    for s in schedules:
        if (s.schedule_status or '').strip().lower() == 'cancelled':
            continue
        if is_pto_schedule(s):
            continue
        if s.start_date is not None and s.start_date <= today and (s.end_date is None or s.end_date >= today):
            active_sched_eng_ids.add(s.engineer_id)

    deployed_engineers = sum(1 for e in engineers if e.engineer_id in active_sched_eng_ids)
    utilization_rate = round((deployed_engineers / total_engineers * 100), 1) if total_engineers > 0 else 0.0

    from app.services.company_settings_service import get_or_create_company_settings
    visa_days = 30
    if company_id:
        cs = get_or_create_company_settings(db, company_id)
        visa_days = cs.visa_expiration_days
    elif target_cids and len(target_cids) == 1:
        cs = get_or_create_company_settings(db, target_cids[0])
        visa_days = cs.visa_expiration_days

    # Upcoming Travel: connect directly to schedules starting within the next 2 months (60 days), excluding PTO & Cancelled
    two_months_ahead = today + timedelta(days=60)
    upcoming_travel_schedules = [
        s for s in schedules
        if not is_pto_schedule(s)
        and (s.schedule_status or '').strip().lower() != 'cancelled'
        and s.start_date is not None
        and today <= s.start_date <= two_months_ahead
    ]
    upcoming_travel_count = len(upcoming_travel_schedules)
    
    visa_threshold_date = today + timedelta(days=visa_days)
    expiring_visas_count = sum(
        1 for v in visas 
        if v.visa_end_date is not None and (today <= v.visa_end_date <= visa_threshold_date or v.visa_end_date < today)
    )

    active_projects_count = 0
    active_fab_keys = set()
    engineers_on_fabs = set()
    ignored_fab_values = {'', 'n/a', 'na', 'none', '-', 'tbd', 'unknown', 'null'}

    for s in schedules:
        if (s.schedule_status or '').strip().lower() == 'cancelled':
            continue
        if is_pto_schedule(s):
            continue
        is_active = (
            s.start_date is not None
            and s.start_date <= today
            and (s.end_date is None or s.end_date >= today)
        )
        if not is_active:
            continue

        active_projects_count += 1

        raw_fab = (s.fab_site or '').strip().lower()
        raw_city = (s.fab_city or '').strip().lower()
        fab_key = None
        if raw_fab and raw_fab not in ignored_fab_values:
            fab_key = ('fab_site', raw_fab)
        elif getattr(s, 'site_id', None) is not None:
            fab_key = ('site_id', str(s.site_id))
        elif raw_city and raw_city not in ignored_fab_values:
            fab_key = ('fab_city', raw_city)

        if fab_key is not None:
            active_fab_keys.add(fab_key)
            engineers_on_fabs.add(s.engineer_id)

    distinct_fabs_count = len(active_fab_keys)
    engineers_on_fabs_count = len(engineers_on_fabs)

    kpi = KPIStats(
        total_engineers=total_engineers,
        deployed_engineers=deployed_engineers,
        utilization_rate=utilization_rate,
        upcoming_travel_count=upcoming_travel_count,
        expiring_visas_count=expiring_visas_count,
        active_projects_count=active_projects_count,
        distinct_fabs_count=distinct_fabs_count,
        engineers_on_fabs_count=engineers_on_fabs_count,
    )

    # 4. Dynamic 6-Month Deployment Trend (from 3 months ago to 2 months ahead)
    deployment_trend: List[DeploymentTrendMonth] = []
    
    # Generate 6 months centered around today
    curr_y, curr_m = today.year, today.month
    month_offsets = [-3, -2, -1, 0, 1, 2]
    
    for offset in month_offsets:
        target_m = curr_m + offset
        target_y = curr_y
        while target_m < 1:
            target_m += 12
            target_y -= 1
        while target_m > 12:
            target_m -= 12
            target_y += 1

        last_day = calendar.monthrange(target_y, target_m)[1]
        m_start = date(target_y, target_m, 1)
        m_end = date(target_y, target_m, last_day)
        m_name = calendar.month_abbr[target_m]

        deployed_cnt = 0
        active_cnt = 0
        on_leave_cnt = 0

        for s in schedules:
            if (s.schedule_status or '').strip().lower() == 'cancelled':
                continue
            if s.start_date is None:
                continue
            if s.start_date <= m_end and (s.end_date is None or s.end_date >= m_start):
                stype = (s.support_type or '').lower()
                remarks_l = (s.remarks or '').lower()
                if is_pto_schedule(s) or 'leave' in stype or 'leave' in remarks_l:
                    on_leave_cnt += 1
                elif 'deployment' in stype or 'install' in stype or 'support' in stype:
                    deployed_cnt += 1
                else:
                    active_cnt += 1

        deployment_trend.append(DeploymentTrendMonth(
            month=m_name,
            Deployed=deployed_cnt,
            Active=active_cnt,
            OnLeave=on_leave_cnt
        ))

    # 5. Status Distribution Computation
    deployed_status = 0
    free_status = 0
    pto_status = 0

    for eng in engineers:
        active_s = next(
            (
                s for s in schedules 
                if s.engineer_id == eng.engineer_id 
                and s.start_date <= today 
                and (s.end_date is None or s.end_date >= today)
                and (s.schedule_status is None or s.schedule_status != 'Completed')
            ),
            None
        )
        if active_s:
            stype = (active_s.support_type or '').lower()
            if 'pto' in stype or 'loa' in stype or 'leave' in stype:
                pto_status += 1
            else:
                # Any ongoing non-PTO schedule represents an active deployment
                # for workforce distribution, regardless of support_type text.
                deployed_status += 1
        else:
            status_lower = (eng.status or '').lower()
            if 'leave' in status_lower or 'pto' in status_lower:
                pto_status += 1
            elif 'deployed' in status_lower:
                deployed_status += 1
            else:
                # No active ongoing schedule today -> Free / Unassigned
                free_status += 1

    status_distribution = [
        StatusDistributionItem(name="Deployed", value=deployed_status, color="#10B981"),
        StatusDistributionItem(name="Idle", value=free_status, color="#3B82F6"),
        StatusDistributionItem(name="PTO", value=pto_status, color="#F59E0B")
    ]

    # 6. Engineer Location / Country Distribution Computation
    # Business Logic:
    # 1. For each engineer in selected company, check for an ongoing schedule (start_date <= today <= end_date)
    # 2. If multiple ongoing schedules, take the one with the most recent start_date
    # 3. If ongoing schedule exists, country = schedule.country
    # 4. If no ongoing schedule, fallback country = "India"
    country_counts: Dict[str, int] = {}

    for eng in engineers:
        active_scheds = [
            s for s in schedules 
            if s.engineer_id == eng.engineer_id 
            and s.start_date <= today 
            and (s.end_date is None or s.end_date >= today)
        ]

        if active_scheds:
            # Sort by start_date descending to take the most recent
            active_scheds.sort(key=lambda s: s.start_date, reverse=True)
            chosen_country = (active_scheds[0].country or "").strip()
            if not chosen_country or chosen_country.lower() in ("none", "null", "unknown"):
                chosen_country = "India"
        else:
            chosen_country = "India"

        country_counts[chosen_country] = country_counts.get(chosen_country, 0) + 1

    # Sort countries descending by engineer count
    sorted_country_counts = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)
    country_distribution: List[CountryDistributionItem] = [
        CountryDistributionItem(name=c_name, value=count)
        for c_name, count in sorted_country_counts
    ]

    # 7. Recent Activity Items
    recent_activity: List[RecentActivityItem] = []
    for idx, eng in enumerate(engineers[:3]):
        recent_activity.append(RecentActivityItem(
            id=str(eng.engineer_id),
            name=eng.engineer_name,
            avatarUrl=f"https://images.unsplash.com/photo-{1534528741775 + idx * 1000}?w=120&auto=format&fit=crop&q=80",
            assignedSite=eng.goes_by or "Fab Site",
            primaryTool=eng.primary_tool_type or "Semiconductor Tool",
            country=eng.level or "L3 Engineer",
            timeAgo=f"{(idx + 1) * 2}h ago"
        ))

    # 8. Pending Action Checklist Items
    action_checklist: List[ActionChecklistItem] = []

    for v in visas:
        if v.visa_end_date is not None and v.visa_end_date <= visa_threshold_date:
            days_left = (v.visa_end_date - today).days
            eng = db.get(Engineer, v.engineer_id)
            eng_name = eng.engineer_name if eng else "Engineer"
            days_text = f"Expires in {days_left} Days" if days_left >= 0 else "Expired"
            action_checklist.append(ActionChecklistItem(
                id=f"visa-{v.visa_id}",
                type="visa",
                title=f"Submit {v.country} {v.visa_type or 'Visa'} Renewal for {eng_name}",
                subtitle=days_text,
                actionText="Review",
                targetRoute="/visa"
            ))

    eng_map = {e.engineer_id: e for e in engineers}
    for s in sorted(upcoming_travel_schedules, key=lambda x: x.start_date)[:10]:
        dest = ", ".join(p for p in [s.fab_site, s.fab_city, s.country] if p) or "Field Assignment"
        days_away = (s.start_date - today).days
        eng_obj = eng_map.get(s.engineer_id)
        eng_name = eng_obj.engineer_name if eng_obj else "Engineer"
        action_checklist.append(ActionChecklistItem(
            id=f"travel-sch-{s.schedule_id}",
            type="travel",
            title=f"Upcoming Deployment: {eng_name} → {dest}",
            subtitle=f"Starts {s.start_date.strftime('%b %d, %Y')} ({days_away}d away) • Check documents",
            actionText="Review",
            targetRoute="/travel-upcoming"
        ))

    return DashboardMetricsResponse(
        kpi=kpi,
        deployment_trend=deployment_trend,
        status_distribution=status_distribution,
        country_distribution=country_distribution,
        recent_activity=recent_activity,
        action_checklist=action_checklist
    )


def get_active_fabs_summary(
    db: Session,
    company_ids: Optional[List[UUID]] = None,
    site_ids: Optional[List[UUID]] = None,
    include_unassigned_vishay: bool = False,
) -> ActiveFabsSummaryResponse:
    """
    Aggregate all distinct fabs from schedules (respecting company/site scope),
    including total vs active deployments and distinct engineers per fab.
    """
    today = date.today()
    s_stmt = select(Schedule).join(Engineer, Schedule.engineer_id == Engineer.engineer_id)

    if company_ids is not None:
        if len(company_ids) == 0:
            return ActiveFabsSummaryResponse(
                total_fabs=0,
                active_fabs=0,
                total_deployments=0,
                active_deployments=0,
                total_distinct_engineers=0,
                fabs=[],
            )
        s_stmt = s_stmt.where(Engineer.company_id.in_(company_ids))
        from app.services.auth_service import get_vishay_company_ids
        vishay_cids = get_vishay_company_ids(db, list(company_ids))
        if vishay_cids and site_ids is not None:
            if len(site_ids) == 0 and not include_unassigned_vishay:
                s_stmt = s_stmt.where(~Engineer.company_id.in_(vishay_cids))
            else:
                if include_unassigned_vishay:
                    vishay_cond = and_(
                        Engineer.company_id.in_(vishay_cids),
                        or_(Schedule.site_id.in_(site_ids), Schedule.site_id.is_(None)),
                    )
                else:
                    vishay_cond = and_(
                        Engineer.company_id.in_(vishay_cids),
                        Schedule.site_id.in_(site_ids),
                    )
                s_stmt = s_stmt.where(
                    or_(~Engineer.company_id.in_(vishay_cids), vishay_cond)
                )

    schedules = list(db.scalars(s_stmt).all())
    ignored_fab_values = {'', 'n/a', 'na', 'none', '-', 'tbd', 'unknown', 'null'}

    def is_pto_schedule(s) -> bool:
        stype = (s.support_type or '').strip().lower()
        remarks = (s.remarks or '').strip().lower()
        return 'pto' in stype or 'loa' in stype or 'pto' in remarks or 'loa' in remarks

    fab_buckets: Dict[str, Dict[str, Any]] = {}
    all_distinct_engineers = set()
    total_deployments = 0
    active_deployments_total = 0

    for s in schedules:
        if is_pto_schedule(s):
            continue
        if (s.schedule_status or '').strip().lower() == 'cancelled':
            continue

        raw_fab_display = (s.fab_site or '').strip()
        raw_fab = raw_fab_display.lower()
        raw_city_display = (s.fab_city or '').strip()
        raw_city = raw_city_display.lower()

        if raw_fab and raw_fab not in ignored_fab_values:
            fab_key = f"fab_site:{raw_fab}"
            fab_name = raw_fab_display
        elif getattr(s, 'site_id', None) is not None:
            fab_key = f"site_id:{s.site_id}"
            fab_name = raw_fab_display or raw_city_display or f"Site {str(s.site_id)[:8]}"
        elif raw_city and raw_city not in ignored_fab_values:
            fab_key = f"fab_city:{raw_city}"
            fab_name = raw_city_display
        else:
            continue

        is_active = (
            s.schedule_status in ('Active Assignment', 'Active')
            or (
                s.start_date is not None
                and s.start_date <= today
                and (s.end_date is None or s.end_date >= today)
            )
        )

        if fab_key not in fab_buckets:
            fab_buckets[fab_key] = {
                "fab_key": fab_key,
                "fab_name": fab_name,
                "country": (s.country or '').strip() or None,
                "fab_city": raw_city_display or None,
                "total_deployments": 0,
                "active_deployments": 0,
                "engineers": set(),
                "active_engineers": set(),
            }

        bucket = fab_buckets[fab_key]
        if not bucket["country"] and s.country:
            bucket["country"] = s.country.strip()
        if not bucket["fab_city"] and raw_city_display:
            bucket["fab_city"] = raw_city_display

        bucket["total_deployments"] += 1
        bucket["engineers"].add(s.engineer_id)
        all_distinct_engineers.add(s.engineer_id)
        total_deployments += 1

        if is_active:
            bucket["active_deployments"] += 1
            bucket["active_engineers"].add(s.engineer_id)
            active_deployments_total += 1

    fab_items = [
        FabSummaryItem(
            fab_key=b["fab_key"],
            fab_name=b["fab_name"],
            country=b["country"],
            fab_city=b["fab_city"],
            total_deployments=b["total_deployments"],
            active_deployments=b["active_deployments"],
            distinct_engineers=len(b["engineers"]),
            active_distinct_engineers=len(b["active_engineers"]),
            is_active=b["active_deployments"] > 0,
        )
        for b in fab_buckets.values()
    ]
    fab_items.sort(key=lambda x: (not x.is_active, -x.active_deployments, -x.total_deployments, x.fab_name.lower()))

    return ActiveFabsSummaryResponse(
        total_fabs=len(fab_items),
        active_fabs=sum(1 for f in fab_items if f.is_active),
        total_deployments=total_deployments,
        active_deployments=active_deployments_total,
        total_distinct_engineers=len(all_distinct_engineers),
        fabs=fab_items,
    )
