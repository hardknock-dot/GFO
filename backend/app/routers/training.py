import logging
from datetime import date
from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.engineer import Engineer
from app.models.training import (
    EngineerTrainingRecord,
    TrainingAssessment,
    TrainingProgram,
    TrainingSession,
)
from app.models.user import User
from app.schemas.pagination import PaginatedResponse
from app.schemas.training import (
    AssessmentApproveRequest,
    AssessmentReturnRequest,
    EngineerTrainingSummaryResponse,
    TrainingAssessmentCreate,
    TrainingAssessmentHistoryResponse,
    TrainingAssessmentResponse,
    TrainingAssessmentUpdate,
    TrainingOverviewResponse,
    TrainingProgramResponse,
    TrainingActivityItem,
    TrainingRecordBulkCreate,
    TrainingRecordCompleteRequest,
    TrainingRecordCreate,
    TrainingRecordResponse,
    TrainingRecordUpdate,
    TrainingSessionCreate,
    TrainingSessionResponse,
    TrainingSessionUpdate,
    TrainingTrainerOption,
)
from app.services import training_service
from app.services.auth_service import enforce_company_isolation, get_current_user

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/training",
    tags=["training"],
    dependencies=[Depends(get_current_user)],
)


def _get_record_or_404(db: Session, record_id: UUID, current_user: User) -> EngineerTrainingRecord:
    rec = db.get(EngineerTrainingRecord, record_id)
    if not rec:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Training record not found.")
    enforce_company_isolation(db, current_user, rec.company_id)
    return rec


def _get_assessment_or_404(db: Session, assessment_id: UUID, current_user: User) -> TrainingAssessment:
    a = db.get(TrainingAssessment, assessment_id)
    if not a:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Training assessment not found.")
    enforce_company_isolation(db, current_user, a.company_id)
    return a


