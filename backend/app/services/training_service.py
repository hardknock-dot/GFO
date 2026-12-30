import csv
import io
import math
import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Any, Dict, List, Optional, Tuple, Union
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy import and_, desc, func, or_, select
from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog
from app.models.company import Company
from app.models.engineer import Engineer
from app.models.training import (
    EngineerTrainingRecord,
    TrainingAssessment,
    TrainingAssessmentHistory,
    TrainingAssessmentScore,
    TrainingProgram,
    TrainingSession,
)
from app.models.user import User
from app.schemas.training import (
    CRITERION_KEYS,
    CRITERION_LABELS,
    AssessmentScoreInput,
    TrainingAssessmentCreate,
    TrainingAssessmentUpdate,
    TrainingRecordBulkCreate,
    TrainingRecordCompleteRequest,
    TrainingRecordCreate,
    TrainingRecordUpdate,
    TrainingSessionCreate,
    TrainingSessionUpdate,
)
from app.services.audit_service import log_audit, sanitize_values
from app.services.auth_service import (
    is_client,
    is_engineer_user,
    is_main_admin,
    is_manager,
    is_ops_executive,
    is_viewer,
)


def calculate_rag(total_score: float) -> str:
    """
    Exact RAG classification bands:
      - GREEN: 62 - 70
      - AMBER: 55 - 61
      - RED:   0 - 54 (including below 47)
    """
    if total_score < 0 or total_score > 70:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Total score {total_score} is out of valid range [0, 70].",
        )
    if total_score >= 62:
        return "GREEN"
    if total_score >= 55:
        return "AMBER"
    return "RED"


def calculate_total_and_rag(
    scores: List[AssessmentScoreInput], require_all_seven: bool = False
) -> Tuple[Optional[float], Optional[str]]:
    """
    Independently validate and compute total_score and rag_classification.
    Rejects duplicate or invalid criterion keys and scores outside [0, 10].
    """
    seen = set()
    total = 0.0
    for s in scores:
        key = s.criterion_key.strip().upper()
        if key not in CRITERION_KEYS:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid criterion key: '{key}'.",
            )
        if key in seen:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Duplicate score provided for criterion '{key}'.",
            )
        if s.score < 0 or s.score > 10:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Score for '{key}' must be between 0 and 10.",
            )
        seen.add(key)
        total += float(s.score)

    total = round(total, 2)
    if require_all_seven and seen != set(CRITERION_KEYS):
        missing = sorted(set(CRITERION_KEYS) - seen)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"All 7 assessment criteria are required before submission. Missing: {', '.join(missing)}.",
        )

    if len(seen) == 0:
        return None, None

    if len(seen) == len(CRITERION_KEYS):
        return total, calculate_rag(total)

    # Partial draft: compute running total without assigning final RAG
    return total, None


def enforce_management_assessment_access(user: User) -> None:
    """Block Field Engineers, Clients, and Viewers from accessing assessment data."""
    if is_engineer_user(user) or is_client(user) or is_viewer(user):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden: Training assessment data is restricted to authorised management and trainers.",
        )


def enforce_trainer_or_management_write(user: User) -> None:
    """Allow Main Admin, Manager/Company Admin, or authorised trainers (Ops Exec / Resource Manager / Fab Manager)."""
    enforce_management_assessment_access(user)
    if not (is_main_admin(user) or is_manager(user) or is_ops_executive(user) or user.role in ("Trainer", "Fab Manager")):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden: You do not have permission to create or modify training records or assessments.",
        )


def enforce_assessment_approval_permission(user: User) -> None:
    """Only Main Admin / Global Admin or Manager / Company Admin can approve or return assessments."""
    enforce_management_assessment_access(user)
    if not (is_main_admin(user) or is_manager(user)):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden: Only management (Main Admin / Manager / Company Admin) can approve or return assessments.",
        )


def _record_history(
    db: Session,
    assessment_id: UUID,
    action: str,
    performed_by: Optional[UUID],
    previous_values: Optional[Dict[str, Any]] = None,
    new_values: Optional[Dict[str, Any]] = None,
    reason: Optional[str] = None,
) -> TrainingAssessmentHistory:
    entry = TrainingAssessmentHistory(
        id=uuid.uuid4(),
        assessment_id=assessment_id,
        action=action,
        previous_values=sanitize_values(previous_values) if previous_values else None,
        new_values=sanitize_values(new_values) if new_values else None,
        performed_by=performed_by,
        reason=reason,
        created_at=datetime.utcnow(),
    )
    db.add(entry)
    return entry


def _user_map(db: Session, user_ids: set) -> Dict[UUID, str]:
    ids = [uid for uid in user_ids if uid]
    if not ids:
        return {}
    rows = db.scalars(select(User).where(User.user_id.in_(ids))).all()
    return {u.user_id: u.full_name for u in rows}


def serialize_session(s: TrainingSession, users: Dict[UUID, str]) -> Dict[str, Any]:
    return {
        "id": s.id,
        "training_record_id": s.training_record_id,
        "session_date": s.session_date,
        "training_stage": s.training_stage,
        "topic": s.topic,
        "trainer_user_id": s.trainer_user_id,
        "trainer_name": s.trainer_name or (users.get(s.trainer_user_id) if s.trainer_user_id else None),
        "duration": s.duration,
        "remarks": s.remarks,
        "created_at": s.created_at,
    }


def _compute_training_status(
    start_date: Optional[date],
    has_assessment: bool,
    stored_status: Optional[str] = None,
) -> str:
    """
    Auto-derive training_status from start_date and assessment state:
      - Manual ON_HOLD is preserved
      - Once assessed (or explicitly COMPLETED) -> COMPLETED
      - No start_date -> NOT_STARTED
      - start_date > today -> SCHEDULED
      - start_date <= today -> IN_PROGRESS
    """
    if stored_status == "ON_HOLD":
        return "ON_HOLD"
    if has_assessment or stored_status == "COMPLETED":
        return "COMPLETED"
    if start_date is None:
        return "NOT_STARTED"
    if start_date > date.today():
        return "SCHEDULED"
    return "IN_PROGRESS"


