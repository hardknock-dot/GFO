from typing import Optional, List, Dict, Any
from uuid import UUID
from datetime import date, datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import select, and_, or_

from app.models.company import Company
from app.models.engineer import Engineer
from app.models.schedule import Schedule
from app.models.performance import Performance
from app.models.travel import Travel
from app.models.visa import Visa
from app.models.missed_schedule import MissedSchedule
from app.models.engineer_deletion_request import EngineerDeletionRequest
from app.models.engineer_status_change_request import EngineerStatusChangeRequest
from app.schemas.weekly_review import (
    WeeklyReviewResponse,
    WeeklyReviewKPIs,
    MissingFeedbackItem,
    OverdueActionItem,
    ReviewTaskResponse
)
from app.services.tier_progression_service import (
    generate_tier_progression_tasks,
    get_tier_progression_tasks
)
from app.services.auth_service import apply_vishay_engineer_site_scope, apply_vishay_schedule_site_scope

def get_weekly_review_summary(
    db: Session,
    company_id: Optional[UUID] = None,
    review_date: Optional[date] = None,
    site_ids=None,
    vishay_company_ids=None
) -> WeeklyReviewResponse:
    today = review_date or date.today()
    # Calculate Monday-Sunday of the review week
    week_start = today - timedelta(days=today.weekday())
    week_end = week_start + timedelta(days=6)

    # 1. Base query filters by company
    eng_stmt = select(Engineer)
    sch_stmt = select(Schedule).join(Engineer, Schedule.engineer_id == Engineer.engineer_id)
    perf_stmt = select(Performance).join(Schedule, Performance.schedule_id == Schedule.schedule_id).join(Engineer, Schedule.engineer_id == Engineer.engineer_id)
    trv_stmt = select(Travel).join(Schedule, Travel.schedule_id == Schedule.schedule_id).join(Engineer, Schedule.engineer_id == Engineer.engineer_id)
    visa_stmt = select(Visa).join(Engineer, Visa.engineer_id == Engineer.engineer_id)

    eng_stmt = apply_vishay_engineer_site_scope(eng_stmt, site_ids, vishay_company_ids, Engineer.company_id, Engineer.primary_site_id)
    sch_stmt = apply_vishay_schedule_site_scope(sch_stmt, site_ids, vishay_company_ids, Engineer.company_id, Schedule.site_id)
    perf_stmt = apply_vishay_schedule_site_scope(perf_stmt, site_ids, vishay_company_ids, Engineer.company_id, Schedule.site_id)
    trv_stmt = apply_vishay_schedule_site_scope(trv_stmt, site_ids, vishay_company_ids, Engineer.company_id, Schedule.site_id)
    visa_stmt = apply_vishay_engineer_site_scope(visa_stmt, site_ids, vishay_company_ids, Engineer.company_id, Engineer.primary_site_id)

    if company_id is not None:
        if isinstance(company_id, (list, set, tuple)):
            eng_stmt = eng_stmt.where(Engineer.company_id.in_(company_id))
            sch_stmt = sch_stmt.where(Engineer.company_id.in_(company_id))
            perf_stmt = perf_stmt.where(Engineer.company_id.in_(company_id))
            trv_stmt = trv_stmt.where(Engineer.company_id.in_(company_id))
            visa_stmt = visa_stmt.where(Engineer.company_id.in_(company_id))
        else:
            eng_stmt = eng_stmt.where(Engineer.company_id == company_id)
            sch_stmt = sch_stmt.where(Engineer.company_id == company_id)
            perf_stmt = perf_stmt.where(Engineer.company_id == company_id)
            trv_stmt = trv_stmt.where(Engineer.company_id == company_id)
            visa_stmt = visa_stmt.where(Engineer.company_id == company_id)

    engineers = list(db.scalars(eng_stmt).all())
    schedules = list(db.scalars(sch_stmt).all())
    performances = list(db.scalars(perf_stmt).all())
    travels = list(db.scalars(trv_stmt).all())
    visas = list(db.scalars(visa_stmt).all())

    eng_map = {e.engineer_id: e for e in engineers}
    sch_perf_map = {p.schedule_id: p for p in performances}
    sch_trv_map = {t.schedule_id: t for t in travels}

    # Company name lookup
    comp_name = "All Companies"
    if company_id and not isinstance(company_id, (list, set, tuple)):
        c = db.get(Company, company_id)
        if c:
            comp_name = c.company_name

    # 2. Section 1: Missing Feedback on Completed Schedules
    missing_feedback_items: List[MissingFeedbackItem] = []
    for s in schedules:
        # Check completed schedules
        is_completed = s.schedule_status == "Completed" or (s.end_date and s.end_date < today)
        if not is_completed:
            continue

        p = sch_perf_map.get(s.schedule_id)
        has_feedback = p and ((p.feedback and p.feedback.strip()) or p.score is not None)

        if not has_feedback:
            eng = eng_map.get(s.engineer_id)
            eng_name = eng.engineer_name if eng else "Engineer"
            orbit_id = eng.orbit_id if eng else None
            effective_end = s.end_date or s.start_date
            days_overdue = max(0, (today - effective_end).days)

            missing_feedback_items.append(MissingFeedbackItem(
                schedule_id=s.schedule_id,
                engineer_id=s.engineer_id,
                engineer_name=eng_name,
                orbit_id=orbit_id,
                customer=s.fab_site or s.country,
                customer_fab=s.fab_site or s.country,
                fab_site=s.fab_site,
                support_type=s.support_type,
                start_date=s.start_date,
                end_date=effective_end,
                days_overdue=days_overdue
            ))

    # Sort missing feedback by days overdue descending
    missing_feedback_items.sort(key=lambda x: x.days_overdue, reverse=True)

    # 3. Section 2: Overdue Operational Actions
    overdue_actions: List[OverdueActionItem] = []

    # a) Unaddressed schedule remarks (> 3 days old or active)
    for s in schedules:
        is_pending = (s.comment_adressal is False) or (s.comment_adressal is None and (s.comment_status or '').strip().upper() == "UNADDRESSED")
        if s.remarks and s.remarks.strip() and is_pending:
            eng = eng_map.get(s.engineer_id)
            eng_name = eng.engineer_name if eng else "Engineer"
            created_d = s.created_at.date() if s.created_at else s.start_date
            days_overdue = max(0, (today - created_d).days)
            priority = "P1" if days_overdue >= 7 else ("P2" if days_overdue >= 3 else "P3")

            overdue_actions.append(OverdueActionItem(
                id=f"oa-remark-{s.schedule_id}",
                action_type="unaddressed_remark",
                priority=priority,
                title=f"Unaddressed Field Remark: {eng_name}",
                description=f"Engineer comment pending review: '{s.remarks[:100]}...'",
                due_date=created_d + timedelta(days=3),
                days_overdue=days_overdue,
                engineer_id=s.engineer_id,
                engineer_name=eng_name,
                schedule_id=s.schedule_id,
                target_route="/schedule"
            ))

    # b) Unbooked travel for deployments starting in <= 7 days
    for s in schedules:
        if s.start_date and s.start_date >= today:
            days_to_start = (s.start_date - today).days
            if days_to_start <= 7 and s.schedule_id not in sch_trv_map:
                eng = eng_map.get(s.engineer_id)
                eng_name = eng.engineer_name if eng else "Engineer"
                overdue_actions.append(OverdueActionItem(
                    id=f"oa-travel-{s.schedule_id}",
                    action_type="unbooked_travel",
                    priority="P1" if days_to_start <= 3 else "P2",
                    title=f"Missing Travel Booking: {eng_name} to {s.country}",
                    description=f"Deployment begins in {days_to_start} day(s) ({s.start_date}) but flight/travel is unconfirmed.",
                    due_date=s.start_date - timedelta(days=3),
                    days_overdue=max(0, 3 - days_to_start),
                    engineer_id=s.engineer_id,
                    engineer_name=eng_name,
                    schedule_id=s.schedule_id,
                    target_route="/travel"
                ))

    # c) Expiring Visas & Work Permits (within 14 days or expired)
    for v in visas:
        if v.visa_end_date:
            days_left = (v.visa_end_date - today).days
            if days_left <= 14:
                eng = eng_map.get(v.engineer_id)
                eng_name = eng.engineer_name if eng else "Engineer"
                is_expired = days_left < 0
                priority = "P1" if is_expired else "P2"
                title = f"Visa/Permit Expired: {eng_name} ({v.country})" if is_expired else f"Urgent Permit Expiration: {eng_name} ({v.country})"

                overdue_actions.append(OverdueActionItem(
                    id=f"oa-visa-{v.visa_id}",
                    action_type="expiring_permit",
                    priority=priority,
                    title=title,
                    description=f"{v.visa_type or 'Work Permit'} expired on {v.visa_end_date}." if is_expired else f"Expires in {days_left} day(s) on {v.visa_end_date}.",
                    due_date=v.visa_end_date,
                    days_overdue=max(0, -days_left),
                    engineer_id=v.engineer_id,
                    engineer_name=eng_name,
                    target_route="/visa"
                ))

    # d) Pending Deletion & Status Change Requests
    del_stmt = select(EngineerDeletionRequest).where(EngineerDeletionRequest.status == "PENDING")
    if company_id:
        if isinstance(company_id, (list, set, tuple)):
            del_stmt = del_stmt.where(EngineerDeletionRequest.company_id.in_(company_id))
        else:
            del_stmt = del_stmt.where(EngineerDeletionRequest.company_id == company_id)
    pending_dels = list(db.scalars(del_stmt).all())
    for dr in pending_dels:
        eng = eng_map.get(dr.engineer_id)
        eng_name = eng.engineer_name if eng else "Engineer"
        days_pending = max(0, (today - dr.created_at.date()).days) if dr.created_at else 1
        overdue_actions.append(OverdueActionItem(
            id=f"oa-del-{dr.request_id}",
            action_type="pending_request",
            priority="P2",
            title=f"Engineer Deletion Awaiting Approval: {eng_name}",
            description=f"Reason: '{dr.reason or 'Staff departure'}' pending review for {days_pending} day(s).",
            due_date=dr.created_at.date() if dr.created_at else today,
            days_overdue=days_pending,
            engineer_id=dr.engineer_id,
            engineer_name=eng_name,
            target_route="/delete-requests"
        ))

    # Sort overdue actions by priority (P1 -> P2 -> P3 -> P4), then by days overdue
    prio_order = {"P1": 0, "P2": 1, "P3": 2, "P4": 3}
    overdue_actions.sort(key=lambda x: (prio_order.get(x.priority, 9), -x.days_overdue))

    # 4. Section 3: Tier Progression Review Tasks
    generate_tier_progression_tasks(db, company_id=company_id if isinstance(company_id, UUID) else None)
    prog_tasks = get_tier_progression_tasks(db, company_id=company_id, status_filter="PENDING")
    prog_task_responses = [
        ReviewTaskResponse(
            task_id=t.task_id,
            company_id=t.company_id,
            engineer_id=t.engineer_id,
            engineer_name=t.engineer.engineer_name if t.engineer else None,
            orbit_id=t.engineer.orbit_id if t.engineer else None,
            task_type=t.task_type,
            title=t.title,
            description=t.description,
            current_tier=t.current_tier,
            proposed_tier=t.proposed_tier,
            eligibility_details=t.eligibility_details,
            status=t.status,
            reviewed_by=t.reviewed_by,
            reviewer_name=t.reviewer.full_name if t.reviewer else None,
            review_notes=t.review_notes,
            reviewed_at=t.reviewed_at,
            created_at=t.created_at,
            updated_at=t.updated_at
        )
        for t in prog_tasks
    ]

    # 5. Compute KPIs & Health Score
    total_items = len(missing_feedback_items) + len(overdue_actions) + len(prog_task_responses)
    # Health score decreases with P1/P2 items
    p1_count = sum(1 for a in overdue_actions if a.priority == "P1")
    p2_count = sum(1 for a in overdue_actions if a.priority == "P2")
    penalty = (p1_count * 10) + (p2_count * 4) + (len(missing_feedback_items) * 2)
    health_score = max(50.0, round(100.0 - min(50.0, penalty), 1))

    kpis = WeeklyReviewKPIs(
        total_review_items=total_items,
        missing_feedback_count=len(missing_feedback_items),
        overdue_actions_count=len(overdue_actions),
        pending_tier_reviews_count=len(prog_task_responses),
        compliance_health_score=health_score
    )

    return WeeklyReviewResponse(
        week_start=week_start,
        week_end=week_end,
        company_id=company_id if isinstance(company_id, UUID) else None,
        company_name=comp_name,
        kpis=kpis,
        missing_feedback=missing_feedback_items,
        overdue_actions=overdue_actions,
        tier_progression_tasks=prog_task_responses
    )
