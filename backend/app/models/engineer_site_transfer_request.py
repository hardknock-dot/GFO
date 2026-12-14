from datetime import date, datetime
from typing import Optional
from uuid import UUID
import uuid

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    String,
    Text,
    UniqueConstraint,
    UUID as SQLAlchemyUUID,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class EngineerSiteTransferRequest(Base):
    __tablename__ = "engineer_site_transfer_requests"

    transfer_request_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID, primary_key=True, default=uuid.uuid4
    )
    engineer_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, nullable=False)
    company_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("companies.company_id", ondelete="RESTRICT"),
        nullable=False,
    )
    source_site_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, nullable=False)
    destination_site_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, nullable=False)
    requested_effective_date: Mapped[date] = mapped_column(Date, nullable=False)
    requested_by: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("users.user_id", ondelete="RESTRICT"),
        nullable=False,
    )
    requested_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="PENDING")
    decided_by: Mapped[Optional[UUID]] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("users.user_id", ondelete="RESTRICT"),
        nullable=True,
    )
    decision_timestamp: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    decision_remarks: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime, default=datetime.utcnow, nullable=True
    )
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=True
    )

    engineer = relationship("Engineer", viewonly=True)
    company = relationship("Company", viewonly=True)
    source_site = relationship(
        "CompanySite",
        foreign_keys=[company_id, source_site_id],
        primaryjoin="and_(EngineerSiteTransferRequest.company_id == CompanySite.company_id, "
        "EngineerSiteTransferRequest.source_site_id == CompanySite.site_id)",
        viewonly=True,
    )
    destination_site = relationship(
        "CompanySite",
        foreign_keys=[company_id, destination_site_id],
        primaryjoin="and_(EngineerSiteTransferRequest.company_id == CompanySite.company_id, "
        "EngineerSiteTransferRequest.destination_site_id == CompanySite.site_id)",
        viewonly=True,
    )
    requester = relationship("User", foreign_keys=[requested_by])
    decider = relationship("User", foreign_keys=[decided_by])

    __table_args__ = (
        ForeignKeyConstraint(
            ["company_id", "engineer_id"],
            ["engineers.company_id", "engineers.engineer_id"],
            name="fk_transfer_requests_company_engineer",
            ondelete="RESTRICT",
        ),
        ForeignKeyConstraint(
            ["company_id", "source_site_id"],
            ["company_sites.company_id", "company_sites.site_id"],
            name="fk_transfer_requests_company_source_site",
            ondelete="RESTRICT",
        ),
        ForeignKeyConstraint(
            ["company_id", "destination_site_id"],
            ["company_sites.company_id", "company_sites.site_id"],
            name="fk_transfer_requests_company_destination_site",
            ondelete="RESTRICT",
        ),
        CheckConstraint(
            "source_site_id <> destination_site_id",
            name="ck_transfer_requests_distinct_sites",
        ),
        CheckConstraint(
            "status IN ('PENDING', 'APPROVED', 'REJECTED', 'CANCELLED')",
            name="ck_transfer_requests_status",
        ),
        Index("ix_transfer_requests_engineer_id", "engineer_id"),
        Index("ix_transfer_requests_company_id", "company_id"),
        Index("ix_transfer_requests_status", "status"),
        Index("ix_transfer_requests_requested_at", "requested_at"),
        Index(
            "uq_transfer_requests_pending_engineer",
            "engineer_id",
            unique=True,
            postgresql_where="status = 'PENDING'",
        ),
    )
