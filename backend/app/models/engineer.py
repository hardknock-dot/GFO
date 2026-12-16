from datetime import date, datetime
from typing import Optional
from uuid import UUID
from sqlalchemy import String, Text, DateTime, Date, ForeignKey, ForeignKeyConstraint, Numeric, UniqueConstraint, UUID as SQLAlchemyUUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Engineer(Base):
    __tablename__ = "engineers"

    engineer_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, primary_key=True)
    company_id: Mapped[UUID] = mapped_column(SQLAlchemyUUID, nullable=False)
    primary_site_id: Mapped[Optional[UUID]] = mapped_column(
        SQLAlchemyUUID,
        nullable=True,
        index=True,
    )
    engineer_name: Mapped[str] = mapped_column(String(150), nullable=False)
    goes_by: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    lam_id: Mapped[Optional[str]] = mapped_column("employee_id", String(50), nullable=True)
    orbit_id: Mapped[str] = mapped_column(String(50), nullable=False)
    level: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    date_of_joining: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    primary_tool_type: Mapped[Optional[str]] = mapped_column("primary_tool", String(100), nullable=True)
    module_type: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    lam_experience: Mapped[Optional[str]] = mapped_column("customer_experience", String(100), nullable=True)
    industry_experience: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    status: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    email: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String(30), nullable=True)
    avatar_url: Mapped[Optional[str]] = mapped_column(String(1000), nullable=True)
    created_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)
    updated_at: Mapped[Optional[datetime]] = mapped_column(DateTime, nullable=True)

    primary_site = relationship("CompanySite", back_populates="primary_engineers")
    __table_args__ = (
        ForeignKeyConstraint(
            ["company_id", "primary_site_id"],
            ["company_sites.company_id", "company_sites.site_id"],
        ),
        UniqueConstraint("company_id", "engineer_id", name="uq_engineers_company_engineer"),
    )

    @property
    def employee_id(self) -> Optional[str]:
        return self.lam_id

    @property
    def primary_tool(self) -> Optional[str]:
        return self.primary_tool_type

    @property
    def customer_experience(self) -> Optional[str]:
        return self.lam_experience

    @property
    def current_schedule(self):
        if hasattr(self, "_cached_current_schedule"):
            return self._cached_current_schedule
        from sqlalchemy.orm import object_session
        from app.models.schedule import Schedule
        from sqlalchemy import select, and_, or_
        from datetime import date
        
        session = object_session(self)
        if session is None:
            return None
            
        today = date.today()
        stmt = (
            select(Schedule)
            .where(
                and_(
                    Schedule.engineer_id == self.engineer_id,
                    Schedule.start_date <= today,
                    or_(
                        Schedule.end_date >= today,
                        Schedule.end_date.is_(None)
                    )
                )
            )
            .order_by(
                Schedule.start_date.desc(),
                Schedule.created_at.desc().nullslast(),
                Schedule.schedule_id.desc(),
            )
            .limit(1)
        )
        return session.scalars(stmt).first()

    @property
    def country(self) -> str:
        current = self.current_schedule
        if current and current.country and current.country.strip():
            return current.country.strip()
        return "No Schedule"

    @property
    def city(self) -> str:
        current = self.current_schedule
        if current and current.fab_city and current.fab_city.strip():
            return current.fab_city.strip()
        return "No Schedule"

    @property
    def assigned_site(self) -> str:
        current = self.current_schedule
        if current and current.fab_site and current.fab_site.strip():
            return current.fab_site.strip()
        return "No Schedule"

    @property
    def assigned_site_code(self) -> Optional[str]:
        return self.primary_site.site_code if self.primary_site else None

    @property
    def assigned_site_name(self) -> Optional[str]:
        return self.primary_site.site_name if self.primary_site else None

    @property
    def assigned_site_country(self) -> Optional[str]:
        return self.primary_site.country if self.primary_site else None

    @property
    def operational_site_id(self) -> Optional[UUID]:
        schedule = self.current_schedule
        return schedule.site_id if schedule else None

    @property
    def operational_site_code(self) -> Optional[str]:
        site = getattr(self.current_schedule, "site", None)
        return site.site_code if site else None

    @property
    def operational_site_name(self) -> Optional[str]:
        site = getattr(self.current_schedule, "site", None)
        return site.site_name if site else None

    @property
    def operational_site_country(self) -> Optional[str]:
        site = getattr(self.current_schedule, "site", None)
        return site.country if site else None
