import logging
from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import Optional, List
from uuid import UUID

from app.database import get_db
from app.schemas.dashboard import DashboardMetricsResponse, ActiveFabsSummaryResponse
from app.services import dashboard_service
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
