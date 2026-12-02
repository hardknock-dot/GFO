from typing import Optional, Dict, Any, List
from uuid import UUID, uuid4
from datetime import date, datetime
from sqlalchemy.orm import Session
from sqlalchemy import select, and_, or_
from fastapi import HTTPException, status

from app.models.schedule import Schedule
from app.models.engineer import Engineer
from app.models.visa import Visa
from app.models.travel import Travel
from app.models.skill import Skill
from app.models.leave import Leave
from app.models.audit_log import AuditLog

def validate_schedule_readiness_and_mobility(
    db: Session,
    schedule: Schedule,
    engineer: Optional[Engineer] = None
) -> Dict[str, Any]:
    """
    Deterministic onboarding-readiness and mobility validation engine.
    Evaluates:
      1. Mobility: Valid visa/work-permit for destination country & confirmed travel booking.
      2. Onboarding-Readiness: Engineer active status, certified tool skills, no PTO/leave conflicts.
    """
    today = date.today()
    if engineer is None:
        engineer = db.get(Engineer, schedule.engineer_id)
        if not engineer:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Engineer not found")

    blockers: List[str] = []
    warnings: List[str] = []

    # 1. Mobility Check: Destination Country Visa & Work-Permits
    visa_stmt = select(Visa).where(
        Visa.engineer_id == engineer.engineer_id,
        Visa.country.ilike(schedule.country.strip())
    )
    country_visas = list(db.scalars(visa_stmt).all())
    
    mobility_cleared = True
    visa_status_desc = "Visa / Permit Valid"

    if not country_visas:
        mobility_cleared = False
        blockers.append(f"No visa or work-permit record for destination '{schedule.country}'.")
        visa_status_desc = "Missing Visa / Permit"
    else:
        # Check if any visa covers the schedule end date
        effective_end = schedule.end_date or schedule.start_date
        valid_visas = [v for v in country_visas if v.visa_end_date and v.visa_end_date >= effective_end]
        if not valid_visas:
            # Check if there is an active visa that expires before schedule end
            active_visas = [v for v in country_visas if v.visa_end_date and v.visa_end_date >= today]
            if active_visas:
                mobility_cleared = False
                warnings.append(f"Visa/work-permit for {schedule.country} expires on {active_visas[0].visa_end_date}, before schedule completion ({effective_end}).")
                visa_status_desc = "Permit Expires Before Completion"
            else:
                mobility_cleared = False
                blockers.append(f"All visa/work-permit records for {schedule.country} are expired.")
                visa_status_desc = "Permit Expired"

    # 2. Mobility Check: Travel Arrangements
    travel_stmt = select(Travel).where(Travel.schedule_id == schedule.schedule_id)
    travel_record = db.scalars(travel_stmt).first()
    travel_status_desc = "Travel Confirmed"

    if not travel_record:
        days_to_start = (schedule.start_date - today).days
        if days_to_start <= 7:
            mobility_cleared = False
            blockers.append(f"No travel arrangement booked for deployment starting in {days_to_start} days.")
            travel_status_desc = "Travel Urgent Missing (<7d)"
        else:
            warnings.append(f"Travel arrangement has not yet been booked (deployment in {days_to_start} days).")
            travel_status_desc = "Travel Booking Pending"

    # 3. Onboarding-Readiness: Engineer Availability & Status
    onboarding_cleared = True
    eng_status = (engineer.status or 'Active').strip()
    engineer_status_desc = eng_status

    if eng_status.lower() in ('training', 'on training'):
        onboarding_cleared = False
        warnings.append(f"Engineer {engineer.engineer_name} is currently in Training status. Readiness clearance required.")
        engineer_status_desc = "In Training (Needs Clearance)"
    elif eng_status.lower() in ('resigned', 'terminated', 'resigned / terminated', 'resigned/terminated'):
        onboarding_cleared = False
        blockers.append(f"Engineer {engineer.engineer_name} is marked as Resigned/Terminated.")
        engineer_status_desc = "Terminated"

    # 4. Onboarding-Readiness: Tool Skills & Certification
    skill_stmt = select(Skill).where(Skill.engineer_id == engineer.engineer_id)
    skills = list(db.scalars(skill_stmt).all())
    skill_status_desc = "Tool Skills Verified"

    if not skills:
        onboarding_cleared = False
        warnings.append(f"No skill matrix or tool certifications recorded for {engineer.engineer_name}.")
        skill_status_desc = "No Skills Recorded"
    else:
        # Check if engineer has ready_for_primary_role
        has_primary_ready = any(s.ready_for_primary_role is True for s in skills)
        if not has_primary_ready and eng_status.lower() == 'training':
            warnings.append("Engineer has not completed readiness verification for primary tool role.")
            skill_status_desc = "Readiness Verification Pending"

    # 5. Leave / PTO Conflict Check
    effective_end = schedule.end_date or schedule.start_date
    leave_stmt = select(Leave).where(
        Leave.engineer_id == engineer.engineer_id,
        Leave.requested_date >= schedule.start_date,
        Leave.requested_date <= effective_end
    )
    conflicting_leaves = list(db.scalars(leave_stmt).all())
    leave_status_desc = "No Leave Conflicts"

    if conflicting_leaves:
        approved_conflict = any((l.approval_status or '').strip().lower() in ('approved', 'pto approved') for l in conflicting_leaves)
        if approved_conflict:
            onboarding_cleared = False
            blockers.append(f"Approved PTO overlaps with deployment window ({conflicting_leaves[0].requested_date}).")
            leave_status_desc = "Approved PTO Conflict"
        else:
            warnings.append(f"Pending PTO request overlaps with deployment window ({conflicting_leaves[0].requested_date}).")
            leave_status_desc = "Pending PTO Conflict"

    is_ready = mobility_cleared and onboarding_cleared and len(blockers) == 0

    return {
        "schedule_id": str(schedule.schedule_id),
        "engineer_id": str(engineer.engineer_id),
        "engineer_name": engineer.engineer_name,
        "is_ready": is_ready,
        "mobility_cleared": mobility_cleared,
        "onboarding_cleared": onboarding_cleared,
        "blockers": blockers,
        "warnings": warnings,
        "details": {
            "visa_status": visa_status_desc,
            "travel_status": travel_status_desc,
            "engineer_status": engineer_status_desc,
            "skill_status": skill_status_desc,
            "leave_status": leave_status_desc,
        }
    }