def serialize_record(db: Session, r: EngineerTrainingRecord, include_sessions: bool = True) -> Dict[str, Any]:
    eng = db.get(Engineer, r.engineer_id)
    comp = db.get(Company, r.company_id)
    prog = db.get(TrainingProgram, r.training_program_id) if r.training_program_id else None
    sessions = list(r.sessions or [])
    has_assessment = bool(r.assessments)
    effective_status = _compute_training_status(
        start_date=r.start_date,
        has_assessment=has_assessment,
        stored_status=r.training_status,
    )
    uids = {r.trainer_user_id} | {s.trainer_user_id for s in sessions}
    users = _user_map(db, uids)

    return {
        "id": r.id,
        "company_id": r.company_id,
        "company_name": comp.company_name if comp else None,
        "engineer_id": r.engineer_id,
        "engineer_name": eng.engineer_name if eng else None,
        "orbit_id": eng.orbit_id if eng else None,
        "lam_id": eng.lam_id if eng else None,
        "training_program_id": r.training_program_id,
        "program_name": prog.name if prog else "Shift Training",
        "trainer_user_id": r.trainer_user_id,
        "trainer_name": r.trainer_name or (users.get(r.trainer_user_id) if r.trainer_user_id else None),
        "training_status": effective_status,
        "start_date": r.start_date,
        "completion_date": r.completion_date,
        "laptop_issue_date": r.laptop_issue_date,
        "remarks": r.remarks,
        "sessions_count": len(sessions),
        "sessions": [serialize_session(s, users) for s in sessions] if include_sessions else [],
        "created_at": r.created_at,
        "updated_at": r.updated_at,
    }


CRITERION_COLUMN_MAP: Dict[str, str] = {
    "SAFETY": "safety_score",
    "LEARNING_ATTITUDE": "learning_attitude_score",
    "OWNERSHIP": "ownership_score",
    "BEHAVIOUR": "behaviour_score",
    "CONFIDENCE": "confidence_score",
    "MINDSET": "mindset_score",
    "COMMUNICATION": "communication_score",
}


def _extract_column_scores(
    data: Union[TrainingAssessmentCreate, TrainingAssessmentUpdate],
    existing: Optional[TrainingAssessment] = None,
) -> Dict[str, Optional[int]]:
    """
    Build the 7-column integer score dict from either explicit column fields
    or legacy `scores` array (explicit column fields take precedence).
    """
    result: Dict[str, Optional[int]] = {}
    for key, col in CRITERION_COLUMN_MAP.items():
        if existing is not None:
            result[col] = getattr(existing, col, None)
        else:
            result[col] = None

    # Apply legacy `scores` array if provided
    if data.scores:
        for s in data.scores:
            k = s.criterion_key.strip().upper()
            if k in CRITERION_COLUMN_MAP:
                col = CRITERION_COLUMN_MAP[k]
                val = int(round(float(s.score)))
                if val < 0 or val > 10:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=f"Score for '{k}' must be an integer between 0 and 10.",
                    )
                result[col] = val

    # Explicit column fields override array
    fields_set = data.model_fields_set
    for key, col in CRITERION_COLUMN_MAP.items():
        if col in fields_set:
            val = getattr(data, col)
            if val is not None and (val < 0 or val > 10):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Score for '{key}' must be an integer between 0 and 10.",
                )
            result[col] = int(val) if val is not None else None
    return result


def _scores_dict_to_inputs(col_scores: Dict[str, Optional[int]]) -> List[AssessmentScoreInput]:
    inputs: List[AssessmentScoreInput] = []
    for key, col in CRITERION_COLUMN_MAP.items():
        val = col_scores.get(col)
        if val is not None:
            inputs.append(AssessmentScoreInput(criterion_key=key, score=float(val)))
    return inputs


def serialize_assessment(db: Session, a: TrainingAssessment, include_history: bool = False) -> Dict[str, Any]:
    eng = db.get(Engineer, a.engineer_id)
    comp = db.get(Company, a.company_id)
    rec = db.get(EngineerTrainingRecord, a.training_record_id)
    history = list(a.history or []) if include_history else []
    uids = {a.assessor_user_id, a.approved_by} | {h.performed_by for h in history}
    users = _user_map(db, uids)

    ordered_scores = []
    for key in CRITERION_KEYS:
        col = CRITERION_COLUMN_MAP[key]
        val = getattr(a, col, None)
        if val is not None:
            ordered_scores.append({
                "id": a.id,
                "assessment_id": a.id,
                "criterion_key": key,
                "criterion_label": CRITERION_LABELS.get(key, key),
                "score": int(val),
            })

    return {
        "id": a.id,
        "training_record_id": a.training_record_id,
        "engineer_id": a.engineer_id,
        "engineer_name": eng.engineer_name if eng else None,
        "orbit_id": eng.orbit_id if eng else None,
        "lam_id": eng.lam_id if eng else None,
        "company_id": a.company_id,
        "company_name": comp.company_name if comp else None,
        "assessor_user_id": a.assessor_user_id,
        "assessor_name": users.get(a.assessor_user_id) if a.assessor_user_id else None,
        "training_status": rec.training_status if rec else None,
        "training_start_date": rec.start_date if rec else None,
        "training_completion_date": rec.completion_date if rec else None,
        "laptop_issue_date": rec.laptop_issue_date if rec else None,
        "assessment_date": a.assessment_date,
        "safety_score": a.safety_score,
        "learning_attitude_score": a.learning_attitude_score,
        "ownership_score": a.ownership_score,
        "behaviour_score": a.behaviour_score,
        "confidence_score": a.confidence_score,
        "mindset_score": a.mindset_score,
        "communication_score": a.communication_score,
        "total_score": float(a.total_score) if a.total_score is not None else None,
        "max_score": 70.0,
        "rag_classification": a.rag_classification,
        "analysis_by_engineer": a.analysis_by_engineer,
        "strengths": a.strengths,
        "improvement_areas": a.improvement_areas,
        "recommended_actions": a.recommended_actions,
        "additional_remarks": a.additional_remarks,
        "assessment_status": a.assessment_status,
        "return_reason": a.return_reason,
        "revision_number": a.revision_number,
        "submitted_at": a.submitted_at,
        "approved_by": a.approved_by,
        "approved_by_name": users.get(a.approved_by) if a.approved_by else None,
        "approved_at": a.approved_at,
        "scores": ordered_scores,
        "history": [
            {
                "id": h.id,
                "assessment_id": h.assessment_id,
                "action": h.action,
                "previous_values": h.previous_values,
                "new_values": h.new_values,
                "performed_by": h.performed_by,
                "performed_by_name": users.get(h.performed_by) if h.performed_by else None,
                "reason": h.reason,
                "created_at": h.created_at,
            }
            for h in history
        ],
        "created_at": a.created_at,
        "updated_at": a.updated_at,
    }


