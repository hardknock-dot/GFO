from datetime import date, datetime
from typing import Optional
from uuid import UUID

from sqlalchemy import Boolean, Date, DateTime, Numeric, String, UUID as SQLAlchemyUUID
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class VishaySkillMatrix(Base):
    __tablename__ = "vishay_skill_matrix"

    skill_matrix_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, primary_key=True)
    engineer_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, nullable=False)
    company_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, nullable=False)
    equipment_manufacturer: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    wafer_size: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    model: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    process: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    chamber: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    years_experience: Mapped[Optional[float]] = mapped_column(Numeric, nullable=True)
    last_time_on_tool: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    skill_level: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    preventive_maintenance: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    corrective_maintenance: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    process_startup: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    installation_experience: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    decommission_experience: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    vendor_trained: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    most_relevant_position: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    certification_level: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    created_by: Mapped[Optional[UUID]] = mapped_column(SQLAlchemyUUID, nullable=True)
    updated_by: Mapped[Optional[UUID]] = mapped_column(SQLAlchemyUUID, nullable=True)
    created_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    updated_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    @property
    def skill_id(self) -> UUID:
        """Expose the shared API identifier name without adding a DB column."""
        return self.skill_matrix_id
