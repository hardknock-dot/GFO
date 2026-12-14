import logging
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from uuid import UUID
from datetime import date

from app.database import get_db
from app.models.user import User
from app.schemas.weekly_review import WeeklyReviewResponse
from app.services import weekly_review_service
from app.services.auth_service import get_current_user, enforce_company_isolation, get_authorized_vishay_site_ids, get_vishay_company_ids

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/weekly-review", tags=["weekly-review"], dependencies=[Depends(get_current_user)])

@router.get("", response_model=WeeklyReviewResponse)
def get_weekly_review(
    company_id: Optional[UUID] = Query(None, description="Optional Company UUID for tenant filtering"),
    review_date: Optional[date] = Query(None, description="Optional target date to select review week (defaults to today)"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve weekly review cadence data:
      - Missing feedback on completed schedules
      - Overdue operational actions (remarks > 3d, unbooked travel, expiring permits)
      - Pending tier progression review tasks
      - Weekly operational health score
    """
    company_id = enforce_company_isolation(db, current_user, company_id)
    scope_cids = company_id if isinstance(company_id, list) else ([company_id] if company_id else None)
    return weekly_review_service.get_weekly_review_summary(
        db,
        company_id=company_id,
        review_date=review_date,
        site_ids=get_authorized_vishay_site_ids(db, current_user, scope_cids),
        vishay_company_ids=get_vishay_company_ids(db, scope_cids)
    )