def complete_engineer_training_workflow(
    db: Session,
    engineer_id: UUID,
    skill_id: Optional[UUID] = None,
    schedule_id: Optional[UUID] = None,
    user_id: Optional[UUID] = None
) -> Dict[str, Any]:
    """
    Complete an engineer's training workflow:
      1. Marks training schedule as 'Completed'.
      2. Sets Skill.ready_for_primary_role = True.
      3. Transitions Engineer.status from 'Training' -> 'Active' (Available for deployment).
      4. Logs an audit trail event.
    """
    engineer = db.get(Engineer, engineer_id)
    if not engineer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Engineer not found")

    old_status = engineer.status
    skills_updated = 0

    # 1. Update skills ready_for_primary_role
    if skill_id:
        skill = db.get(Skill, skill_id)
        if skill and skill.engineer_id == engineer_id:
            skill.ready_for_primary_role = True
            skill.updated_at = datetime.utcnow()
            skills_updated += 1
    else:
        skill_stmt = select(Skill).where(Skill.engineer_id == engineer_id)
        for sk in db.scalars(skill_stmt).all():
            sk.ready_for_primary_role = True
            sk.updated_at = datetime.utcnow()
            skills_updated += 1

    # 2. Complete training schedule if provided
    schedule_updated = False
    if schedule_id:
        sch = db.get(Schedule, schedule_id)
        if sch and sch.engineer_id == engineer_id:
            sch.schedule_status = "Completed"
            sch.updated_at = datetime.utcnow()
            schedule_updated = True

    # 3. Transition engineer status from Training to Active
    if (engineer.status or '').strip().lower() in ('training', 'on training'):
        engineer.status = "Active"
        engineer.updated_at = datetime.utcnow()

    # 4. Audit Log
    audit_entry = AuditLog(
        audit_id=uuid4(),
        user_id=user_id or engineer_id,
        company_id=engineer.company_id,
        action="TRAINING_COMPLETED",
        entity_type="ENGINEER",
        entity_id=engineer_id,
        description=f"Engineer {engineer.engineer_name} completed training. Status changed from '{old_status}' to 'Active'. {skills_updated} skill(s) marked ready for primary role.",
        old_values={"status": old_status},
        new_values={"status": engineer.status, "ready_for_primary_role": True},
        created_at=datetime.utcnow()
    )
    db.add(audit_entry)
    db.commit()
    db.refresh(engineer)

    return {
        "success": True,
        "engineer_id": str(engineer.engineer_id),
        "engineer_name": engineer.engineer_name,
        "old_status": old_status,
        "new_status": engineer.status,
        "skills_updated": skills_updated,
        "schedule_updated": schedule_updated,
        "message": f"Training completed successfully for {engineer.engineer_name}. Readiness record updated."
    }
