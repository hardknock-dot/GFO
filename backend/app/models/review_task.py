from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4
from sqlalchemy import String, DateTime, Text, ForeignKey, UUID as SQLAlchemyUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class ReviewTask(Base):
    __tablename__ = "review_tasks"

    task_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, primary_key=True, default=uuid4)
    company_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, ForeignKey("companies.company_id", ondelete="RESTRICT"), nullable=False)
    engineer_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, ForeignKey("engineers.engineer_id", ondelete="RESTRICT"), nullable=False)
    
    # Task Classification
    task_type: Mapped[str] = mapped_column(String(50), nullable=False)  # 'TIER_PROGRESSION', 'ONBOARDING_CLEARANCE', etc.
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Tier Progression Specific Details
    current_tier: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    proposed_tier: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    eligibility_details: Mapped[Optional[str]] = mapped_column(Text, nullable=True)  # JSON or formatted string
    
    # Lifecycle
    status: Mapped[str] = mapped_column(String(30), default="PENDING", nullable=False)  # 'PENDING', 'APPROVED', 'REJECTED', 'DEFERRED'
    reviewed_by: Mapped[Optional[UUID]] = mapped_column(SQLAlchemyUUID, ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True)
    review_notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    reviewed_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    
    created_at: Mapped[Optional[datetime]] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[Optional[datetime]] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    company = relationship("Company", foreign_keys=[company_id], lazy="joined")
    engineer = relationship("Engineer", foreign_keys=[engineer_id], lazy="joined")
    reviewer = relationship("User", foreign_keys=[reviewed_by], lazy="selectin")
