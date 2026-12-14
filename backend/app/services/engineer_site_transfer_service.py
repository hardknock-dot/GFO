from datetime import datetime
from typing import Any
from uuid import UUID, uuid4

from fastapi import HTTPException, status
from sqlalchemy import and_, func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.company import Company
from app.models.company_site import CompanySite
from app.models.engineer import Engineer
from app.models.engineer_site_transfer_request import EngineerSiteTransferRequest
from app.models.user import User
from app.schemas.engineer_site_transfer_request import (
    EngineerSiteTransferRequestCreate,
    EngineerSiteTransferRequestResponse,
)
from app.services.audit_service import log_audit
from app.services.auth_service import (
    enforce_company_isolation,
    get_accessible_site_ids,
    get_user_authorized_company_ids,
    is_client,
    is_engineer_user,
    is_fab_manager,
    is_main_admin,
    is_manager,
    is_ops_executive,
    is_viewer,
    require_site_access,
)


def _not_found() -> HTTPException:
    return HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transfer request not found")


def _is_vishay(db: Session, company_id: UUID) -> bool:
    company = db.get(Company, company_id)
    value = f"{getattr(company, 'short_name', '')} {getattr(company, 'company_name', '')}".lower()
    return "vishay" in value


def _require_transfer_writer(current_user: User) -> None:
    if is_client(current_user) or is_viewer(current_user) or is_engineer_user(current_user):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only users with site WRITE permission may manage permanent transfers.",
        )
    if not (is_main_admin(current_user) or is_manager(current_user) or is_fab_manager(current_user) or is_ops_executive(current_user)):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Permanent transfer access denied")


def _load_vishay_engineer(db: Session, engineer_id: UUID, current_user: User) -> Engineer:
    engineer = db.get(Engineer, engineer_id)
    if engineer is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Engineer not found")
    enforce_company_isolation(db, current_user, engineer.company_id)
    if not _is_vishay(db, engineer.company_id):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Permanent site transfers are only supported for Vishay engineers")
    if engineer.primary_site_id is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Engineer has no current primary site")
    return engineer


def _validate_sites(db: Session, current_user: User, engineer: Engineer, destination_site_id: UUID) -> tuple[CompanySite, CompanySite]:
    source = db.get(CompanySite, engineer.primary_site_id)
    if source is None or not source.is_active or source.company_id != engineer.company_id:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Engineer primary site is no longer valid")
    destination = db.get(CompanySite, destination_site_id)
    if destination is None or not destination.is_active:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Destination site is not active")
    if destination.company_id != engineer.company_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Destination site must belong to the engineer's company")
    if source.site_id == destination.site_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Source and destination sites must differ")
    require_site_access(db, current_user, source.site_id, "WRITE")
    require_site_access(db, current_user, destination.site_id, "WRITE")
    return source, destination


def _response(db: Session, request: EngineerSiteTransferRequest) -> EngineerSiteTransferRequestResponse:
    engineer = db.get(Engineer, request.engineer_id)
    source = db.get(CompanySite, request.source_site_id)
    destination = db.get(CompanySite, request.destination_site_id)
    requester = db.get(User, request.requested_by)
    decider = db.get(User, request.decided_by) if request.decided_by else None
    return EngineerSiteTransferRequestResponse(
        transfer_request_id=request.transfer_request_id,
        engineer_id=request.engineer_id,
        engineer_name=engineer.engineer_name if engineer else None,
        company_id=request.company_id,
        source_site_id=request.source_site_id,
        destination_site_id=request.destination_site_id,
        source_site_code=source.site_code if source else None,
        destination_site_code=destination.site_code if destination else None,
        requested_effective_date=request.requested_effective_date,
        requested_by=request.requested_by,
        requested_by_name=requester.full_name if requester else None,
        requested_at=request.requested_at,
        status=request.status,
        decided_by=request.decided_by,
        decided_by_name=decider.full_name if decider else None,
        decision_timestamp=request.decision_timestamp,
        decision_remarks=request.decision_remarks,
        created_at=request.created_at,
        updated_at=request.updated_at,
    )


def create_transfer_request(db: Session, current_user: User, data: EngineerSiteTransferRequestCreate) -> EngineerSiteTransferRequestResponse:
    _require_transfer_writer(current_user)
    engineer = _load_vishay_engineer(db, data.engineer_id, current_user)
    source, destination = _validate_sites(db, current_user, engineer, data.destination_site_id)
    existing = db.scalar(select(EngineerSiteTransferRequest).where(
        EngineerSiteTransferRequest.engineer_id == engineer.engineer_id,
        EngineerSiteTransferRequest.status == "PENDING",
    ))
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="A transfer request is already pending for this engineer")
    now = datetime.utcnow()
    request = EngineerSiteTransferRequest(
        transfer_request_id=uuid4(), engineer_id=engineer.engineer_id, company_id=engineer.company_id,
        source_site_id=source.site_id, destination_site_id=destination.site_id,
        requested_effective_date=data.requested_effective_date, requested_by=current_user.user_id,
        requested_at=now, status="PENDING", created_at=now, updated_at=now,
    )
    db.add(request)
    log_audit(db, current_user.user_id, engineer.company_id, "ENGINEER_SITE_TRANSFER_REQUEST_CREATED", "EngineerSiteTransferRequest", request.transfer_request_id, f"Permanent site transfer requested for {engineer.engineer_name}", commit=False)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="A transfer request is already pending for this engineer")
    db.refresh(request)
    return _response(db, request)


def _site_scope_filter(db: Session, current_user: User):
    company_ids = get_user_authorized_company_ids(db, current_user)
    site_ids = get_accessible_site_ids(db, current_user, required_level="READ")
    return company_ids, site_ids


