# ==========================================================================
# TIER PROGRESSION EVALUATION GATING NOTICE
# Tier progression evaluation is explicitly gated (disabled) until official
# company tier hierarchy and eligibility criteria are provided.
# ==========================================================================
TIER_PROGRESSION_EVALUATION_ENABLED: bool = False

from typing import Optional, List, Dict, Any
from uuid import UUID, uuid4
from datetime import datetime, date
from sqlalchemy.orm import Session
from sqlalchemy import select, and_, func
from fastapi import HTTPException, status

from app.models.engineer import Engineer
from app.models.skill import Skill
from app.models.schedule import Schedule
from app.models.performance import Performance
from app.models.review_task import ReviewTask
from app.models.audit_log import AuditLog

TIER_HIERARCHY = [
    "Level 1 - Field Specialist",
    "Level 2 - Senior Specialist",
    "Level 3 - Lead Engineer",
    "Level 4 - Master Technical Lead",
    "Level 5 - Principal Specialist",
]

# Normalization mapping for existing arbitrary strings
LEVEL_NORM_MAP = {
    "1": "Level 1 - Field Specialist",
    "l1": "Level 1 - Field Specialist",
    "level 1": "Level 1 - Field Specialist",
    "junior": "Level 1 - Field Specialist",
    "2": "Level 2 - Senior Specialist",
    "l2": "Level 2 - Senior Specialist",
    "level 2": "Level 2 - Senior Specialist",
    "specialist": "Level 2 - Senior Specialist",
    "3": "Level 3 - Lead Engineer",
    "l3": "Level 3 - Lead Engineer",
    "level 3": "Level 3 - Lead Engineer",
    "senior": "Level 3 - Lead Engineer",
    "4": "Level 4 - Master Technical Lead",
    "l4": "Level 4 - Master Technical Lead",
    "level 4": "Level 4 - Master Technical Lead",
    "master": "Level 4 - Master Technical Lead",
    "5": "Level 5 - Principal Specialist",
    "l5": "Level 5 - Principal Specialist",
    "level 5": "Level 5 - Principal Specialist",
    "principal": "Level 5 - Principal Specialist",
}

def normalize_tier_string(raw: Optional[str]) -> str:
    if not raw:
        return "Level 1 - Field Specialist"
    s = raw.strip().lower()
    if s in LEVEL_NORM_MAP:
        return LEVEL_NORM_MAP[s]
    for tier in TIER_HIERARCHY:
        if s in tier.lower():
            return tier
    return "Level 1 - Field Specialist"

def get_next_tier(current_tier: str) -> Optional[str]:
    norm = normalize_tier_string(current_tier)
    try:
        idx = TIER_HIERARCHY.index(norm)
        if idx < len(TIER_HIERARCHY) - 1:
            return TIER_HIERARCHY[idx + 1]
    except ValueError:
        return TIER_HIERARCHY[1]
    return None

