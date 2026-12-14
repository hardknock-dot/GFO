from datetime import datetime
from uuid import UUID

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Integer, UniqueConstraint
from sqlalchemy import text
from sqlalchemy import UUID as SQLAlchemyUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class FabWaferCapability(Base):
    __tablename__ = "fab_wafer_capabilities"

    capability_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, primary_key=True)
    site_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("company_sites.site_id"),
        nullable=False,
        index=True,
    )
    wafer_size_mm: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False), nullable=False, server_default=text("CURRENT_TIMESTAMP")
    )

    site = relationship("CompanySite", back_populates="wafer_capabilities")

    __table_args__ = (
        UniqueConstraint("site_id", "wafer_size_mm", name="uq_fab_wafer_capabilities_site_size"),
        CheckConstraint("wafer_size_mm IN (200, 300)", name="ck_fab_wafer_capabilities_wafer_size"),
    )