def _apply_company_scope(stmt, model_col, company_ids: Optional[Union[UUID, List[UUID]]]):
    if company_ids is None:
        return stmt
    if isinstance(company_ids, (list, tuple, set)):
        return stmt.where(model_col.in_(list(company_ids)))
    return stmt.where(model_col == company_ids)


def list_authorized_trainers(
    db: Session,
    company_ids: Optional[Union[UUID, List[UUID]]] = None,
) -> List[Dict[str, Any]]:
    """Return active authorized management/trainer users scoped to the given company(ies)."""
    allowed_roles = (
        "Main Admin",
        "Global Admin",
        "Manager",
        "Company Admin",
        "Ops Executive",
        "Resource Manager",
        "Fab Manager",
        "Trainer",
    )
    stmt = select(User).where(
        User.is_active.isnot(False),
        User.role.in_(allowed_roles),
    )
    users = list(db.scalars(stmt.order_by(User.full_name.asc())).all())

    if company_ids is not None:
        target_set = (
            set(company_ids)
            if isinstance(company_ids, (list, tuple, set))
            else {company_ids}
        )
        filtered: List[User] = []
        for u in users:
            if u.role in ("Main Admin", "Global Admin"):
                filtered.append(u)
                continue
            user_cids = {uc.company_id for uc in (u.user_companies or []) if uc.company_id}
            if u.company_id:
                user_cids.add(u.company_id)
            if user_cids & target_set:
                filtered.append(u)
        users = filtered

    return [
        {
            "user_id": u.user_id,
            "full_name": u.full_name,
            "email": u.email,
            "role": u.role,
        }
        for u in users
    ]


def get_training_record_activity(
    db: Session,
    record: EngineerTrainingRecord,
) -> List[Dict[str, Any]]:
    """Return a unified chronological activity timeline for a training record."""
    session_ids = [s.id for s in (record.sessions or [])]
    assessments = list(
        db.scalars(
            select(TrainingAssessment).where(
                TrainingAssessment.training_record_id == record.id
            )
        ).all()
    )
    assessment_ids = [a.id for a in assessments]

    events: List[Dict[str, Any]] = []
    user_ids: set = set()

    # 1. Audit logs for training record and its sessions
    audit_conditions = [
        and_(
            AuditLog.entity_type == "EngineerTrainingRecord",
            AuditLog.entity_id == record.id,
        )
    ]
    if session_ids:
        audit_conditions.append(
            and_(
                AuditLog.entity_type == "TrainingSession",
                AuditLog.entity_id.in_(session_ids),
            )
        )
    audit_rows = list(
        db.scalars(
            select(AuditLog)
            .where(or_(*audit_conditions))
            .order_by(AuditLog.created_at.desc())
        ).all()
    )
    for row in audit_rows:
        if row.user_id:
            user_ids.add(row.user_id)
        events.append({
            "id": row.audit_id,
            "source": "SESSION" if row.entity_type == "TrainingSession" else "RECORD",
            "action": row.action,
            "description": row.description or row.action.replace("_", " ").title(),
            "performed_by": row.user_id,
            "reason": None,
            "created_at": row.created_at or datetime.utcnow(),
        })

    # 2. Assessment history entries linked to this training record
    if assessment_ids:
        hist_rows = list(
            db.scalars(
                select(TrainingAssessmentHistory)
                .where(TrainingAssessmentHistory.assessment_id.in_(assessment_ids))
                .order_by(TrainingAssessmentHistory.created_at.desc())
            ).all()
        )
        assessment_rev_map = {a.id: a.revision_number for a in assessments}
        for h in hist_rows:
            if h.performed_by:
                user_ids.add(h.performed_by)
            rev = assessment_rev_map.get(h.assessment_id, 1)
            label = h.action.replace("_", " ").title()
            desc_text = f"Assessment Rev {rev}: {label}"
            if h.new_values and h.new_values.get("total_score") is not None:
                score_val = h.new_values.get("total_score")
                rag_val = h.new_values.get("rag_classification")
                suffix = f" ({score_val}/70" + (f", {rag_val})" if rag_val else ")")
                desc_text += suffix
            events.append({
                "id": h.id,
                "source": "ASSESSMENT",
                "action": h.action,
                "description": desc_text,
                "performed_by": h.performed_by,
                "reason": h.reason,
                "created_at": h.created_at,
            })

    users = _user_map(db, user_ids)
    for ev in events:
        ev["performed_by_name"] = users.get(ev["performed_by"]) if ev["performed_by"] else None

    events.sort(key=lambda x: x["created_at"], reverse=True)
    return events


