import logging
from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.orm import Session
from typing import Optional
from uuid import UUID
from datetime import date

from app.database import get_db
from app.schemas.reports import ReportsSummaryResponse, CategoryReportResponse
from app.services import report_service
from app.services.auth_service import get_current_user, enforce_company_isolation, is_engineer_user, get_authorized_vishay_site_ids
from app.models.user import User
from fastapi import HTTPException, status

logger = logging.getLogger(__name__)

router = APIRouter(tags=["reports"], dependencies=[Depends(get_current_user)])

def check_not_engineer(user: User):
    if is_engineer_user(user):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden: Engineers cannot access global company reports."
        )

def resolve_report_site_scope(db: Session, current_user: User, company_id: Optional[UUID], site_id: Optional[UUID]):
    site_ids = get_authorized_vishay_site_ids(db, current_user, company_id)
    if site_id is not None:
        if site_id not in set(site_ids):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You do not have access to this site")
        return [site_id]
    return site_ids

@router.get("/reports/summary", response_model=ReportsSummaryResponse)
def read_reports_summary(
    company_id: Optional[UUID] = Query(None, description="Optional Company UUID for tenant scoping"),
    start_date: Optional[date] = Query(None, description="Optional start date filter"),
    end_date: Optional[date] = Query(None, description="Optional end date filter"),
    site_id: Optional[UUID] = Query(None, description="Optional authorized Vishay site filter"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve executive management reporting summary metrics across all 9 operational modules.
    """
    check_not_engineer(current_user)
    company_id = enforce_company_isolation(current_user, company_id)
    site_ids = resolve_report_site_scope(db, current_user, company_id, site_id)
    return report_service.get_reports_summary(db, company_id=company_id, start_date=start_date, end_date=end_date, site_ids=site_ids)

@router.get("/reports/category/{category_name}", response_model=CategoryReportResponse)
def read_category_report(
    category_name: str,
    company_id: Optional[UUID] = Query(None, description="Optional Company UUID for tenant scoping"),
    start_date: Optional[date] = Query(None, description="Optional start date filter"),
    end_date: Optional[date] = Query(None, description="Optional end date filter"),
    site_id: Optional[UUID] = Query(None, description="Optional authorized Vishay site filter"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve detailed category breakdown report with chart distributions and data tables.
    """
    check_not_engineer(current_user)
    company_id = enforce_company_isolation(current_user, company_id)
    site_ids = resolve_report_site_scope(db, current_user, company_id, site_id)
    return report_service.get_category_report(db, category=category_name, company_id=company_id, start_date=start_date, end_date=end_date, site_ids=site_ids)

@router.get("/reports/export/csv")
def export_report_csv(
    category: str = Query("workforce", description="Category to export"),
    company_id: Optional[UUID] = Query(None, description="Optional Company UUID for tenant scoping"),
    start_date: Optional[date] = Query(None, description="Optional start date filter"),
    end_date: Optional[date] = Query(None, description="Optional end date filter"),
    site_id: Optional[UUID] = Query(None, description="Optional authorized Vishay site filter"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Export tenant-isolated operational report as downloadable CSV.
    """
    check_not_engineer(current_user)
    company_id = enforce_company_isolation(current_user, company_id)
    site_ids = resolve_report_site_scope(db, current_user, company_id, site_id)
    csv_content = report_service.export_report_csv(db, category, company_id, start_date, end_date, site_ids=site_ids)
    return Response(content=csv_content, media_type="text/csv", headers={"Content-Disposition": f"attachment; filename={category}-report.csv"})

@router.get("/reports/feedback")
def read_feedback_report(
    company_id: Optional[UUID] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    site_id: Optional[UUID] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    check_not_engineer(current_user)
    company_id = enforce_company_isolation(current_user, company_id)
    site_ids = resolve_report_site_scope(db, current_user, company_id, site_id)
    return report_service.get_feedback_report(db, company_id=company_id, start_date=start_date, end_date=end_date, site_ids=site_ids)

@router.get("/reports/escalations")
def read_escalations_report(
    company_id: Optional[UUID] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    site_id: Optional[UUID] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    check_not_engineer(current_user)
    company_id = enforce_company_isolation(current_user, company_id)
    site_ids = resolve_report_site_scope(db, current_user, company_id, site_id)
    return report_service.get_escalations_report(db, company_id=company_id, start_date=start_date, end_date=end_date, site_ids=site_ids)

@router.get("/reports/deployments-by-country")
def read_deployments_by_country_report(
    company_id: Optional[UUID] = Query(None),
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    site_id: Optional[UUID] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    check_not_engineer(current_user)
    company_id = enforce_company_isolation(current_user, company_id)
    site_ids = resolve_report_site_scope(db, current_user, company_id, site_id)
    return report_service.get_deployments_by_country_report(db, company_id=company_id, start_date=start_date, end_date=end_date, site_ids=site_ids)


