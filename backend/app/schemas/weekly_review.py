from datetime import date
from typing import Optional, List, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, model_validator
from app.schemas.review_task import ReviewTaskResponse

class MissingFeedbackItem(BaseModel):
    schedule_id: UUID
    engineer_id: UUID
    engineer_name: str
    orbit_id: Optional[str] = None
    customer: Optional[str] = None
    customer_fab: Optional[str] = None
    fab_site: Optional[str] = None
    support_type: str
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    days_overdue: int

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="after")
    def populate_customer_alias(self) -> "MissingFeedbackItem":
        if self.customer_fab is None:
            self.customer_fab = self.customer or self.fab_site
        if self.customer is None:
            self.customer = self.customer_fab or self.fab_site
        return self

class OverdueActionItem(BaseModel):
    id: str
    action_type: str  # 'unaddressed_remark', 'unbooked_travel', 'expiring_permit', 'pending_request'
    priority: Literal["P1", "P2", "P3", "P4"]
    title: str
    description: str
    due_date: Optional[date] = None
    days_overdue: int
    engineer_id: Optional[UUID] = None
    engineer_name: Optional[str] = None
    schedule_id: Optional[UUID] = None
    target_route: str

    model_config = ConfigDict(from_attributes=True)

class WeeklyReviewKPIs(BaseModel):
    total_review_items: int
    missing_feedback_count: int
    overdue_actions_count: int
    pending_tier_reviews_count: int
    compliance_health_score: float  # Percentage (e.g. 92.5%)

class WeeklyReviewResponse(BaseModel):
    week_start: date
    week_end: date
    company_id: Optional[UUID] = None
    company_name: Optional[str] = None
    kpis: WeeklyReviewKPIs
    missing_feedback: List[MissingFeedbackItem]
    overdue_actions: List[OverdueActionItem]
    tier_progression_tasks: List[ReviewTaskResponse]

    model_config = ConfigDict(from_attributes=True)