def _resolve_or_create_program(
    db: Session,
    company_id: UUID,
    program_name: Optional[str],
    fallback_program_id: Optional[UUID] = None,
) -> Optional[UUID]:
    clean = (program_name or "").strip()
    if not clean:
        return fallback_program_id
    existing = db.scalars(
        select(TrainingProgram).where(
            func.lower(TrainingProgram.name) == clean.lower(),
            or_(
                TrainingProgram.company_id == company_id,
                TrainingProgram.company_id.is_(None),
            ),
        )
    ).first()
    if existing:
        return existing.id
    prog = TrainingProgram(
        id=uuid.uuid4(),
        company_id=company_id,
        name=clean,
        is_active=True,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    db.add(prog)
    db.flush()
    return prog.id


# --- Training Records ---
def create_training_record(
    db: Session,
    data: TrainingRecordCreate,
    current_user: User,
) -> EngineerTrainingRecord:
    eng = db.get(Engineer, data.engineer_id)
    if not eng:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Engineer not found.")

    resolved_program_id = _resolve_or_create_program(
        db=db,
        company_id=eng.company_id,
        program_name=data.program_name,
        fallback_program_id=data.training_program_id,
    )

    clean_trainer_name = data.trainer_name.strip() if data.trainer_name and data.trainer_name.strip() else None
    auto_status = _compute_training_status(
        start_date=data.start_date,
        has_assessment=False,
        stored_status="ON_HOLD" if data.training_status == "ON_HOLD" else None,
    )
    rec = EngineerTrainingRecord(
        id=uuid.uuid4(),
        company_id=eng.company_id,
        engineer_id=eng.engineer_id,
        training_program_id=resolved_program_id,
        trainer_user_id=data.trainer_user_id if data.trainer_user_id is not None else (None if clean_trainer_name else current_user.user_id),
        trainer_name=clean_trainer_name,
        training_status=auto_status,
        start_date=data.start_date,
        completion_date=data.completion_date,
        laptop_issue_date=data.laptop_issue_date,
        remarks=data.remarks,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    db.add(rec)
    db.commit()
    db.refresh(rec)

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=eng.company_id,
        action="CREATE",
        entity_type="EngineerTrainingRecord",
        entity_id=rec.id,
        description=f"Training record created for {eng.engineer_name} ({eng.orbit_id})",
        old_values=None,
        new_values={"training_status": rec.training_status, "start_date": rec.start_date},
    )
    return rec


def create_training_records_bulk(
    db: Session,
    engineers: List[Engineer],
    data: TrainingRecordBulkCreate,
    current_user: User,
) -> List[EngineerTrainingRecord]:
    """Create one independent EngineerTrainingRecord per selected engineer."""
    clean_trainer_name = data.trainer_name.strip() if data.trainer_name and data.trainer_name.strip() else None
    auto_status = _compute_training_status(
        start_date=data.start_date,
        has_assessment=False,
        stored_status="ON_HOLD" if data.training_status == "ON_HOLD" else None,
    )
    program_cache: Dict[UUID, Optional[UUID]] = {}
    created: List[EngineerTrainingRecord] = []

    for eng in engineers:
        if eng.company_id not in program_cache:
            program_cache[eng.company_id] = _resolve_or_create_program(
                db=db,
                company_id=eng.company_id,
                program_name=data.program_name,
                fallback_program_id=data.training_program_id,
            )
        rec = EngineerTrainingRecord(
            id=uuid.uuid4(),
            company_id=eng.company_id,
            engineer_id=eng.engineer_id,
            training_program_id=program_cache[eng.company_id],
            trainer_user_id=data.trainer_user_id if data.trainer_user_id is not None else (None if clean_trainer_name else current_user.user_id),
            trainer_name=clean_trainer_name,
            training_status=auto_status,
            start_date=data.start_date,
            remarks=data.remarks,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        db.add(rec)
        created.append(rec)

    db.commit()
    for rec in created:
        db.refresh(rec)

    eng_map = {e.engineer_id: e for e in engineers}
    for rec in created:
        eng = eng_map.get(rec.engineer_id)
        log_audit(
            db=db,
            user_id=current_user.user_id,
            company_id=rec.company_id,
            action="CREATE",
            entity_type="EngineerTrainingRecord",
            entity_id=rec.id,
            description=(
                f"Bulk training record created for {eng.engineer_name if eng else rec.engineer_id}"
            ),
            old_values=None,
            new_values={"training_status": rec.training_status, "start_date": rec.start_date},
        )
    return created


def list_training_records(
    db: Session,
    company_ids: Optional[Union[UUID, List[UUID]]] = None,
    engineer_id: Optional[UUID] = None,
    training_status: Optional[str] = None,
    search: Optional[str] = None,
    page: int = 1,
    page_size: int = 20,
) -> Dict[str, Any]:
    stmt = select(EngineerTrainingRecord).join(
        Engineer, EngineerTrainingRecord.engineer_id == Engineer.engineer_id
    )
    stmt = _apply_company_scope(stmt, EngineerTrainingRecord.company_id, company_ids)
    if engineer_id:
        stmt = stmt.where(EngineerTrainingRecord.engineer_id == engineer_id)
    if training_status and training_status.upper() != "ALL":
        stmt = stmt.where(EngineerTrainingRecord.training_status == training_status.upper())
    if search and search.strip():
        like = f"%{search.strip()}%"
        stmt = stmt.where(
            or_(
                Engineer.engineer_name.ilike(like),
                Engineer.orbit_id.ilike(like),
                Engineer.lam_id.ilike(like),
            )
        )

    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    total_pages = math.ceil(total / page_size) if page_size > 0 else 0
    rows = list(
        db.scalars(
            stmt.order_by(EngineerTrainingRecord.updated_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        ).all()
    )
    return {
        "items": [serialize_record(db, r) for r in rows],
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
    }


def update_training_record(
    db: Session,
    record: EngineerTrainingRecord,
    data: TrainingRecordUpdate,
    current_user: User,
) -> EngineerTrainingRecord:
    old_vals = {
        "training_status": record.training_status,
        "start_date": record.start_date,
        "completion_date": record.completion_date,
        "laptop_issue_date": record.laptop_issue_date,
    }
    fields = data.model_fields_set
    if "program_name" in fields and data.program_name is not None:
        record.training_program_id = _resolve_or_create_program(
            db=db,
            company_id=record.company_id,
            program_name=data.program_name,
            fallback_program_id=record.training_program_id,
        )
    for f in ("training_program_id", "trainer_user_id", "trainer_name", "training_status", "start_date", "completion_date", "laptop_issue_date", "remarks"):
        if f in fields:
            val = getattr(data, f)
            if f == "trainer_name" and isinstance(val, str):
                val = val.strip() or None
            setattr(record, f, val)
    # Re-evaluate auto status unless explicitly set to ON_HOLD or COMPLETED
    explicit_status = data.training_status if "training_status" in fields else None
    if explicit_status not in ("ON_HOLD", "COMPLETED"):
        record.training_status = _compute_training_status(
            start_date=record.start_date,
            has_assessment=bool(record.assessments),
            stored_status=None if explicit_status else record.training_status,
        )
    record.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(record)

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=record.company_id,
        action="UPDATE",
        entity_type="EngineerTrainingRecord",
        entity_id=record.id,
        description="Training record updated",
        old_values=old_vals,
        new_values={
            "training_status": record.training_status,
            "start_date": record.start_date,
            "completion_date": record.completion_date,
            "laptop_issue_date": record.laptop_issue_date,
        },
    )
    return record


def complete_training_record(
    db: Session,
    record: EngineerTrainingRecord,
    data: TrainingRecordCompleteRequest,
    current_user: User,
) -> EngineerTrainingRecord:
    """Mark training COMPLETED independently of assessment status."""
    old_status = record.training_status
    record.training_status = "COMPLETED"
    record.completion_date = data.completion_date or record.completion_date or date.today()
    if data.remarks is not None:
        record.remarks = data.remarks
    record.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(record)

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=record.company_id,
        action="COMPLETE_TRAINING",
        entity_type="EngineerTrainingRecord",
        entity_id=record.id,
        description="Shift training record marked COMPLETED (independent of assessment approval)",
        old_values={"training_status": old_status},
        new_values={"training_status": "COMPLETED", "completion_date": record.completion_date},
    )
    return record


# --- Training Sessions ---
def add_training_session(
    db: Session,
    record: EngineerTrainingRecord,
    data: TrainingSessionCreate,
    current_user: User,
) -> TrainingSession:
    clean_trainer_name = data.trainer_name.strip() if data.trainer_name and data.trainer_name.strip() else None
    session = TrainingSession(
        id=uuid.uuid4(),
        training_record_id=record.id,
        session_date=data.session_date,
        training_stage=data.training_stage or "PRE_LAPTOP",
        topic=data.topic.strip(),
        trainer_user_id=data.trainer_user_id if data.trainer_user_id is not None else (None if clean_trainer_name else current_user.user_id),
        trainer_name=clean_trainer_name,
        duration=data.duration,
        remarks=data.remarks,
        created_at=datetime.utcnow(),
    )
    db.add(session)
    if record.training_status == "NOT_STARTED":
        record.training_status = "IN_PROGRESS"
        if not record.start_date:
            record.start_date = data.session_date
    record.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(session)

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=record.company_id,
        action="CREATE",
        entity_type="TrainingSession",
        entity_id=session.id,
        description=f"Added {session.training_stage} training session: {session.topic}",
        old_values=None,
        new_values={"session_date": session.session_date, "training_stage": session.training_stage, "topic": session.topic},
    )
    return session


