import logging
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import Optional, List
from uuid import UUID

from app.database import get_db
from app.schemas.dashboard import (
    DashboardMetricsResponse,
    ActiveFabsSummaryResponse,
    UpcomingTravelResponse,
    SendUpcomingTravelEmailRequest,
    SendUpcomingTravelEmailResponse,
)
from app.services import dashboard_service, travel_alert_service
from app.services.auth_service import (
    get_current_user,
    enforce_company_isolation,
    get_authorized_vishay_site_ids,
    is_main_admin,
    is_manager,
    is_client,
    is_viewer,
)
from app.models.user import User

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/dashboard", tags=["dashboard"], dependencies=[Depends(get_current_user)])

@router.get("", response_model=DashboardMetricsResponse)
def get_dashboard(
    company_id: Optional[UUID] = Query(None, description="Single Company UUID for tenant filtering"),
    company_ids: Optional[List[UUID]] = Query(None, description="List of Company UUIDs for multi-tenant aggregation"),
    site_id: Optional[UUID] = Query(None, description="Optional authorized Vishay site filter"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve operational dashboard metrics backed by real PostgreSQL data.
    Supports single company_id or multiple company_ids[]=... parameters.
    Enforces strict backend authorization: returns 403 Forbidden if any requested company is unauthorized.
    """
    target_cids = company_ids
    if target_cids is None and company_id is not None:
        target_cids = [company_id]

    validated_cids = enforce_company_isolation(db, current_user, target_cids)
    site_ids = get_authorized_vishay_site_ids(db, current_user, validated_cids)
    if site_id is not None:
        if site_id not in set(site_ids):
            raise HTTPException(status_code=403, detail="You do not have access to this site")
        site_ids = [site_id]
    return dashboard_service.get_dashboard_metrics(
        db,
        company_ids=validated_cids,
        site_ids=site_ids,
        include_unassigned_vishay=(
            is_main_admin(current_user)
            or is_manager(current_user)
            or is_client(current_user)
            or is_viewer(current_user)
        ),
    )


@router.get("/fabs", response_model=ActiveFabsSummaryResponse)
def get_active_fabs(
    company_id: Optional[UUID] = Query(None, description="Single Company UUID for tenant filtering"),
    company_ids: Optional[List[UUID]] = Query(None, description="List of Company UUIDs for multi-tenant aggregation"),
    site_id: Optional[UUID] = Query(None, description="Optional authorized Vishay site filter"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Retrieve all distinct fabs derived from schedules with deployment and distinct engineer counts.
    """
    target_cids = company_ids
    if target_cids is None and company_id is not None:
        target_cids = [company_id]

    validated_cids = enforce_company_isolation(db, current_user, target_cids)
    site_ids = get_authorized_vishay_site_ids(db, current_user, validated_cids)
    if site_id is not None:
        if site_id not in set(site_ids):
            raise HTTPException(status_code=403, detail="You do not have access to this site")
        site_ids = [site_id]
    return dashboard_service.get_active_fabs_summary(
        db,
        company_ids=validated_cids,
        site_ids=site_ids,
        include_unassigned_vishay=(
            is_main_admin(current_user)
            or is_manager(current_user)
            or is_client(current_user)
            or is_viewer(current_user)
        ),
    )


@router.get("/upcoming-travel", response_model=UpcomingTravelResponse)
def get_upcoming_travel(
    company_id: Optional[UUID] = Query(None, description="Single Company UUID for tenant filtering"),
    company_ids: Optional[List[UUID]] = Query(None, description="List of Company UUIDs"),
    site_id: Optional[UUID] = Query(None, description="Optional authorized Vishay site filter"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Fetch non-PTO deployments starting in the next 2 months (60 days) and email alert template preview.
    """
    target_cids = company_ids
    if target_cids is None and company_id is not None:
        target_cids = [company_id]

    validated_cids = enforce_company_isolation(db, current_user, target_cids)
    site_ids = get_authorized_vishay_site_ids(db, current_user, validated_cids)
    if site_id is not None:
        if site_id not in set(site_ids):
            raise HTTPException(status_code=403, detail="You do not have access to this site")
        site_ids = [site_id]

    return travel_alert_service.get_upcoming_travel_overview(
        db=db,
        company_ids=validated_cids,
        site_ids=site_ids,
        include_unassigned_vishay=(
            is_main_admin(current_user)
            or is_manager(current_user)
            or is_client(current_user)
            or is_viewer(current_user)
        ),
    )


@router.post("/upcoming-travel/send-email", response_model=SendUpcomingTravelEmailResponse)
def send_upcoming_travel_email(
    payload: SendUpcomingTravelEmailRequest,
    company_id: Optional[UUID] = Query(None),
    site_id: Optional[UUID] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Send the auto-generated 2-month upcoming deployment travel alert email to assigned recipients.
    """
    effective_cid = company_id
    if effective_cid is None and payload.company_id:
        try:
            effective_cid = UUID(payload.company_id)
        except ValueError:
            raise HTTPException(status_code=400, detail="Invalid company_id format.")

    target_cids = [effective_cid] if effective_cid is not None else None
    validated_cids = enforce_company_isolation(db, current_user, target_cids)
    site_ids = get_authorized_vishay_site_ids(db, current_user, validated_cids)
    if site_id is not None:
        if site_id not in set(site_ids):
            raise HTTPException(status_code=403, detail="You do not have access to this site")
        site_ids = [site_id]

    return travel_alert_service.send_upcoming_travel_alert_email(
        db=db,
        recipients=payload.recipients,
        company_ids=validated_cids,
        site_ids=site_ids,
        include_unassigned_vishay=(
            is_main_admin(current_user)
            or is_manager(current_user)
            or is_client(current_user)
            or is_viewer(current_user)
        ),
        custom_note=payload.custom_note,
    )
