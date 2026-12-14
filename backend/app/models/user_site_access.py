from datetime import datetime
from typing import Optional
from uuid import UUID

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, String, UniqueConstraint, text
from sqlalchemy import UUID as SQLAlchemyUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class UserSiteAccess(Base):
    __tablename__ = "user_site_access"

    user_site_access_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, primary_key=True)
    user_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID, ForeignKey("users.user_id", ondelete="RESTRICT"), nullable=False, index=True
    )
    site_id: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID,
        ForeignKey("company_sites.site_id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    access_level: Mapped[str] = mapped_column(String(10), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("TRUE"))
    granted_by: Mapped[UUID] = mapped_column(
        SQLAlchemyUUID, ForeignKey("users.user_id", ondelete="RESTRICT"), nullable=False
    )
    updated_by: Mapped[Optional[UUID]] = mapped_column(
        SQLAlchemyUUID, ForeignKey("users.user_id", ondelete="RESTRICT"), nullable=True
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=False), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=False), nullable=False)

    user = relationship("User", foreign_keys=[user_id], back_populates="site_access")
    site = relationship("CompanySite", back_populates="user_access")
    grantor = relationship("User", foreign_keys=[granted_by])
    updater = relationship("User", foreign_keys=[updated_by])

    __table_args__ = (
        UniqueConstraint("user_id", "site_id", name="uq_user_site_access"),
        CheckConstraint("access_level IN ('READ', 'WRITE')", name="ck_user_site_access_level"),
    )