def update_training_session(
    db: Session,
    session: TrainingSession,
    record: EngineerTrainingRecord,
    data: TrainingSessionUpdate,
    current_user: User,
) -> TrainingSession:
    old_vals = {"session_date": session.session_date, "training_stage": session.training_stage, "topic": session.topic}
    fields = data.model_fields_set
    for f in ("session_date", "training_stage", "topic", "trainer_user_id", "trainer_name", "duration", "remarks"):
        if f in fields:
            val = getattr(data, f)
            if f == "trainer_name" and isinstance(val, str):
                val = val.strip() or None
            if val is not None or f == "trainer_name":
                setattr(session, f, val)
    record.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(session)

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=record.company_id,
        action="UPDATE",
        entity_type="TrainingSession",
        entity_id=session.id,
        description=f"Updated training session: {session.topic}",
        old_values=old_vals,
        new_values={"session_date": session.session_date, "training_stage": session.training_stage, "topic": session.topic},
    )
    return session


# --- Assessments (stored directly as 7 INTEGER columns on training_assessments) ---
def create_assessment(
    db: Session,
    record: EngineerTrainingRecord,
    data: TrainingAssessmentCreate,
    current_user: User,
) -> TrainingAssessment:
    col_scores = _extract_column_scores(data)
    score_inputs = _scores_dict_to_inputs(col_scores)
    total, rag = calculate_total_and_rag(score_inputs, require_all_seven=False)

    # Determine next revision number for this engineer (never overwrites prior assessments)
    prev_max = db.scalar(
        select(func.max(TrainingAssessment.revision_number)).where(
            TrainingAssessment.engineer_id == record.engineer_id
        )
    ) or 0

    assessment = TrainingAssessment(
        id=uuid.uuid4(),
        training_record_id=record.id,
        engineer_id=record.engineer_id,
        company_id=record.company_id,
        assessor_user_id=data.assessor_user_id or current_user.user_id,
        assessment_date=data.assessment_date,
        safety_score=col_scores["safety_score"],
        learning_attitude_score=col_scores["learning_attitude_score"],
        ownership_score=col_scores["ownership_score"],
        behaviour_score=col_scores["behaviour_score"],
        confidence_score=col_scores["confidence_score"],
        mindset_score=col_scores["mindset_score"],
        communication_score=col_scores["communication_score"],
        total_score=Decimal(str(total)) if total is not None else None,
        rag_classification=rag,
        analysis_by_engineer=data.analysis_by_engineer,
        strengths=data.strengths,
        improvement_areas=data.improvement_areas,
        recommended_actions=data.recommended_actions,
        additional_remarks=data.additional_remarks,
        assessment_status="DRAFT",
        revision_number=int(prev_max) + 1,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
    )
    db.add(assessment)
    # Automatically mark training record COMPLETED once assessed
    record.training_status = "COMPLETED"
    if not record.completion_date:
        record.completion_date = data.assessment_date
    record.updated_at = datetime.utcnow()
    db.flush()

    _record_history(
        db=db,
        assessment_id=assessment.id,
        action="CREATED_DRAFT",
        performed_by=current_user.user_id,
        new_values={
            "assessment_status": "DRAFT",
            "total_score": total,
            "rag_classification": rag,
            **col_scores,
        },
    )
    db.commit()
    db.refresh(assessment)

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=record.company_id,
        action="CREATE",
        entity_type="TrainingAssessment",
        entity_id=assessment.id,
        description=f"Shift training assessment draft created (rev {assessment.revision_number})",
        old_values=None,
        new_values={"total_score": total, "rag_classification": rag, "status": "DRAFT"},
    )
    return assessment


