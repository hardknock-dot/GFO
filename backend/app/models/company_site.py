from datetime import datetime
from typing import Optional
from uuid import UUID

from sqlalchemy import Boolean, DateTime, ForeignKey, String, UniqueConstraint, text
from sqlalchemy import UUID as SQLAlchemyUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class CompanySite(Base):
    __tablename__ = "company_sites"

    site_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, primary_key=True)
    company_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("companies.company_id"),
        nullable=False,
        index=True,
    )
    site_code: Mapped[str] = mapped_column(String(30), nullable=False)
    site_name: Mapped[str] = mapped_column(String(150), nullable=False)
    country: Mapped[str] = mapped_column(String(100), nullable=False)
    city: Mapped[Optional[str]] = mapped_column(String(150), nullable=True)
    is_active: Mapped[bool] = mapped_column(
        Boolean, nullable=False, server_default=text("TRUE")
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False), nullable=False, server_default=text("CURRENT_TIMESTAMP")
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False), nullable=False, server_default=text("CURRENT_TIMESTAMP")
    )

    company = relationship("Company", back_populates="sites")
    wafer_capabilities = relationship(
        "FabWaferCapability", back_populates="site", cascade="all, delete-orphan"
    )
    primary_engineers = relationship("Engineer", back_populates="primary_site")
    schedules = relationship("Schedule", back_populates="site")
    user_access = relationship(
        "UserSiteAccess", back_populates="site", cascade="all, delete-orphan"
    )

    __table_args__ = (
        UniqueConstraint("company_id", "site_code", name="uq_company_sites_company_code"),
        UniqueConstraint("company_id", "site_id", name="uq_company_sites_company_site"),
    )