def evaluate_engineer_tier_progression(db: Session, engineer: Engineer) -> Optional[Dict[str, Any]]:
    """
    Evaluates an engineer against standard level progression rules.
    Explicitly gated until official company tier hierarchy and criteria are supplied.
    """
    if not TIER_PROGRESSION_EVALUATION_ENABLED:
        return None
    current_tier = normalize_tier_string(engineer.level)
    next_tier = get_next_tier(current_tier)
    if not next_tier:
        return None  # Already at top tier

    # 1. Experience / Tenure calculation
    exp_years = 0.0
    if engineer.industry_experience:
        try:
            exp_years = float(''.join(c for c in str(engineer.industry_experience) if c.isdigit() or c == '.'))
        except Exception:
            exp_years = 1.0
    elif engineer.date_of_joining:
        exp_years = max(0.5, round((date.today() - engineer.date_of_joining).days / 365.25, 1))
    else:
        exp_years = 1.0

    # 2. Tool skills count
    skills_count = db.scalar(
        select(func.count(Skill.skill_id)).where(Skill.engineer_id == engineer.engineer_id)
    ) or 0

    # 3. Completed schedules / deployments count
    completed_schedules_count = db.scalar(
        select(func.count(Schedule.schedule_id)).where(
            Schedule.engineer_id == engineer.engineer_id,
            Schedule.schedule_status == "Completed"
        )
    ) or 0

    # 4. Average satisfaction score from performances
    perf_scores = list(db.scalars(
        select(Performance.score).join(Schedule, Performance.schedule_id == Schedule.schedule_id).where(
            Schedule.engineer_id == engineer.engineer_id,
            Performance.score.isnot(None)
        )
    ).all())
    avg_score = round(sum(float(s) for s in perf_scores) / len(perf_scores), 2) if perf_scores else 4.5

    # Evaluation against target tier criteria
    target_idx = TIER_HIERARCHY.index(next_tier)
    qualified = False
    reasons = []

    if target_idx == 1:  # Level 2 - Senior Specialist
        req_exp, req_skills, req_score = 1.5, 2, 4.2
        if exp_years >= req_exp and skills_count >= req_skills and avg_score >= req_score:
            qualified = True
            reasons = [
                f"Tenure requirement met: {exp_years} yrs (required >= {req_exp} yrs).",
                f"Tool certifications met: {skills_count} tools (required >= {req_skills}).",
                f"Performance threshold met: {avg_score}/5.0 (required >= {req_score}).",
            ]
    elif target_idx == 2:  # Level 3 - Lead Engineer
        req_exp, req_skills, req_score, req_schedules = 3.0, 3, 4.5, 5
        if exp_years >= req_exp and skills_count >= req_skills and avg_score >= req_score and completed_schedules_count >= req_schedules:
            qualified = True
            reasons = [
                f"Tenure requirement met: {exp_years} yrs (required >= {req_exp} yrs).",
                f"Tool certifications met: {skills_count} tools (required >= {req_skills}).",
                f"Performance threshold met: {avg_score}/5.0 (required >= {req_score}).",
                f"Deployment experience met: {completed_schedules_count} deployments (required >= {req_schedules})."
            ]
    elif target_idx == 3:  # Level 4 - Master Technical Lead
        req_exp, req_skills, req_score = 5.0, 4, 4.7
        if exp_years >= req_exp and skills_count >= req_skills and avg_score >= req_score:
            qualified = True
            reasons = [
                f"Tenure requirement met: {exp_years} yrs (required >= {req_exp} yrs).",
                f"Tool certifications met: {skills_count} tools (required >= {req_skills}).",
                f"Performance threshold met: {avg_score}/5.0 (required >= {req_score})."
            ]
    elif target_idx == 4:  # Level 5 - Principal Specialist
        req_exp, req_skills, req_score = 7.0, 5, 4.8
        if exp_years >= req_exp and skills_count >= req_skills and avg_score >= req_score:
            qualified = True
            reasons = [
                f"Senior mastery met: {exp_years} yrs (required >= {req_exp} yrs).",
                f"Multi-product expert certifications: {skills_count} tools (required >= {req_skills}).",
                f"Top tier score: {avg_score}/5.0 (required >= {req_score})."
            ]

    if qualified:
        return {
            "engineer_id": engineer.engineer_id,
            "company_id": engineer.company_id,
            "engineer_name": engineer.engineer_name,
            "current_tier": current_tier,
            "proposed_tier": next_tier,
            "reasons": reasons,
            "metrics": {
                "experience_years": exp_years,
                "skills_count": skills_count,
                "completed_schedules": completed_schedules_count,
                "average_score": avg_score
            }
        }
    return None