@router.get("/programs", response_model=List[TrainingProgramResponse])
def list_training_programs(
    company_id: Optional[UUID] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    validated = enforce_company_isolation(db, current_user, [company_id] if company_id else None)
    stmt = select(TrainingProgram).where(TrainingProgram.is_active.is_(True))
    if validated is not None:
        cids = validated if isinstance(validated, list) else [validated]
        stmt = stmt.where((TrainingProgram.company_id.is_(None)) | (TrainingProgram.company_id.in_(cids)))
    return list(db.scalars(stmt.order_by(TrainingProgram.name.asc())).all())


@router.get("/trainers", response_model=List[TrainingTrainerOption])
def list_training_trainers(
    company_id: Optional[UUID] = Query(None),
    company_ids: Optional[List[UUID]] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    target_cids = company_ids if company_ids is not None else ([company_id] if company_id else None)
    validated_cids = enforce_company_isolation(db, current_user, target_cids)
    return training_service.list_authorized_trainers(db, validated_cids)


@router.get("/records/{record_id}/activity", response_model=List[TrainingActivityItem])
def get_training_record_activity(
    record_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    rec = _get_record_or_404(db, record_id, current_user)
    return training_service.get_training_record_activity(db, rec)


@router.get("/overview", response_model=TrainingOverviewResponse)
def get_training_overview(
    company_id: Optional[UUID] = Query(None),
    company_ids: Optional[List[UUID]] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    target_cids = company_ids if company_ids is not None else ([company_id] if company_id else None)
    validated_cids = enforce_company_isolation(db, current_user, target_cids)
    try:
        return training_service.get_training_overview(db, validated_cids)
    except HTTPException:
        raise
    except Exception:
        logger.exception(
            "Error computing training overview for user=%s company_id=%s",
            current_user.user_id,
            company_id,
        )
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to load training overview.",
        )


@router.get("/records", response_model=PaginatedResponse[TrainingRecordResponse])
def list_training_records(
    company_id: Optional[UUID] = Query(None),
    company_ids: Optional[List[UUID]] = Query(None),
    engineer_id: Optional[UUID] = Query(None),
    training_status: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=200),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    target_cids = company_ids if company_ids is not None else ([company_id] if company_id else None)
    validated_cids = enforce_company_isolation(db, current_user, target_cids)
    return training_service.list_training_records(
        db=db,
        company_ids=validated_cids,
        engineer_id=engineer_id,
        training_status=training_status,
        search=search,
        page=page,
        page_size=page_size,
    )


@router.post("/records", response_model=TrainingRecordResponse, status_code=status.HTTP_201_CREATED)
def create_training_record(
    data: TrainingRecordCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_trainer_or_management_write(current_user)
    eng = db.get(Engineer, data.engineer_id)
    if not eng:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Engineer not found.")
    enforce_company_isolation(db, current_user, eng.company_id)
    rec = training_service.create_training_record(db, data, current_user)
    return training_service.serialize_record(db, rec)


@router.post("/records/bulk", response_model=List[TrainingRecordResponse], status_code=status.HTTP_201_CREATED)
def create_training_records_bulk(
    data: TrainingRecordBulkCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_trainer_or_management_write(current_user)
    unique_ids = list(dict.fromkeys(data.engineer_ids))
    if not unique_ids:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Select at least one engineer.")

    engineers: List[Engineer] = []
    for eid in unique_ids:
        eng = db.get(Engineer, eid)
        if not eng:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Engineer {eid} not found.")
        enforce_company_isolation(db, current_user, eng.company_id)
        engineers.append(eng)

    records = training_service.create_training_records_bulk(db, engineers, data, current_user)
    return [training_service.serialize_record(db, r) for r in records]


@router.get("/records/{record_id}", response_model=TrainingRecordResponse)
def get_training_record(
    record_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    rec = _get_record_or_404(db, record_id, current_user)
    return training_service.serialize_record(db, rec, include_sessions=True)


@router.put("/records/{record_id}", response_model=TrainingRecordResponse)
def update_training_record(
    record_id: UUID,
    data: TrainingRecordUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_trainer_or_management_write(current_user)
    rec = _get_record_or_404(db, record_id, current_user)
    updated = training_service.update_training_record(db, rec, data, current_user)
    return training_service.serialize_record(db, updated, include_sessions=True)


@router.delete("/records/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_training_record(
    record_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_trainer_or_management_write(current_user)
    rec = _get_record_or_404(db, record_id, current_user)
    training_service.delete_training_record(db, rec, current_user)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/records/{record_id}/complete", response_model=TrainingRecordResponse)
def complete_training_record(
    record_id: UUID,
    data: TrainingRecordCompleteRequest = TrainingRecordCompleteRequest(),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_trainer_or_management_write(current_user)
    rec = _get_record_or_404(db, record_id, current_user)
    updated = training_service.complete_training_record(db, rec, data, current_user)
    return training_service.serialize_record(db, updated, include_sessions=True)


@router.get("/records/{record_id}/sessions", response_model=List[TrainingSessionResponse])
def list_training_sessions(
    record_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    rec = _get_record_or_404(db, record_id, current_user)
    uids = {s.trainer_user_id for s in rec.sessions}
    users = training_service._user_map(db, uids)
    return [training_service.serialize_session(s, users) for s in rec.sessions]


@router.post("/records/{record_id}/sessions", response_model=TrainingSessionResponse, status_code=status.HTTP_201_CREATED)
def add_training_session(
    record_id: UUID,
    data: TrainingSessionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_trainer_or_management_write(current_user)
    rec = _get_record_or_404(db, record_id, current_user)
    session = training_service.add_training_session(db, rec, data, current_user)
    users = training_service._user_map(db, {session.trainer_user_id})
    return training_service.serialize_session(session, users)


@router.put("/sessions/{session_id}", response_model=TrainingSessionResponse)
def update_training_session(
    session_id: UUID,
    data: TrainingSessionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_trainer_or_management_write(current_user)
    session = db.get(TrainingSession, session_id)
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Training session not found.")
    rec = _get_record_or_404(db, session.training_record_id, current_user)
    updated = training_service.update_training_session(db, session, rec, data, current_user)
    users = training_service._user_map(db, {updated.trainer_user_id})
    return training_service.serialize_session(updated, users)


@router.get("/assessments/export/csv")
def export_training_assessments_csv(
    company_id: Optional[UUID] = Query(None),
    company_ids: Optional[List[UUID]] = Query(None),
    assessment_status: Optional[str] = Query(None),
    rag: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    target_cids = company_ids if company_ids is not None else ([company_id] if company_id else None)
    validated_cids = enforce_company_isolation(db, current_user, target_cids)
    csv_text = training_service.export_assessments_csv(
        db=db,
        company_ids=validated_cids,
        assessment_status=assessment_status,
        rag=rag,
    )
    return Response(
        content=csv_text,
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="shift_training_assessments.csv"'},
    )


@router.get("/assessments", response_model=PaginatedResponse[TrainingAssessmentResponse])
def list_assessments(
    company_id: Optional[UUID] = Query(None),
    company_ids: Optional[List[UUID]] = Query(None),
    engineer_id: Optional[UUID] = Query(None),
    assessor_user_id: Optional[UUID] = Query(None),
    rag: Optional[str] = Query(None),
    assessment_status: Optional[str] = Query(None),
    training_status: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    sort_by: Optional[str] = Query(None),
    sort_order: str = Query("desc"),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=200),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    target_cids = company_ids if company_ids is not None else ([company_id] if company_id else None)
    validated_cids = enforce_company_isolation(db, current_user, target_cids)
    return training_service.list_assessments(
        db=db,
        company_ids=validated_cids,
        engineer_id=engineer_id,
        assessor_user_id=assessor_user_id,
        rag=rag,
        assessment_status=assessment_status,
        training_status=training_status,
        search=search,
        start_date=start_date,
        end_date=end_date,
        sort_by=sort_by,
        sort_order=sort_order,
        page=page,
        page_size=page_size,
    )


@router.post("/assessments", response_model=TrainingAssessmentResponse, status_code=status.HTTP_201_CREATED)
def create_assessment(
    data: TrainingAssessmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_trainer_or_management_write(current_user)
    rec = _get_record_or_404(db, data.training_record_id, current_user)
    a = training_service.create_assessment(db, rec, data, current_user)
    return training_service.serialize_assessment(db, a, include_history=True)


@router.get("/assessments/{assessment_id}", response_model=TrainingAssessmentResponse)
def get_assessment(
    assessment_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    a = _get_assessment_or_404(db, assessment_id, current_user)
    return training_service.serialize_assessment(db, a, include_history=True)


@router.put("/assessments/{assessment_id}", response_model=TrainingAssessmentResponse)
def update_assessment(
    assessment_id: UUID,
    data: TrainingAssessmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_trainer_or_management_write(current_user)
    a = _get_assessment_or_404(db, assessment_id, current_user)
    updated = training_service.update_assessment_draft(db, a, data, current_user)
    return training_service.serialize_assessment(db, updated, include_history=True)


@router.delete("/assessments/{assessment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_assessment(
    assessment_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_trainer_or_management_write(current_user)
    a = _get_assessment_or_404(db, assessment_id, current_user)
    training_service.delete_assessment(db, a, current_user)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/assessments/{assessment_id}/submit", response_model=TrainingAssessmentResponse)
def submit_assessment(
    assessment_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_trainer_or_management_write(current_user)
    a = _get_assessment_or_404(db, assessment_id, current_user)
    updated = training_service.submit_assessment(db, a, current_user)
    return training_service.serialize_assessment(db, updated, include_history=True)


@router.post("/assessments/{assessment_id}/approve", response_model=TrainingAssessmentResponse)
def approve_assessment(
    assessment_id: UUID,
    data: AssessmentApproveRequest = AssessmentApproveRequest(),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_assessment_approval_permission(current_user)
    a = _get_assessment_or_404(db, assessment_id, current_user)
    updated = training_service.approve_assessment(db, a, current_user, data.reason)
    return training_service.serialize_assessment(db, updated, include_history=True)


@router.post("/assessments/{assessment_id}/return", response_model=TrainingAssessmentResponse)
def return_assessment(
    assessment_id: UUID,
    data: AssessmentReturnRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_assessment_approval_permission(current_user)
    a = _get_assessment_or_404(db, assessment_id, current_user)
    updated = training_service.return_assessment(db, a, current_user, data.reason)
    return training_service.serialize_assessment(db, updated, include_history=True)


@router.get("/assessments/{assessment_id}/history", response_model=List[TrainingAssessmentHistoryResponse])
def get_assessment_history(
    assessment_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    a = _get_assessment_or_404(db, assessment_id, current_user)
    serialized = training_service.serialize_assessment(db, a, include_history=True)
    return serialized["history"]


@router.get("/engineers/{engineer_id}", response_model=EngineerTrainingSummaryResponse)
def get_engineer_training_summary(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    training_service.enforce_management_assessment_access(current_user)
    eng = db.get(Engineer, engineer_id)
    if not eng:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Engineer not found.")
    enforce_company_isolation(db, current_user, eng.company_id)

    records = list(
        db.scalars(
            select(EngineerTrainingRecord)
            .where(EngineerTrainingRecord.engineer_id == engineer_id)
            .order_by(EngineerTrainingRecord.created_at.desc())
        ).all()
    )
    assessments = list(
        db.scalars(
            select(TrainingAssessment)
            .where(TrainingAssessment.engineer_id == engineer_id)
            .order_by(TrainingAssessment.assessment_date.desc(), TrainingAssessment.created_at.desc())
        ).all()
    )
    approved = [a for a in assessments if a.assessment_status == "APPROVED"]
    latest_approved = (
        sorted(approved, key=lambda x: (x.approved_at or x.updated_at or x.created_at), reverse=True)[0]
        if approved
        else None
    )
    return {
        "engineer_id": engineer_id,
        "training_records": [training_service.serialize_record(db, r, include_sessions=True) for r in records],
        "latest_approved_assessment": training_service.serialize_assessment(db, latest_approved, include_history=True) if latest_approved else None,
        "assessments": [training_service.serialize_assessment(db, a, include_history=False) for a in assessments],
    }

