from datetime import date, datetime
from decimal import Decimal
from typing import Any, Dict, List, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


CRITERION_KEYS = (
    "SAFETY",
    "LEARNING_ATTITUDE",
    "OWNERSHIP",
    "BEHAVIOUR",
    "CONFIDENCE",
    "MINDSET",
    "COMMUNICATION",
)

CRITERION_LABELS: Dict[str, str] = {
    "SAFETY": "Safety Score",
    "LEARNING_ATTITUDE": "Learning Attitude",
    "OWNERSHIP": "Ownership",
    "BEHAVIOUR": "Behaviour",
    "CONFIDENCE": "Confidence",
    "MINDSET": "Mindset",
    "COMMUNICATION": "Communication",
}

TRAINING_STATUSES = ("NOT_STARTED", "SCHEDULED", "IN_PROGRESS", "COMPLETED", "ON_HOLD")
TRAINING_STAGES = ("PRE_LAPTOP", "POST_LAPTOP")
ASSESSMENT_STATUSES = ("DRAFT", "SUBMITTED", "RETURNED", "APPROVED")


# --- Training Programs ---
class TrainingProgramResponse(BaseModel):
    id: UUID
    company_id: Optional[UUID] = None
    name: str
    description: Optional[str] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


# --- Authorized Trainers ---
class TrainingTrainerOption(BaseModel):
    user_id: UUID
    full_name: str
    email: Optional[str] = None
    role: str
    model_config = ConfigDict(from_attributes=True)


# --- Unified Record Activity History ---
class TrainingActivityItem(BaseModel):
    id: UUID
    source: str
    action: str
    description: str
    performed_by: Optional[UUID] = None
    performed_by_name: Optional[str] = None
    reason: Optional[str] = None
    created_at: datetime


# --- Training Sessions ---
class TrainingSessionCreate(BaseModel):
    session_date: date
    training_stage: str = "PRE_LAPTOP"
    topic: str = Field(..., min_length=1, max_length=255)
    trainer_user_id: Optional[UUID] = None
    trainer_name: Optional[str] = Field(None, max_length=150)
    duration: Optional[str] = Field(None, max_length=50)
    remarks: Optional[str] = None

    @field_validator("training_stage")
    @classmethod
    def validate_stage(cls, v: str) -> str:
        val = v.strip().upper()
        if val not in TRAINING_STAGES:
            raise ValueError(f"training_stage must be one of {TRAINING_STAGES}")
        return val


