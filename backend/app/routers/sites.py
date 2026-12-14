from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.site import (
    CompanySiteResponse,
    FabWaferCapabilityResponse,
    UserSiteAccessCreate,
    UserSiteAccessResponse,
    UserSiteAccessUpdate,
    SiteAccessListResponse,
    EligibleSiteAccessUser,
)
from app.services import site_access_service
from app.services.auth_service import get_current_user
from app.models.user import User

router = APIRouter(prefix="/sites", tags=["sites"])


@router.get("", response_model=List[CompanySiteResponse])
def list_sites(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return site_access_service.list_accessible_sites(db, current_user)


@router.get("/me", response_model=List[CompanySiteResponse])
def list_my_sites(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return site_access_service.list_accessible_sites(db, current_user)


@router.get("/access", response_model=SiteAccessListResponse)
def list_site_access(
    site_id: UUID | None = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return site_access_service.list_site_access(db, current_user, site_id, page, page_size)


@router.get("/access/eligible-users", response_model=List[EligibleSiteAccessUser])
def list_eligible_site_access_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return site_access_service.list_eligible_site_access_users(db, current_user)


@router.get("/{site_id}/capabilities", response_model=List[FabWaferCapabilityResponse])
def list_site_capabilities(
    site_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return site_access_service.get_site_capabilities(db, site_id, current_user)


@router.post("/access", response_model=UserSiteAccessResponse, status_code=status.HTTP_201_CREATED)
def create_site_access(
    data: UserSiteAccessCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return site_access_service.grant_site_access(db, current_user, data)


@router.put("/access/{access_id}", response_model=UserSiteAccessResponse)
def change_site_access(
    access_id: UUID,
    data: UserSiteAccessUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return site_access_service.update_site_access(db, current_user, access_id, data)


@router.delete("/access/{access_id}", status_code=status.HTTP_204_NO_CONTENT)
def revoke_site_access(
    access_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    site_access_service.revoke_site_access(db, current_user, access_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
