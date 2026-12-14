from typing import Optional, List
from uuid import UUID
from datetime import date, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from fastapi import HTTPException, status

from app.models.company import Company
from app.models.engineer import Engineer
from app.models.schedule import Schedule
from app.models.visa import Visa
from app.models.travel import Travel
from app.models.performance import Performance
from app.models.leave import Leave
from app.models.missed_schedule import MissedSchedule
from app.models.skill import Skill
from app.schemas.operational import OperationalAlert
from app.services.company_settings_service import get_or_create_company_settings

def get_company_operational_alerts(db: Session, company_id: Optional[UUID] = None, site_ids: Optional[List[UUID]] = None) -> List[OperationalAlert]:
    """
    Derive deterministic operational alerts and exceptions for a company (or Master All Data).
    Strictly prioritizes alerts into P1 Critical, P2 High, P3 Medium, and P4 Routine tiers,
    classifying into exceptions, reminders, and validation notices.
    """
    today = date.today()

    if company_id is not None:
        if not isinstance(company_id, (list, set, tuple)):
            company = db.get(Company, company_id)
            if company is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Company not found"
                )

    from app.services.auth_service import get_vishay_company_ids
    target_company_ids = list(company_id) if isinstance(company_id, (list, set, tuple)) else ([company_id] if company_id else None)
    vishay_company_ids = get_vishay_company_ids(db, target_company_ids)

    # Fetch Companies for company_name lookup
    companies = list(db.scalars(select(Company)).all())
    comp_map = {c.company_id: c.company_name for c in companies}

    # Settings cache per company
    settings_cache = {}
    def get_comp_settings(cid: Optional[UUID]):
        if not cid:
            return None
        if cid not in settings_cache:
            settings_cache[cid] = get_or_create_company_settings(db, cid)
        return settings_cache[cid]

    # Base Queries
    eng_stmt = select(Engineer)
    sch_stmt = select(Schedule).join(Engineer, Schedule.engineer_id == Engineer.engineer_id)
    visa_stmt = select(Visa).join(Engineer, Visa.engineer_id == Engineer.engineer_id)
    trv_stmt = select(Travel).join(Schedule, Travel.schedule_id == Schedule.schedule_id).join(Engineer, Schedule.engineer_id == Engineer.engineer_id)
    perf_stmt = select(Performance).join(Schedule, Performance.schedule_id == Schedule.schedule_id).join(Engineer, Schedule.engineer_id == Engineer.engineer_id)
    leave_stmt = select(Leave).join(Engineer, Leave.engineer_id == Engineer.engineer_id)
    missed_stmt = select(MissedSchedule).join(Schedule, MissedSchedule.schedule_id == Schedule.schedule_id).join(Engineer, Schedule.engineer_id == Engineer.engineer_id)
    skill_stmt = select(Skill).join(Engineer, Skill.engineer_id == Engineer.engineer_id)

    if company_id is not None:
        if isinstance(company_id, (list, set, tuple)):
            eng_stmt = eng_stmt.where(Engineer.company_id.in_(company_id))
            sch_stmt = sch_stmt.where(Engineer.company_id.in_(company_id))
            visa_stmt = visa_stmt.where(Engineer.company_id.in_(company_id))
            trv_stmt = trv_stmt.where(Engineer.company_id.in_(company_id))
            perf_stmt = perf_stmt.where(Engineer.company_id.in_(company_id))
            leave_stmt = leave_stmt.where(Engineer.company_id.in_(company_id))
            missed_stmt = missed_stmt.where(Engineer.company_id.in_(company_id))
            skill_stmt = skill_stmt.where(Engineer.company_id.in_(company_id))
        else:
            eng_stmt = eng_stmt.where(Engineer.company_id == company_id)
            sch_stmt = sch_stmt.where(Engineer.company_id == company_id)
            visa_stmt = visa_stmt.where(Engineer.company_id == company_id)
            trv_stmt = trv_stmt.where(Engineer.company_id == company_id)
            perf_stmt = perf_stmt.where(Engineer.company_id == company_id)
            leave_stmt = leave_stmt.where(Engineer.company_id == company_id)
            missed_stmt = missed_stmt.where(Engineer.company_id == company_id)
            skill_stmt = skill_stmt.where(Engineer.company_id == company_id)

    if vishay_company_ids and site_ids is not None:
        engineer_site_scope = or_(
            ~Engineer.company_id.in_(vishay_company_ids),
            Engineer.primary_site_id.in_(site_ids),
            Engineer.engineer_id.in_(select(Schedule.engineer_id).where(Schedule.site_id.in_(site_ids))),
        )
        schedule_site_scope = or_(~Engineer.company_id.in_(vishay_company_ids), Schedule.site_id.in_(site_ids))
        eng_stmt = eng_stmt.where(engineer_site_scope)
        sch_stmt = sch_stmt.where(schedule_site_scope)
        visa_stmt = visa_stmt.where(engineer_site_scope)
        trv_stmt = trv_stmt.where(schedule_site_scope)
        perf_stmt = perf_stmt.where(schedule_site_scope)
        leave_stmt = leave_stmt.where(engineer_site_scope)
        missed_stmt = missed_stmt.where(schedule_site_scope)
        skill_stmt = skill_stmt.where(engineer_site_scope)

    engineers = list(db.scalars(eng_stmt).all())
    schedules = list(db.scalars(sch_stmt).all())
    visas = list(db.scalars(visa_stmt).all())
    travels = list(db.scalars(trv_stmt).all())
    performances = list(db.scalars(perf_stmt).all())
    leaves = list(db.scalars(leave_stmt).all())
    missed_schedules = list(db.scalars(missed_stmt).all())
    skills = list(db.scalars(skill_stmt).all())

    alerts: List[OperationalAlert] = []

    # Map lookups
    eng_map = {e.engineer_id: e for e in engineers}
    sch_travel_map = {t.schedule_id: t for t in travels}
    sch_perf_map = {p.schedule_id: p for p in performances}
    sch_missed_map = {m.schedule_id: m for m in missed_schedules}

    def get_comp_info(eng: Optional[Engineer]):
        if not eng or not eng.company_id:
            return None, None
        return str(eng.company_id), comp_map.get(eng.company_id)

    # 1. Schedule vs Leave Overlap (Notice alert for PTO during active deployment)
    for s in schedules:
        eng = eng_map.get(s.engineer_id)
        c_settings = get_comp_settings(eng.company_id) if eng else None
        if c_settings and not c_settings.leave_alerts_enabled:
            continue

        eng_leaves = [l for l in leaves if l.engineer_id == s.engineer_id]
        for l in eng_leaves:
            if l.requested_date and s.start_date:
                s_end = s.end_date or s.start_date
                if s.start_date <= l.requested_date <= s_end:
                    eng_name = eng.engineer_name if eng else "Engineer"
                    c_id, c_name = get_comp_info(eng)
                    is_active_now = s.start_date <= today <= s_end
                    alerts.append(OperationalAlert(
                        id=f"alert-leave-{s.schedule_id}-{l.leave_id}",
                        type="leave",
                        severity="warning" if is_active_now else "info",
                        priority="P2" if is_active_now else "P3",
                        alert_class="validation",
                        title="PTO Requested During Active Deployment",
                        message=f"PTO requested on {l.requested_date} for {eng_name} during active deployment ({s.start_date} to {s.end_date or 'ongoing'}).",
                        engineer_id=str(s.engineer_id),
                        schedule_id=str(s.schedule_id),
                        company_id=c_id,
                        company_name=c_name
                    ))

    # 2. Schedule vs Schedule Overlap per Engineer (Controlled by deployment_alerts_enabled)
    eng_schedules_map: dict[UUID, List[Schedule]] = {}
    for s in schedules:
        eng_schedules_map.setdefault(s.engineer_id, []).append(s)

    for eng_id, sch_list in eng_schedules_map.items():
        eng = eng_map.get(eng_id)
        c_settings = get_comp_settings(eng.company_id) if eng else None
        if c_settings and not c_settings.deployment_alerts_enabled:
            continue

        if len(sch_list) > 1:
            sorted_sch = sorted(sch_list, key=lambda x: x.start_date)
            for i in range(len(sorted_sch)):
                for j in range(i + 1, len(sorted_sch)):
                    s1, s2 = sorted_sch[i], sorted_sch[j]
                    
                    s1_type = (s1.support_type or '').strip().upper()
                    s2_type = (s2.support_type or '').strip().upper()
                    if s1_type in ('PTO', 'LEAVE', 'ANNUAL PTO') or s2_type in ('PTO', 'LEAVE', 'ANNUAL PTO'):
                        continue

                    is_overlap = False
                    if s1.start_date == s2.start_date:
                        is_overlap = True
                    elif s1.end_date is not None and s1.end_date > s2.start_date:
                        is_overlap = True
                    
                    if is_overlap:
                        eng_name = eng.engineer_name if eng else "Engineer"
                        c_id, c_name = get_comp_info(eng)
                        is_active_overlap = (s1.start_date <= today <= (s1.end_date or today)) or (s2.start_date <= today <= (s2.end_date or today))
                        alerts.append(OperationalAlert(
                            id=f"alert-overlap-{s1.schedule_id}-{s2.schedule_id}",
                            type="schedule",
                            severity="critical" if is_active_overlap else "warning",
                            priority="P1" if is_active_overlap else "P2",
                            alert_class="exception",
                            title="Potential Overlapping Schedules",
                            message=f"Schedule '{s1.support_type}' ({s1.start_date} to {s1.end_date or 'ongoing'}) overlaps with schedule '{s2.support_type}' ({s2.start_date} to {s2.end_date or 'ongoing'}) for {eng_name}.",
                            engineer_id=str(eng_id),
                            schedule_id=str(s1.schedule_id),
                            company_id=c_id,
                            company_name=c_name
                        ))

    # 3. Visa & Work-Permit Validation per Schedule (Controlled by visa_alerts_enabled and visa_expiration_days)
    for s in schedules:
        eng = eng_map.get(s.engineer_id)
        c_settings = get_comp_settings(eng.company_id) if eng else None
        if c_settings and not c_settings.visa_alerts_enabled:
            continue

        visa_warning_days = c_settings.visa_expiration_days if c_settings else 30
        threshold_date = today + timedelta(days=visa_warning_days)

        eng_visas = [v for v in visas if v.engineer_id == s.engineer_id and v.country.lower() == s.country.lower()]
        eng_name = eng.engineer_name if eng else "Engineer"
        c_id, c_name = get_comp_info(eng)

        days_to_start = (s.start_date - today).days if s.start_date else 999
        is_active_or_imminent = s.start_date <= today or days_to_start <= 7

        if not eng_visas:
            alerts.append(OperationalAlert(
                id=f"alert-visa-missing-{s.schedule_id}",
                type="visa",
                severity="critical" if is_active_or_imminent else "warning",
                priority="P1" if is_active_or_imminent else "P2",
                alert_class="exception",
                title="Visa / Work-Permit Required",
                message=f"No visa or work-permit record found for {eng_name} in assignment country '{s.country}'.",
                engineer_id=str(s.engineer_id),
                schedule_id=str(s.schedule_id),
                company_id=c_id,
                company_name=c_name
            ))
        else:
            for v in eng_visas:
                permit_type = v.visa_type or "Visa / Work-Permit"
                if v.visa_end_date:
                    days_remaining = (v.visa_end_date - today).days
                    if v.visa_end_date < today:
                        alerts.append(OperationalAlert(
                            id=f"alert-visa-expired-{v.visa_id}",
                            type="visa",
                            severity="critical",
                            priority="P1",
                            alert_class="exception",
                            title=f"{permit_type} Expired",
                            message=f"{permit_type} for {eng_name} in {v.country} expired on {v.visa_end_date}.",
                            engineer_id=str(s.engineer_id),
                            schedule_id=str(s.schedule_id),
                            company_id=c_id,
                            company_name=c_name
                        ))
                    elif days_remaining <= 14:
                        alerts.append(OperationalAlert(
                            id=f"alert-visa-urgent-expiring-{v.visa_id}",
                            type="visa",
                            severity="warning",
                            priority="P2",
                            alert_class="exception",
                            title=f"Urgent {permit_type} Expiration (<14d)",
                            message=f"{permit_type} for {eng_name} in {v.country} expires in {days_remaining} day(s) on {v.visa_end_date}.",
                            engineer_id=str(s.engineer_id),
                            schedule_id=str(s.schedule_id),
                            company_id=c_id,
                            company_name=c_name
                        ))
                    elif v.visa_end_date <= threshold_date:
                        alerts.append(OperationalAlert(
                            id=f"alert-visa-expiring-soon-{v.visa_id}",
                            type="visa",
                            severity="info",
                            priority="P3",
                            alert_class="reminder",
                            title=f"Upcoming {permit_type} Renewal Reminder",
                            message=f"{permit_type} for {eng_name} in {v.country} expires in {days_remaining} day(s) on {v.visa_end_date}.",
                            engineer_id=str(s.engineer_id),
                            schedule_id=str(s.schedule_id),
                            company_id=c_id,
                            company_name=c_name
                        ))
                    elif s.end_date and v.visa_end_date < s.end_date:
                        alerts.append(OperationalAlert(
                            id=f"alert-visa-short-{v.visa_id}",
                            type="visa",
                            severity="warning",
                            priority="P2",
                            alert_class="exception",
                            title=f"{permit_type} Does Not Cover Schedule",
                            message=f"{permit_type} for {eng_name} expires on {v.visa_end_date}, before schedule completion date {s.end_date}.",
                            engineer_id=str(s.engineer_id),
                            schedule_id=str(s.schedule_id),
                            company_id=c_id,
                            company_name=c_name
                        ))

    # 4. Travel Booking Validation & Upcoming Departure Reminders (Controlled by travel_alerts_enabled)
    for s in schedules:
        eng = eng_map.get(s.engineer_id)
        c_settings = get_comp_settings(eng.company_id) if eng else None
        if c_settings and not c_settings.travel_alerts_enabled:
            continue

        eng_name = eng.engineer_name if eng else "Engineer"
        c_id, c_name = get_comp_info(eng)
        days_to_start = (s.start_date - today).days if s.start_date else 999

        if s.schedule_id not in sch_travel_map:
            # Exception if starts within 7 days or already started
            if days_to_start <= 7:
                alerts.append(OperationalAlert(
                    id=f"alert-travel-missing-{s.schedule_id}",
                    type="travel",
                    severity="critical" if days_to_start <= 3 else "warning",
                    priority="P1" if days_to_start <= 3 else "P2",
                    alert_class="exception",
                    title="Missing Travel Booking (Imminent Deployment)",
                    message=f"Deployment begins in {max(0, days_to_start)} days for {eng_name} in {s.country} ({s.fab_site or 'Fab Site'}) but no travel is arranged.",
                    engineer_id=str(s.engineer_id),
                    schedule_id=str(s.schedule_id),
                    company_id=c_id,
                    company_name=c_name
                ))
            elif days_to_start <= 30:
                alerts.append(OperationalAlert(
                    id=f"alert-travel-pending-{s.schedule_id}",
                    type="travel",
                    severity="info",
                    priority="P3",
                    alert_class="reminder",
                    title="Travel Booking Reminder",
                    message=f"Travel arrangement pending for {eng_name}'s upcoming assignment in {s.country} ({s.start_date}).",
                    engineer_id=str(s.engineer_id),
                    schedule_id=str(s.schedule_id),
                    company_id=c_id,
                    company_name=c_name
                ))
        else:
            # Check confirmed upcoming flight departure reminder
            trv = sch_travel_map[s.schedule_id]
            if trv.travel_date:
                days_to_flight = (trv.travel_date - today).days
                if 0 <= days_to_flight <= 7:
                    alerts.append(OperationalAlert(
                        id=f"alert-travel-upcoming-{trv.travel_id}",
                        type="travel",
                        severity="info",
                        priority="P3",
                        alert_class="reminder",
                        title="Upcoming Travel Departure Reminder",
                        message=f"Flight departure scheduled in {days_to_flight} day(s) ({trv.travel_date}) for {eng_name} to {s.country}.",
                        engineer_id=str(s.engineer_id),
                        schedule_id=str(s.schedule_id),
                        company_id=c_id,
                        company_name=c_name
                    ))

    # 5. Performance & Feedback Validation (Controlled by performance_alerts_enabled)
    for s in schedules:
        eng = eng_map.get(s.engineer_id)
        c_settings = get_comp_settings(eng.company_id) if eng else None
        if c_settings and not c_settings.performance_alerts_enabled:
            continue

        eng_name = eng.engineer_name if eng else "Engineer"
        c_id, c_name = get_comp_info(eng)
        if s.schedule_id not in sch_perf_map:
            if s.end_date and s.end_date < today:
                alerts.append(OperationalAlert(
                    id=f"alert-perf-missing-{s.schedule_id}",
                    type="performance",
                    severity="info",
                    priority="P3",
                    alert_class="reminder",
                    title="Deployment Performance & Feedback Pending",
                    message=f"Performance record and feedback have not been logged for {eng_name}'s completed schedule '{s.support_type}'.",
                    engineer_id=str(s.engineer_id),
                    schedule_id=str(s.schedule_id),
                    company_id=c_id,
                    company_name=c_name
                ))
        else:
            p = sch_perf_map[s.schedule_id]
            if p.escalation is True and not (p.escalation_reason or '').strip():
                alerts.append(OperationalAlert(
                    id=f"alert-perf-escalation-{p.performance_id}",
                    type="performance",
                    severity="warning",
                    priority="P2",
                    alert_class="exception",
                    title="Escalation Reason Required",
                    message=f"Performance record for {eng_name} has escalation flag active, but escalation root cause is missing.",
                    engineer_id=str(s.engineer_id),
                    schedule_id=str(s.schedule_id),
                    company_id=c_id,
                    company_name=c_name
                ))
            elif s.end_date and s.end_date < today and not (p.feedback or '').strip() and p.score is None:
                alerts.append(OperationalAlert(
                    id=f"alert-perf-feedback-empty-{p.performance_id}",
                    type="performance",
                    severity="info",
                    priority="P3",
                    alert_class="reminder",
                    title="Customer Feedback Awaiting Submission",
                    message=f"Customer feedback and rating are missing for {eng_name}'s completed deployment.",
                    engineer_id=str(s.engineer_id),
                    schedule_id=str(s.schedule_id),
                    company_id=c_id,
                    company_name=c_name
                ))

    # 6. Missed Schedule Validation (Controlled by missed_schedule_alerts_enabled)
    for s in schedules:
        eng = eng_map.get(s.engineer_id)
        c_settings = get_comp_settings(eng.company_id) if eng else None
        if c_settings and not c_settings.missed_schedule_alerts_enabled:
            continue

        if s.schedule_id in sch_missed_map:
            m = sch_missed_map[s.schedule_id]
            eng_name = eng.engineer_name if eng else "Engineer"
            c_id, c_name = get_comp_info(eng)
            alerts.append(OperationalAlert(
                id=f"alert-missed-{m.missed_schedule_id}",
                type="missed_schedule",
                severity="warning",
                priority="P2",
                alert_class="exception",
                title="Missed Schedule Reported",
                message=f"Missed schedule exception recorded for {eng_name}: {m.reason or 'Schedule delay reported'}.",
                engineer_id=str(s.engineer_id),
                schedule_id=str(s.schedule_id),
                company_id=c_id,
                company_name=c_name
            ))

    # 7. Skills Information Check
    eng_skills_map: dict[UUID, List[Skill]] = {}
    for sk in skills:
        eng_skills_map.setdefault(sk.engineer_id, []).append(sk)

    for eng in engineers:
        if eng.engineer_id not in eng_skills_map:
            c_id, c_name = get_comp_info(eng)
            alerts.append(OperationalAlert(
                id=f"alert-skills-missing-{eng.engineer_id}",
                type="skills",
                severity="info",
                priority="P4",
                alert_class="validation",
                title="Skill Matrix Unavailable",
                message=f"No skill matrix or tool certifications recorded for engineer {eng.engineer_name}.",
                engineer_id=str(eng.engineer_id),
                company_id=c_id,
                company_name=c_name
            ))

    # 8. Same-Country Pending PTO Conflict Alert (Controlled by leave_alerts_enabled)
    PTO_ALERT_THRESHOLD = 2
    pending_leaves = [l for l in leaves if (l.approval_status or '').strip().lower() == "pto requested"]
    
    country_pto_map: dict[tuple, list] = {}
    for l in pending_leaves:
        eng = eng_map.get(l.engineer_id)
        if not eng:
            continue
        c_id = eng.company_id
        c_settings = get_comp_settings(c_id)
        if c_settings and not c_settings.leave_alerts_enabled:
            continue

        eng_sch = next((s for s in schedules if s.engineer_id == l.engineer_id), None)
        cntry = eng_sch.country if (eng_sch and eng_sch.country) else (eng.country if eng.country != "No Schedule" else "General")
        
        country_pto_map.setdefault((c_id, cntry), []).append(l)

    for (c_id, cntry), pto_list in country_pto_map.items():
        if len(pto_list) >= PTO_ALERT_THRESHOLD:
            comp_name = comp_map.get(c_id, "Company")
            eng_summary = []
            for pl in pto_list:
                pl_eng = eng_map.get(pl.engineer_id)
                pl_name = pl_eng.engineer_name if pl_eng else "Engineer"
                eng_summary.append(f"{pl_name} ({pl.requested_date})")
            
            alerts.append(OperationalAlert(
                id=f"alert-pto-conflict-{c_id}-{cntry}",
                type="pto_conflict",
                severity="warning",
                priority="P2",
                alert_class="exception",
                title="Multiple Concurrent PTO Requests",
                message=f"{len(pto_list)} engineers are requesting PTO in {cntry}: {', '.join(eng_summary)}.",
                company_id=str(c_id) if c_id else None,
                company_name=comp_name
            ))

    # 9. Engineer Deletion Request Alerts
    from app.models.engineer_deletion_request import EngineerDeletionRequest
    del_stmt = select(EngineerDeletionRequest).where(EngineerDeletionRequest.status == "PENDING")
    if company_id is not None:
        if isinstance(company_id, (list, set, tuple)):
            del_stmt = del_stmt.where(EngineerDeletionRequest.company_id.in_(company_id))
        else:
            del_stmt = del_stmt.where(EngineerDeletionRequest.company_id == company_id)
    pending_del_reqs = list(db.scalars(del_stmt).all())
    
    for dr in pending_del_reqs:
        dr_eng = eng_map.get(dr.engineer_id)
        dr_eng_name = dr_eng.engineer_name if dr_eng else "Engineer"
        dr_comp_name = comp_map.get(dr.company_id, "Company")
        alerts.append(OperationalAlert(
            id=f"alert-del-request-{dr.request_id}",
            type="deletion_request",
            severity="warning",
            priority="P2",
            alert_class="validation",
            title="Engineer Deletion Requested",
            message=f"Deletion request pending for engineer {dr_eng_name}.",
            engineer_id=str(dr.engineer_id) if dr.engineer_id else None,
            company_id=str(dr.company_id) if dr.company_id else None,
            company_name=dr_comp_name
        ))

    # 10. Unaddressed Field Engineer Comment Alerts (Controlled by operational_remark_alerts_enabled)
    for s in schedules:
        eng = eng_map.get(s.engineer_id)
        c_settings = get_comp_settings(eng.company_id) if eng else None
        if c_settings and not c_settings.operational_remark_alerts_enabled:
            continue

        is_pending = (s.comment_adressal is False) or (s.comment_adressal is None and (s.comment_status or '').strip().upper() == "UNADDRESSED")
        if s.remarks and s.remarks.strip() and is_pending:
            eng_name = eng.engineer_name if eng else "Engineer"
            c_id, c_name = get_comp_info(eng)
            created_d = s.created_at.date() if s.created_at else s.start_date
            days_pending = max(0, (today - created_d).days)
            priority = "P2" if days_pending >= 3 else "P3"
            alerts.append(OperationalAlert(
                id=f"alert-sch-comment-unaddressed-{s.schedule_id}",
                type="schedule_comment",
                severity="warning" if days_pending >= 3 else "info",
                priority=priority,
                alert_class="exception" if days_pending >= 3 else "reminder",
                title=f"Unaddressed Field Remark ({days_pending}d)",
                message=f"Schedule comment from {eng_name} requires review: '{s.remarks}'.",
                engineer_id=str(s.engineer_id),
                schedule_id=str(s.schedule_id),
                company_id=c_id,
                company_name=c_name
            ))

    for v in visas:
        eng = eng_map.get(v.engineer_id)
        c_settings = get_comp_settings(eng.company_id) if eng else None
        if c_settings and not c_settings.visa_alerts_enabled:
            continue

        if v.comments and (v.comment_status or '').strip().upper() == "UNADDRESSED":
            eng_name = eng.engineer_name if eng else "Engineer"
            c_id, c_name = get_comp_info(eng)
            alerts.append(OperationalAlert(
                id=f"alert-visa-comment-unaddressed-{v.visa_id}",
                type="visa_comment",
                severity="info",
                priority="P3",
                alert_class="reminder",
                title="Unaddressed Visa Comment",
                message=f"Visa comment from {eng_name} requires review: '{v.comments}'.",
                engineer_id=str(v.engineer_id),
                company_id=c_id,
                company_name=c_name
            ))

    # Final safety filter strictly respecting CompanySettings configuration
    filtered_alerts = []
    for alert in alerts:
        target_cid = None
        if alert.company_id:
            try:
                target_cid = UUID(alert.company_id)
            except Exception:
                pass
        if not target_cid and company_id and isinstance(company_id, UUID):
            target_cid = company_id

        st = get_comp_settings(target_cid) if target_cid else None
        if st:
            if alert.type in ('visa', 'visa_comment') and not st.visa_alerts_enabled:
                continue
            if alert.type in ('schedule', 'deployment') and not st.deployment_alerts_enabled:
                continue
            if alert.type == 'travel' and not st.travel_alerts_enabled:
                continue
            if alert.type in ('leave', 'pto_conflict') and not st.leave_alerts_enabled:
                continue
            if alert.type == 'missed_schedule' and not st.missed_schedule_alerts_enabled:
                continue
            if alert.type in ('schedule_comment', 'remark') and not st.operational_remark_alerts_enabled:
                continue
            if alert.type == 'performance' and not st.performance_alerts_enabled:
                continue
        filtered_alerts.append(alert)

    # Sort alerts by priority (P1 Critical -> P2 High -> P3 Medium -> P4 Routine)
    prio_order = {"P1": 0, "P2": 1, "P3": 2, "P4": 3}
    filtered_alerts.sort(key=lambda a: (prio_order.get(a.priority, 9), a.severity != "critical", a.title))

    return filtered_alerts

def get_engineer_operational_alerts(db: Session, engineer_id: UUID, site_ids: Optional[List[UUID]] = None) -> List[OperationalAlert]:
    """
    Derive deterministic operational alerts for a single engineer.
    """
    eng = db.get(Engineer, engineer_id)
    if eng is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Engineer not found"
        )

    all_company_alerts = get_company_operational_alerts(db, company_id=eng.company_id, site_ids=site_ids)
    return [a for a in all_company_alerts if a.engineer_id == str(engineer_id)]

def get_schedule_operational_alerts(db: Session, schedule_id: UUID, site_ids: Optional[List[UUID]] = None) -> List[OperationalAlert]:
    """
    Derive deterministic operational alerts for a single schedule.
    """
    sch = db.get(Schedule, schedule_id)
    if sch is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Schedule not found"
        )

    eng = db.get(Engineer, sch.engineer_id)
    company_id = eng.company_id if eng else None
    all_company_alerts = get_company_operational_alerts(db, company_id=company_id, site_ids=site_ids)
    return [a for a in all_company_alerts if a.schedule_id == str(schedule_id)]