class TrainingSessionUpdate(BaseModel):
    session_date: Optional[date] = None
    training_stage: Optional[str] = None
    topic: Optional[str] = Field(None, min_length=1, max_length=255)
    trainer_user_id: Optional[UUID] = None
    trainer_name: Optional[str] = Field(None, max_length=150)
    duration: Optional[str] = Field(None, max_length=50)
    remarks: Optional[str] = None

    @field_validator("training_stage")
    @classmethod
    def validate_stage(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return None
        val = v.strip().upper()
        if val not in TRAINING_STAGES:
            raise ValueError(f"training_stage must be one of {TRAINING_STAGES}")
        return val


class TrainingSessionResponse(BaseModel):
    id: UUID
    training_record_id: UUID
    session_date: date
    training_stage: str
    topic: str
    trainer_user_id: Optional[UUID] = None
    trainer_name: Optional[str] = None
    duration: Optional[str] = None
    remarks: Optional[str] = None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


# --- Training Records ---
class TrainingRecordCreate(BaseModel):
    engineer_id: UUID
    training_program_id: Optional[UUID] = None
    program_name: Optional[str] = Field(None, max_length=150)
    trainer_user_id: Optional[UUID] = None
    trainer_name: Optional[str] = Field(None, max_length=150)
    training_status: str = "NOT_STARTED"
    start_date: Optional[date] = None
    completion_date: Optional[date] = None
    laptop_issue_date: Optional[date] = None
    remarks: Optional[str] = None

    @field_validator("training_status")
    @classmethod
    def validate_status(cls, v: str) -> str:
        val = v.strip().upper()
        if val not in TRAINING_STATUSES:
            raise ValueError(f"training_status must be one of {TRAINING_STATUSES}")
        return val


class TrainingRecordBulkCreate(BaseModel):
    engineer_ids: List[UUID] = Field(..., min_length=1)
    training_program_id: Optional[UUID] = None
    program_name: Optional[str] = Field(None, max_length=150)
    trainer_user_id: Optional[UUID] = None
    trainer_name: Optional[str] = Field(None, max_length=150)
    training_status: str = "NOT_STARTED"
    start_date: Optional[date] = None
    remarks: Optional[str] = None

    @field_validator("training_status")
    @classmethod
    def validate_status(cls, v: str) -> str:
        val = v.strip().upper()
        if val not in TRAINING_STATUSES:
            raise ValueError(f"training_status must be one of {TRAINING_STATUSES}")
        return val


class TrainingRecordUpdate(BaseModel):
    training_program_id: Optional[UUID] = None
    program_name: Optional[str] = Field(None, max_length=150)
    trainer_user_id: Optional[UUID] = None
    trainer_name: Optional[str] = Field(None, max_length=150)
    training_status: Optional[str] = None
    start_date: Optional[date] = None
    completion_date: Optional[date] = None
    laptop_issue_date: Optional[date] = None
    remarks: Optional[str] = None

    @field_validator("training_status")
    @classmethod
    def validate_status(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return None
        val = v.strip().upper()
        if val not in TRAINING_STATUSES:
            raise ValueError(f"training_status must be one of {TRAINING_STATUSES}")
        return val


class TrainingRecordCompleteRequest(BaseModel):
    completion_date: Optional[date] = None
    remarks: Optional[str] = None


class TrainingRecordResponse(BaseModel):
    id: UUID
    company_id: UUID
    company_name: Optional[str] = None
    engineer_id: UUID
    engineer_name: Optional[str] = None
    orbit_id: Optional[str] = None
    lam_id: Optional[str] = None
    training_program_id: Optional[UUID] = None
    program_name: Optional[str] = None
    trainer_user_id: Optional[UUID] = None
    trainer_name: Optional[str] = None
    training_status: str
    start_date: Optional[date] = None
    completion_date: Optional[date] = None
    laptop_issue_date: Optional[date] = None
    remarks: Optional[str] = None
    sessions_count: int = 0
    sessions: List[TrainingSessionResponse] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


# --- Assessments ---
class AssessmentScoreInput(BaseModel):
    criterion_key: str
    score: float

    @field_validator("criterion_key")
    @classmethod
    def validate_criterion(cls, v: str) -> str:
        val = v.strip().upper()
        if val not in CRITERION_KEYS:
            raise ValueError(f"Invalid criterion_key '{v}'. Must be one of {CRITERION_KEYS}")
        return val

    @field_validator("score")
    @classmethod
    def validate_score(cls, v: float) -> float:
        if v < 0 or v > 10:
            raise ValueError("Score must be between 0 and 10")
        return round(float(v), 2)


class AssessmentScoreResponse(BaseModel):
    id: UUID
    assessment_id: UUID
    criterion_key: str
    criterion_label: Optional[str] = None
    score: float
    model_config = ConfigDict(from_attributes=True)


class TrainingAssessmentCreate(BaseModel):
    training_record_id: UUID
    assessment_date: date
    assessor_user_id: Optional[UUID] = None
    safety_score: Optional[int] = Field(None, ge=0, le=10)
    learning_attitude_score: Optional[int] = Field(None, ge=0, le=10)
    ownership_score: Optional[int] = Field(None, ge=0, le=10)
    behaviour_score: Optional[int] = Field(None, ge=0, le=10)
    confidence_score: Optional[int] = Field(None, ge=0, le=10)
    mindset_score: Optional[int] = Field(None, ge=0, le=10)
    communication_score: Optional[int] = Field(None, ge=0, le=10)
    scores: List[AssessmentScoreInput] = Field(default_factory=list)
    analysis_by_engineer: Optional[str] = None
    strengths: Optional[str] = None
    improvement_areas: Optional[str] = None
    recommended_actions: Optional[str] = None
    additional_remarks: Optional[str] = None


class TrainingAssessmentUpdate(BaseModel):
    assessment_date: Optional[date] = None
    safety_score: Optional[int] = Field(None, ge=0, le=10)
    learning_attitude_score: Optional[int] = Field(None, ge=0, le=10)
    ownership_score: Optional[int] = Field(None, ge=0, le=10)
    behaviour_score: Optional[int] = Field(None, ge=0, le=10)
    confidence_score: Optional[int] = Field(None, ge=0, le=10)
    mindset_score: Optional[int] = Field(None, ge=0, le=10)
    communication_score: Optional[int] = Field(None, ge=0, le=10)
    scores: Optional[List[AssessmentScoreInput]] = None
    analysis_by_engineer: Optional[str] = None
    strengths: Optional[str] = None
    improvement_areas: Optional[str] = None
    recommended_actions: Optional[str] = None
    additional_remarks: Optional[str] = None


class AssessmentReturnRequest(BaseModel):
    reason: str = Field(..., min_length=3, max_length=2000)


class AssessmentApproveRequest(BaseModel):
    reason: Optional[str] = None


class TrainingAssessmentHistoryResponse(BaseModel):
    id: UUID
    assessment_id: UUID
    action: str
    previous_values: Optional[Dict[str, Any]] = None
    new_values: Optional[Dict[str, Any]] = None
    performed_by: Optional[UUID] = None
    performed_by_name: Optional[str] = None
    reason: Optional[str] = None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class TrainingAssessmentResponse(BaseModel):
    id: UUID
    training_record_id: UUID
    engineer_id: UUID
    engineer_name: Optional[str] = None
    orbit_id: Optional[str] = None
    lam_id: Optional[str] = None
    company_id: UUID
    company_name: Optional[str] = None
    assessor_user_id: Optional[UUID] = None
    assessor_name: Optional[str] = None
    training_status: Optional[str] = None
    training_start_date: Optional[date] = None
    training_completion_date: Optional[date] = None
    laptop_issue_date: Optional[date] = None
    assessment_date: date
    safety_score: Optional[int] = None
    learning_attitude_score: Optional[int] = None
    ownership_score: Optional[int] = None
    behaviour_score: Optional[int] = None
    confidence_score: Optional[int] = None
    mindset_score: Optional[int] = None
    communication_score: Optional[int] = None
    total_score: Optional[float] = None
    max_score: float = 70.0
    rag_classification: Optional[str] = None
    analysis_by_engineer: Optional[str] = None
    strengths: Optional[str] = None
    improvement_areas: Optional[str] = None
    recommended_actions: Optional[str] = None
    additional_remarks: Optional[str] = None
    assessment_status: str
    return_reason: Optional[str] = None
    revision_number: int = 1
    submitted_at: Optional[datetime] = None
    approved_by: Optional[UUID] = None
    approved_by_name: Optional[str] = None
    approved_at: Optional[datetime] = None
    scores: List[AssessmentScoreResponse] = Field(default_factory=list)
    history: List[TrainingAssessmentHistoryResponse] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


# --- Overview Dashboard ---
class TrainingRagDistribution(BaseModel):
    GREEN: int = 0
    AMBER: int = 0
    RED: int = 0


class TrainingOverviewResponse(BaseModel):
    total_engineers_with_training: int = 0
    training_in_progress: int = 0
    training_completed: int = 0
    assessments_awaiting_review: int = 0
    assessments_draft: int = 0
    average_approved_score: Optional[float] = None
    green_engineers: int = 0
    amber_engineers: int = 0
    red_engineers: int = 0
    rag_distribution: TrainingRagDistribution = Field(default_factory=TrainingRagDistribution)
    recent_activity: List[TrainingAssessmentResponse] = Field(default_factory=list)
    pending_reviews: List[TrainingAssessmentResponse] = Field(default_factory=list)
    engineers_requiring_improvement: List[TrainingAssessmentResponse] = Field(default_factory=list)


class EngineerTrainingSummaryResponse(BaseModel):
    engineer_id: UUID
    training_records: List[TrainingRecordResponse] = Field(default_factory=list)
    latest_approved_assessment: Optional[TrainingAssessmentResponse] = None
    assessments: List[TrainingAssessmentResponse] = Field(default_factory=list)

