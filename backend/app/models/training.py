import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import List, Optional
from uuid import UUID

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    JSON,
    Numeric,
    String,
    Text,
    UniqueConstraint,
    UUID as SQLAlchemyUUID,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class TrainingProgram(Base):
    __tablename__ = "training_programs"

    id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID, primary_key=True, default=uuid.uuid4
    )
    company_id: Mapped[Optional[UUID]] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("companies.company_id", ondelete="RESTRICT"),
        nullable=True,
        index=True,
    )
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    records: Mapped[List["EngineerTrainingRecord"]] = relationship(
        "EngineerTrainingRecord", back_populates="program"
    )


class EngineerTrainingRecord(Base):
    __tablename__ = "engineer_training_records"

    id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID, primary_key=True, default=uuid.uuid4
    )
    company_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("companies.company_id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    engineer_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("engineers.engineer_id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    training_program_id: Mapped[Optional[UUID]] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("training_programs.id", ondelete="SET NULL"),
        nullable=True,
    )
    trainer_user_id: Mapped[Optional[UUID]] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("users.user_id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    trainer_name: Mapped[Optional[str]] = mapped_column(String(150), nullable=True)
    training_status: Mapped[str] = mapped_column(
        String(30), nullable=False, default="NOT_STARTED"
    )
    start_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    completion_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    laptop_issue_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    remarks: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    program: Mapped[Optional[TrainingProgram]] = relationship(
        "TrainingProgram", back_populates="records"
    )
    sessions: Mapped[List["TrainingSession"]] = relationship(
        "TrainingSession",
        back_populates="training_record",
        cascade="all, delete-orphan",
        order_by="TrainingSession.session_date.asc()",
    )
    assessments: Mapped[List["TrainingAssessment"]] = relationship(
        "TrainingAssessment",
        back_populates="training_record",
        order_by="TrainingAssessment.created_at.desc()",
    )

    __table_args__ = (
        CheckConstraint(
            "training_status IN ('NOT_STARTED', 'SCHEDULED', 'IN_PROGRESS', 'COMPLETED', 'ON_HOLD')",
            name="ck_etr_training_status",
        ),
        Index("ix_etr_company_status", "company_id", "training_status"),
    )


class TrainingSession(Base):
    __tablename__ = "training_sessions"

    id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID, primary_key=True, default=uuid.uuid4
    )
    training_record_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("engineer_training_records.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    session_date: Mapped[date] = mapped_column(Date, nullable=False)
    training_stage: Mapped[str] = mapped_column(String(20), nullable=False)
    topic: Mapped[str] = mapped_column(String(255), nullable=False)
    trainer_user_id: Mapped[Optional[UUID]] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("users.user_id", ondelete="SET NULL"),
        nullable=True,
    )
    trainer_name: Mapped[Optional[str]] = mapped_column(String(150), nullable=True)
    duration: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    remarks: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )

    training_record: Mapped[EngineerTrainingRecord] = relationship(
        "EngineerTrainingRecord", back_populates="sessions"
    )

    __table_args__ = (
        CheckConstraint(
            "training_stage IN ('PRE_LAPTOP', 'POST_LAPTOP')",
            name="ck_training_sessions_stage",
        ),
    )


