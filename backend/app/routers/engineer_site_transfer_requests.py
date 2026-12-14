from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.engineer_site_transfer_request import (
    EngineerSiteTransferRequestCreate,
    EngineerSiteTransferRequestResponse,
    EngineerSiteTransferRequestReview,
)
from app.schemas.pagination import PaginatedResponse
from app.services import engineer_site_transfer_service
from app.services.auth_service import get_current_user

router = APIRouter(
    prefix="/engineer-site-transfer-requests",
    tags=["engineer-site-transfer-requests"],
    dependencies=[Depends(get_current_user)],
)


@router.post("", response_model=EngineerSiteTransferRequestResponse, status_code=status.HTTP_201_CREATED)
def create_transfer_request(data: EngineerSiteTransferRequestCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return engineer_site_transfer_service.create_transfer_request(db, current_user, data)


@router.get("", response_model=PaginatedResponse[EngineerSiteTransferRequestResponse])
def list_transfer_requests(status_filter: Optional[str] = Query(None, alias="status"), page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    result = engineer_site_transfer_service.list_transfer_requests(db, current_user, status_filter, page, page_size)
    return PaginatedResponse[EngineerSiteTransferRequestResponse](**result)


@router.get("/{request_id}", response_model=EngineerSiteTransferRequestResponse)
def get_transfer_request(request_id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return engineer_site_transfer_service.get_transfer_request(db, current_user, request_id)


@router.post("/{request_id}/approve", response_model=EngineerSiteTransferRequestResponse)
def approve_transfer_request(request_id: UUID, review: Optional[EngineerSiteTransferRequestReview] = None, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return engineer_site_transfer_service.approve_transfer_request(db, current_user, request_id, review.decision_remarks if review else None)


@router.post("/{request_id}/reject", response_model=EngineerSiteTransferRequestResponse)
def reject_transfer_request(request_id: UUID, review: Optional[EngineerSiteTransferRequestReview] = None, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return engineer_site_transfer_service.reject_transfer_request(db, current_user, request_id, review.decision_remarks if review else None)


@router.post("/{request_id}/cancel", response_model=EngineerSiteTransferRequestResponse)
def cancel_transfer_request(request_id: UUID, review: Optional[EngineerSiteTransferRequestReview] = None, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return engineer_site_transfer_service.cancel_transfer_request(db, current_user, request_id, review.decision_remarks if review else None)