def update_assessment_draft(
    db: Session,
    assessment: TrainingAssessment,
    data: TrainingAssessmentUpdate,
    current_user: User,
) -> TrainingAssessment:
    if assessment.assessment_status not in ("DRAFT", "RETURNED"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot edit assessment in status '{assessment.assessment_status}'. Only DRAFT or RETURNED assessments can be edited.",
        )

    old_col_scores = {col: getattr(assessment, col, None) for col in CRITERION_COLUMN_MAP.values()}
    old_vals = {
        "total_score": float(assessment.total_score) if assessment.total_score is not None else None,
        "rag_classification": assessment.rag_classification,
        "assessment_status": assessment.assessment_status,
        **old_col_scores,
    }

    fields = data.model_fields_set
    for f in ("assessment_date", "analysis_by_engineer", "strengths", "improvement_areas", "recommended_actions", "additional_remarks"):
        if f in fields:
            setattr(assessment, f, getattr(data, f))

    score_field_touched = ("scores" in fields and data.scores is not None) or any(
        col in fields for col in CRITERION_COLUMN_MAP.values()
    )
    if score_field_touched:
        new_col_scores = _extract_column_scores(data, existing=assessment)
        for col, val in new_col_scores.items():
            setattr(assessment, col, val)
        total, rag = calculate_total_and_rag(_scores_dict_to_inputs(new_col_scores), require_all_seven=False)
        assessment.total_score = Decimal(str(total)) if total is not None else None
        assessment.rag_classification = rag
    else:
        new_col_scores = old_col_scores

    assessment.updated_at = datetime.utcnow()
    new_vals = {
        "total_score": float(assessment.total_score) if assessment.total_score is not None else None,
        "rag_classification": assessment.rag_classification,
        "assessment_status": assessment.assessment_status,
        **new_col_scores,
    }

    _record_history(
        db=db,
        assessment_id=assessment.id,
        action="UPDATED_DRAFT",
        performed_by=current_user.user_id,
        previous_values=old_vals,
        new_values=new_vals,
    )
    db.commit()
    db.refresh(assessment)

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=assessment.company_id,
        action="UPDATE",
        entity_type="TrainingAssessment",
        entity_id=assessment.id,
        description="Training assessment draft updated",
        old_values=old_vals,
        new_values=new_vals,
    )
    return assessment


def submit_assessment(
    db: Session,
    assessment: TrainingAssessment,
    current_user: User,
) -> TrainingAssessment:
    if assessment.assessment_status not in ("DRAFT", "RETURNED"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot submit assessment in status '{assessment.assessment_status}'.",
        )

    col_scores = {col: getattr(assessment, col, None) for col in CRITERION_COLUMN_MAP.values()}
    total, rag = calculate_total_and_rag(_scores_dict_to_inputs(col_scores), require_all_seven=True)

    old_status = assessment.assessment_status
    assessment.total_score = Decimal(str(total))
    assessment.rag_classification = rag
    assessment.assessment_status = "SUBMITTED"
    assessment.submitted_at = datetime.utcnow()
    assessment.updated_at = datetime.utcnow()

    parent_rec = db.get(EngineerTrainingRecord, assessment.training_record_id)
    if parent_rec and parent_rec.training_status != "COMPLETED":
        parent_rec.training_status = "COMPLETED"
        if not parent_rec.completion_date:
            parent_rec.completion_date = assessment.assessment_date
        parent_rec.updated_at = datetime.utcnow()

    _record_history(
        db=db,
        assessment_id=assessment.id,
        action="SUBMITTED",
        performed_by=current_user.user_id,
        previous_values={"assessment_status": old_status},
        new_values={"assessment_status": "SUBMITTED", "total_score": total, "rag_classification": rag},
    )
    db.commit()
    db.refresh(assessment)

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=assessment.company_id,
        action="SUBMIT_ASSESSMENT",
        entity_type="TrainingAssessment",
        entity_id=assessment.id,
        description=f"Training assessment submitted (Total: {total}/70, RAG: {rag})",
        old_values={"assessment_status": old_status},
        new_values={"assessment_status": "SUBMITTED", "total_score": total, "rag_classification": rag},
    )
    return assessment