def _in_scope(db: Session, current_user: User, request: EngineerSiteTransferRequest) -> bool:
    company_ids, site_ids = _site_scope_filter(db, current_user)
    return request.company_id in set(company_ids) and request.source_site_id in set(site_ids) and request.destination_site_id in set(site_ids)


def list_transfer_requests(db: Session, current_user: User, status_filter: str | None = None, page: int = 1, page_size: int = 20) -> dict[str, Any]:
    company_ids, site_ids = _site_scope_filter(db, current_user)
    if not company_ids or not site_ids:
        return {"items": [], "page": page, "page_size": page_size, "total": 0, "total_pages": 0}
    conditions = [
        EngineerSiteTransferRequest.company_id.in_(company_ids),
        EngineerSiteTransferRequest.source_site_id.in_(site_ids),
        EngineerSiteTransferRequest.destination_site_id.in_(site_ids),
    ]
    if status_filter:
        conditions.append(EngineerSiteTransferRequest.status == status_filter)
    total = db.scalar(select(func.count()).select_from(EngineerSiteTransferRequest).where(*conditions)) or 0
    requests = db.scalars(select(EngineerSiteTransferRequest).where(*conditions).order_by(EngineerSiteTransferRequest.requested_at.desc()).offset((page - 1) * page_size).limit(page_size)).all()
    return {"items": [_response(db, item) for item in requests], "page": page, "page_size": page_size, "total": total, "total_pages": (total + page_size - 1) // page_size}


def get_transfer_request(db: Session, current_user: User, request_id: UUID) -> EngineerSiteTransferRequestResponse:
    request = db.get(EngineerSiteTransferRequest, request_id)
    if request is None or not _in_scope(db, current_user, request):
        raise _not_found()
    return _response(db, request)


def _locked_request(db: Session, current_user: User, request_id: UUID) -> EngineerSiteTransferRequest:
    request = db.execute(select(EngineerSiteTransferRequest).where(EngineerSiteTransferRequest.transfer_request_id == request_id).with_for_update()).scalar_one_or_none()
    if request is None or not _in_scope(db, current_user, request):
        raise _not_found()
    if request.status != "PENDING":
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"Transfer request is already {request.status}")
    return request


def approve_transfer_request(db: Session, current_user: User, request_id: UUID, remarks: str | None = None) -> EngineerSiteTransferRequestResponse:
    _require_transfer_writer(current_user)
    request = _locked_request(db, current_user, request_id)
    if request.requested_by == current_user.user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="The requester cannot approve their own transfer")
    engineer = db.execute(select(Engineer).where(Engineer.engineer_id == request.engineer_id).with_for_update()).scalar_one_or_none()
    if engineer is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Engineer not found")
    if engineer.company_id != request.company_id or not _is_vishay(db, engineer.company_id):
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Transfer request company is no longer valid")
    if engineer.primary_site_id != request.source_site_id:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Engineer primary site changed since the request was created")
    source, destination = _validate_sites(db, current_user, engineer, request.destination_site_id)
    old_site = engineer.primary_site_id
    engineer.primary_site_id = destination.site_id
    engineer.updated_at = datetime.utcnow()
    request.status = "APPROVED"
    request.decided_by = current_user.user_id
    request.decision_timestamp = datetime.utcnow()
    request.decision_remarks = remarks
    request.updated_at = datetime.utcnow()
    log_audit(db, current_user.user_id, request.company_id, "ENGINEER_SITE_TRANSFER_REQUEST_APPROVED", "EngineerSiteTransferRequest", request.transfer_request_id, f"Permanent site transfer approved for {engineer.engineer_name}", old_values={"primary_site_id": old_site}, new_values={"primary_site_id": destination.site_id}, commit=False)
    db.commit()
    db.refresh(request)
    return _response(db, request)


def reject_transfer_request(db: Session, current_user: User, request_id: UUID, remarks: str | None = None) -> EngineerSiteTransferRequestResponse:
    _require_transfer_writer(current_user)
    request = _locked_request(db, current_user, request_id)
    if request.requested_by == current_user.user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="The requester cannot reject their own transfer")
    engineer = db.get(Engineer, request.engineer_id)
    if engineer is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Engineer not found")
    _validate_sites(db, current_user, engineer, request.destination_site_id)
    request.status = "REJECTED"
    request.decided_by = current_user.user_id
    request.decision_timestamp = datetime.utcnow()
    request.decision_remarks = remarks
    request.updated_at = datetime.utcnow()
    log_audit(db, current_user.user_id, request.company_id, "ENGINEER_SITE_TRANSFER_REQUEST_REJECTED", "EngineerSiteTransferRequest", request.transfer_request_id, "Permanent site transfer rejected", commit=False)
    db.commit()
    db.refresh(request)
    return _response(db, request)


def cancel_transfer_request(db: Session, current_user: User, request_id: UUID, remarks: str | None = None) -> EngineerSiteTransferRequestResponse:
    request = _locked_request(db, current_user, request_id)
    if request.requested_by != current_user.user_id:
        _require_transfer_writer(current_user)
        engineer = db.get(Engineer, request.engineer_id)
        if engineer is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Engineer not found")
        _validate_sites(db, current_user, engineer, request.destination_site_id)
    request.status = "CANCELLED"
    request.decided_by = current_user.user_id
    request.decision_timestamp = datetime.utcnow()
    request.decision_remarks = remarks
    request.updated_at = datetime.utcnow()
    log_audit(db, current_user.user_id, request.company_id, "ENGINEER_SITE_TRANSFER_REQUEST_CANCELLED", "EngineerSiteTransferRequest", request.transfer_request_id, "Permanent site transfer cancelled", commit=False)
    db.commit()
    db.refresh(request)
    return _response(db, request)