class TrainingAssessment(Base):
    __tablename__ = "training_assessments"

    id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID, primary_key=True, default=uuid.uuid4
    )
    training_record_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("engineer_training_records.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    engineer_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("engineers.engineer_id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    company_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("companies.company_id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    assessor_user_id: Mapped[Optional[UUID]] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("users.user_id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    assessment_date: Mapped[date] = mapped_column(Date, nullable=False)
    safety_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    learning_attitude_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    ownership_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    behaviour_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    confidence_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    mindset_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    communication_score: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    total_score: Mapped[Optional[Decimal]] = mapped_column(Numeric(5, 2), nullable=True)
    rag_classification: Mapped[Optional[str]] = mapped_column(String(10), nullable=True)
    analysis_by_engineer: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    strengths: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    improvement_areas: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    recommended_actions: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    additional_remarks: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    assessment_status: Mapped[str] = mapped_column(
        String(20), nullable=False, default="DRAFT"
    )
    return_reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    revision_number: Mapped[int] = mapped_column(default=1, nullable=False)
    submitted_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    approved_by: Mapped[Optional[UUID]] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("users.user_id", ondelete="SET NULL"),
        nullable=True,
    )
    approved_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    training_record: Mapped[EngineerTrainingRecord] = relationship(
        "EngineerTrainingRecord", back_populates="assessments"
    )
    history: Mapped[List["TrainingAssessmentHistory"]] = relationship(
        "TrainingAssessmentHistory",
        back_populates="assessment",
        cascade="all, delete-orphan",
        order_by="TrainingAssessmentHistory.created_at.desc()",
    )

    __table_args__ = (
        CheckConstraint(
            "assessment_status IN ('DRAFT', 'SUBMITTED', 'RETURNED', 'APPROVED')",
            name="ck_ta_assessment_status",
        ),
        CheckConstraint(
            "rag_classification IS NULL OR rag_classification IN ('GREEN', 'AMBER', 'RED')",
            name="ck_ta_rag_classification",
        ),
        CheckConstraint(
            "total_score IS NULL OR (total_score >= 0 AND total_score <= 70)",
            name="ck_ta_total_score_range",
        ),
        CheckConstraint("safety_score IS NULL OR (safety_score >= 0 AND safety_score <= 10)", name="ck_ta_safety_score"),
        CheckConstraint("learning_attitude_score IS NULL OR (learning_attitude_score >= 0 AND learning_attitude_score <= 10)", name="ck_ta_learning_attitude_score"),
        CheckConstraint("ownership_score IS NULL OR (ownership_score >= 0 AND ownership_score <= 10)", name="ck_ta_ownership_score"),
        CheckConstraint("behaviour_score IS NULL OR (behaviour_score >= 0 AND behaviour_score <= 10)", name="ck_ta_behaviour_score"),
        CheckConstraint("confidence_score IS NULL OR (confidence_score >= 0 AND confidence_score <= 10)", name="ck_ta_confidence_score"),
        CheckConstraint("mindset_score IS NULL OR (mindset_score >= 0 AND mindset_score <= 10)", name="ck_ta_mindset_score"),
        CheckConstraint("communication_score IS NULL OR (communication_score >= 0 AND communication_score <= 10)", name="ck_ta_communication_score"),
        Index("ix_ta_company_status", "company_id", "assessment_status"),
        Index("ix_ta_company_rag", "company_id", "rag_classification"),
    )


class TrainingAssessmentScore(Base):
    __tablename__ = "training_assessment_scores"

    id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID, primary_key=True, default=uuid.uuid4
    )
    assessment_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("training_assessments.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    criterion_key: Mapped[str] = mapped_column(String(40), nullable=False)
    score: Mapped[Decimal] = mapped_column(Numeric(4, 2), nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "assessment_id",
            "criterion_key",
            name="uq_tas_assessment_criterion",
        ),
        CheckConstraint(
            "criterion_key IN ('SAFETY', 'LEARNING_ATTITUDE', 'OWNERSHIP', 'BEHAVIOUR', 'CONFIDENCE', 'MINDSET', 'COMMUNICATION')",
            name="ck_tas_criterion_key",
        ),
        CheckConstraint(
            "score >= 0 AND score <= 10",
            name="ck_tas_score_range",
        ),
    )


class TrainingAssessmentHistory(Base):
    __tablename__ = "training_assessment_history"

    id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID, primary_key=True, default=uuid.uuid4
    )
    assessment_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("training_assessments.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    action: Mapped[str] = mapped_column(String(50), nullable=False)
    previous_values: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    new_values: Mapped[Optional[dict]] = mapped_column(JSON, nullable=True)
    performed_by: Mapped[Optional[UUID]] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("users.user_id", ondelete="SET NULL"),
        nullable=True,
    )
    reason: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=False
    )

    assessment: Mapped[TrainingAssessment] = relationship(
        "TrainingAssessment", back_populates="history"
    )