def approve_assessment(
    db: Session,
    assessment: TrainingAssessment,
    current_user: User,
    reason: Optional[str] = None,
) -> TrainingAssessment:
    if assessment.assessment_status != "SUBMITTED":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Only SUBMITTED assessments can be approved (current: '{assessment.assessment_status}').",
        )
    old_status = assessment.assessment_status
    assessment.assessment_status = "APPROVED"
    assessment.approved_by = current_user.user_id
    assessment.approved_at = datetime.utcnow()
    assessment.return_reason = None
    assessment.updated_at = datetime.utcnow()

    _record_history(
        db=db,
        assessment_id=assessment.id,
        action="APPROVED",
        performed_by=current_user.user_id,
        previous_values={"assessment_status": old_status},
        new_values={"assessment_status": "APPROVED"},
        reason=reason,
    )
    db.commit()
    db.refresh(assessment)

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=assessment.company_id,
        action="APPROVE_ASSESSMENT",
        entity_type="TrainingAssessment",
        entity_id=assessment.id,
        description="Training assessment approved by management",
        old_values={"assessment_status": old_status},
        new_values={"assessment_status": "APPROVED"},
    )
    return assessment


def return_assessment(
    db: Session,
    assessment: TrainingAssessment,
    current_user: User,
    reason: str,
) -> TrainingAssessment:
    if assessment.assessment_status != "SUBMITTED":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Only SUBMITTED assessments can be returned (current: '{assessment.assessment_status}').",
        )
    clean_reason = (reason or "").strip()
    if len(clean_reason) < 3:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A reason is mandatory when returning an assessment for correction.",
        )

    old_status = assessment.assessment_status
    assessment.assessment_status = "RETURNED"
    assessment.return_reason = clean_reason
    assessment.updated_at = datetime.utcnow()

    _record_history(
        db=db,
        assessment_id=assessment.id,
        action="RETURNED",
        performed_by=current_user.user_id,
        previous_values={"assessment_status": old_status},
        new_values={"assessment_status": "RETURNED", "return_reason": clean_reason},
        reason=clean_reason,
    )
    db.commit()
    db.refresh(assessment)

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=assessment.company_id,
        action="RETURN_ASSESSMENT",
        entity_type="TrainingAssessment",
        entity_id=assessment.id,
        description=f"Training assessment returned for correction: {clean_reason}",
        old_values={"assessment_status": old_status},
        new_values={"assessment_status": "RETURNED"},
    )
    return assessment


def delete_assessment(
    db: Session,
    assessment: TrainingAssessment,
    current_user: User,
) -> None:
    """Delete an assessment and audit the removal."""
    old_vals = {
        "engineer_id": str(assessment.engineer_id),
        "training_record_id": str(assessment.training_record_id),
        "assessment_date": str(assessment.assessment_date),
        "total_score": float(assessment.total_score) if assessment.total_score is not None else None,
        "rag_classification": assessment.rag_classification,
        "assessment_status": assessment.assessment_status,
        "revision_number": assessment.revision_number,
    }
    company_id = assessment.company_id
    assessment_id = assessment.id
    rev = assessment.revision_number

    db.delete(assessment)
    db.commit()

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=company_id,
        action="DELETE",
        entity_type="TrainingAssessment",
        entity_id=assessment_id,
        description=f"Deleted shift training assessment (rev {rev})",
        old_values=old_vals,
        new_values=None,
    )


def delete_training_record(
    db: Session,
    record: EngineerTrainingRecord,
    current_user: User,
) -> None:
    """Delete a training record (and any linked sessions/assessments) and audit the removal."""
    company_id = record.company_id
    record_id = record.id
    linked_assessments = list(
        db.scalars(
            select(TrainingAssessment).where(
                TrainingAssessment.training_record_id == record.id
            )
        ).all()
    )
    old_vals = {
        "engineer_id": str(record.engineer_id),
        "training_status": record.training_status,
        "start_date": str(record.start_date) if record.start_date else None,
        "trainer_name": record.trainer_name,
        "sessions_deleted": len(record.sessions or []),
        "assessments_deleted": len(linked_assessments),
    }

    for a in linked_assessments:
        db.delete(a)
    db.flush()

    db.delete(record)
    db.commit()

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=company_id,
        action="DELETE",
        entity_type="EngineerTrainingRecord",
        entity_id=record_id,
        description=(
            f"Deleted shift training record "
            f"(removed {old_vals['sessions_deleted']} session(s), {old_vals['assessments_deleted']} assessment(s))"
        ),
        old_values=old_vals,
        new_values=None,
    )