def generate_tier_progression_tasks(db: Session, company_id: Optional[UUID] = None) -> List[ReviewTask]:
    """
    Scans engineers and generates ReviewTask records for progression eligibility.
    Explicitly gated until official company tier hierarchy and criteria are supplied.
    """
    if not TIER_PROGRESSION_EVALUATION_ENABLED:
        return []
    stmt = select(Engineer)
    if company_id:
        if isinstance(company_id, (list, set, tuple)):
            stmt = stmt.where(Engineer.company_id.in_(company_id))
        else:
            stmt = stmt.where(Engineer.company_id == company_id)

    engineers = list(db.scalars(stmt).all())
    created_tasks: List[ReviewTask] = []

    for eng in engineers:
        # Check if pending task already exists
        existing_task = db.scalars(
            select(ReviewTask).where(
                ReviewTask.engineer_id == eng.engineer_id,
                ReviewTask.task_type == "TIER_PROGRESSION",
                ReviewTask.status == "PENDING"
            )
        ).first()

        if existing_task:
            continue

        eval_result = evaluate_engineer_tier_progression(db, eng)
        if eval_result:
            task = ReviewTask(
                task_id=uuid4(),
                company_id=eng.company_id,
                engineer_id=eng.engineer_id,
                task_type="TIER_PROGRESSION",
                title=f"Promotion Review: {eng.engineer_name} -> {eval_result['proposed_tier']}",
                description=f"Engineer {eng.engineer_name} meets all qualification benchmarks for advancement to {eval_result['proposed_tier']}.",
                current_tier=eval_result["current_tier"],
                proposed_tier=eval_result["proposed_tier"],
                eligibility_details="\n".join(eval_result["reasons"]),
                status="PENDING",
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            )
            db.add(task)
            created_tasks.append(task)

    if created_tasks:
        db.commit()
        for t in created_tasks:
            db.refresh(t)

    return created_tasks

def get_tier_progression_tasks(
    db: Session,
    company_id: Optional[UUID] = None,
    status_filter: Optional[str] = None,
    engineer_ids: Optional[List[UUID]] = None
) -> List[ReviewTask]:
    stmt = select(ReviewTask).where(ReviewTask.task_type == "TIER_PROGRESSION")
    if company_id:
        if isinstance(company_id, (list, set, tuple)):
            stmt = stmt.where(ReviewTask.company_id.in_(company_id))
        else:
            stmt = stmt.where(ReviewTask.company_id == company_id)
    if status_filter:
        stmt = stmt.where(ReviewTask.status == status_filter)
    if engineer_ids is not None:
        stmt = stmt.where(ReviewTask.engineer_id.in_(engineer_ids))

    return list(db.scalars(stmt.order_by(ReviewTask.created_at.desc())).all())

def process_tier_review_task(
    db: Session,
    task_id: UUID,
    action: str,
    reviewed_by: UUID,
    review_notes: Optional[str] = None
) -> ReviewTask:
    task = db.get(ReviewTask, task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Review task not found")

    engineer = db.get(Engineer, task.engineer_id)
    if not engineer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Engineer not found")

    act_upper = action.strip().upper()
    old_tier = engineer.level

    if act_upper == "APPROVE":
        task.status = "APPROVED"
        engineer.level = task.proposed_tier
        engineer.updated_at = datetime.utcnow()

        # Create audit log
        audit = AuditLog(
            audit_id=uuid4(),
            user_id=reviewed_by,
            company_id=engineer.company_id,
            action="TIER_PROMOTION_APPROVED",
            entity_type="ENGINEER",
            entity_id=engineer.engineer_id,
            description=f"Engineer {engineer.engineer_name} promoted from '{old_tier}' to '{task.proposed_tier}'.",
            old_values={"level": old_tier},
            new_values={"level": task.proposed_tier},
            created_at=datetime.utcnow()
        )
        db.add(audit)
    elif act_upper == "REJECT":
        task.status = "REJECTED"
    elif act_upper == "DEFER":
        task.status = "DEFERRED"
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Invalid review action '{action}'.")

    task.reviewed_by = reviewed_by
    task.review_notes = review_notes
    task.reviewed_at = datetime.utcnow()
    task.updated_at = datetime.utcnow()

    db.commit()
    db.refresh(task)
    return task