def list_assessments(
    db: Session,
    company_ids: Optional[Union[UUID, List[UUID]]] = None,
    engineer_id: Optional[UUID] = None,
    assessor_user_id: Optional[UUID] = None,
    rag: Optional[str] = None,
    assessment_status: Optional[str] = None,
    training_status: Optional[str] = None,
    search: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    sort_by: Optional[str] = None,
    sort_order: str = "desc",
    page: int = 1,
    page_size: int = 20,
) -> Dict[str, Any]:
    stmt = (
        select(TrainingAssessment)
        .join(Engineer, TrainingAssessment.engineer_id == Engineer.engineer_id)
        .join(EngineerTrainingRecord, TrainingAssessment.training_record_id == EngineerTrainingRecord.id)
    )
    stmt = _apply_company_scope(stmt, TrainingAssessment.company_id, company_ids)
    if engineer_id:
        stmt = stmt.where(TrainingAssessment.engineer_id == engineer_id)
    if assessor_user_id:
        stmt = stmt.where(TrainingAssessment.assessor_user_id == assessor_user_id)
    if rag and rag.upper() != "ALL":
        stmt = stmt.where(TrainingAssessment.rag_classification == rag.upper())
    if assessment_status and assessment_status.upper() != "ALL":
        stmt = stmt.where(TrainingAssessment.assessment_status == assessment_status.upper())
    if training_status and training_status.upper() != "ALL":
        stmt = stmt.where(EngineerTrainingRecord.training_status == training_status.upper())
    if start_date:
        stmt = stmt.where(TrainingAssessment.assessment_date >= start_date)
    if end_date:
        stmt = stmt.where(TrainingAssessment.assessment_date <= end_date)
    if search and search.strip():
        like = f"%{search.strip()}%"
        stmt = stmt.where(
            or_(
                Engineer.engineer_name.ilike(like),
                Engineer.orbit_id.ilike(like),
                Engineer.lam_id.ilike(like),
            )
        )

    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    total_pages = math.ceil(total / page_size) if page_size > 0 else 0

    sort_map = {
        "engineer_name": Engineer.engineer_name,
        "assessment_date": TrainingAssessment.assessment_date,
        "total_score": TrainingAssessment.total_score,
        "rag_classification": TrainingAssessment.rag_classification,
        "assessment_status": TrainingAssessment.assessment_status,
        "created_at": TrainingAssessment.created_at,
    }
    col = sort_map.get(sort_by or "", TrainingAssessment.created_at)
    order = col.asc().nullslast() if (sort_order or "").lower() == "asc" else col.desc().nullslast()

    rows = list(
        db.scalars(
            stmt.order_by(order, TrainingAssessment.id.asc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        ).all()
    )
    return {
        "items": [serialize_assessment(db, a) for a in rows],
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
    }


def get_training_overview(
    db: Session,
    company_ids: Optional[Union[UUID, List[UUID]]] = None,
) -> Dict[str, Any]:
    rec_stmt = _apply_company_scope(select(EngineerTrainingRecord), EngineerTrainingRecord.company_id, company_ids)
    records = list(db.scalars(rec_stmt).all())

    a_stmt = _apply_company_scope(select(TrainingAssessment), TrainingAssessment.company_id, company_ids)
    assessments = list(db.scalars(a_stmt.order_by(TrainingAssessment.updated_at.desc())).all())

    eng_with_training = len({r.engineer_id for r in records})
    in_progress = sum(1 for r in records if r.training_status == "IN_PROGRESS")
    completed = sum(1 for r in records if r.training_status == "COMPLETED")

    awaiting_review = [a for a in assessments if a.assessment_status == "SUBMITTED"]
    drafts = [a for a in assessments if a.assessment_status == "DRAFT"]
    approved = [a for a in assessments if a.assessment_status == "APPROVED"]

    # Latest approved assessment per engineer for RAG counts & average score
    latest_approved_by_eng: Dict[UUID, TrainingAssessment] = {}
    for a in sorted(approved, key=lambda x: (x.approved_at or x.updated_at or x.created_at), reverse=True):
        if a.engineer_id not in latest_approved_by_eng:
            latest_approved_by_eng[a.engineer_id] = a

    latest_list = list(latest_approved_by_eng.values())
    scored = [float(a.total_score) for a in latest_list if a.total_score is not None]
    avg_score = round(sum(scored) / len(scored), 2) if scored else None

    green = sum(1 for a in latest_list if a.rag_classification == "GREEN")
    amber = sum(1 for a in latest_list if a.rag_classification == "AMBER")
    red = sum(1 for a in latest_list if a.rag_classification == "RED")

    requiring_improvement = [
        serialize_assessment(db, a)
        for a in latest_list
        if a.rag_classification in ("RED", "AMBER")
    ]

    return {
        "total_engineers_with_training": eng_with_training,
        "training_in_progress": in_progress,
        "training_completed": completed,
        "assessments_awaiting_review": len(awaiting_review),
        "assessments_draft": len(drafts),
        "average_approved_score": avg_score,
        "green_engineers": green,
        "amber_engineers": amber,
        "red_engineers": red,
        "rag_distribution": {"GREEN": green, "AMBER": amber, "RED": red},
        "recent_activity": [serialize_assessment(db, a) for a in assessments[:10]],
        "pending_reviews": [serialize_assessment(db, a) for a in awaiting_review[:10]],
        "engineers_requiring_improvement": requiring_improvement[:10],
    }


def export_assessments_csv(
    db: Session,
    company_ids: Optional[Union[UUID, List[UUID]]] = None,
    assessment_status: Optional[str] = None,
    rag: Optional[str] = None,
) -> str:
    data = list_assessments(
        db=db,
        company_ids=company_ids,
        assessment_status=assessment_status,
        rag=rag,
        page=1,
        page_size=1000,
    )
    output = io.StringIO()
    writer = csv.writer(output)
    headers = [
        "Engineer Name",
        "Orbit ID",
        "LAM ID",
        "Company",
        "Trainer / Assessor",
        "Training Start Date",
        "Training Completion Date",
        "Laptop Issue Date",
        "Assessment Date",
        "Safety Score",
        "Learning Attitude",
        "Ownership",
        "Behaviour",
        "Confidence",
        "Mindset",
        "Communication",
        "Total Score",
        "RAG Classification",
        "Assessment Status",
        "Analysis by engineer",
        "Strengths Observed",
        "Areas Requiring Improvement",
        "Recommended Actions",
        "Additional Remarks",
    ]
    writer.writerow(headers)

    for item in data["items"]:
        score_map = {s["criterion_key"]: s["score"] for s in item.get("scores", [])}
        writer.writerow([
            item.get("engineer_name") or "",
            item.get("orbit_id") or "",
            item.get("lam_id") or "",
            item.get("company_name") or "",
            item.get("assessor_name") or "",
            item.get("training_start_date") or "",
            item.get("training_completion_date") or "",
            item.get("laptop_issue_date") or "",
            item.get("assessment_date") or "",
            score_map.get("SAFETY", ""),
            score_map.get("LEARNING_ATTITUDE", ""),
            score_map.get("OWNERSHIP", ""),
            score_map.get("BEHAVIOUR", ""),
            score_map.get("CONFIDENCE", ""),
            score_map.get("MINDSET", ""),
            score_map.get("COMMUNICATION", ""),
            item.get("total_score") if item.get("total_score") is not None else "",
            item.get("rag_classification") or "",
            item.get("assessment_status") or "",
            item.get("analysis_by_engineer") or "",
            item.get("strengths") or "",
            item.get("improvement_areas") or "",
            item.get("recommended_actions") or "",
            item.get("additional_remarks") or "",
        ])

    return output.getvalue()

