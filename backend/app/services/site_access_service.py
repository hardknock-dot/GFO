from datetime import datetime
from uuid import UUID, uuid4

from fastapi import HTTPException, status
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.models.company_site import CompanySite
from app.models.fab_wafer_capability import FabWaferCapability
from app.models.user import User
from app.models.user_company import UserCompany
from app.models.user_site_access import UserSiteAccess
from app.schemas.site import UserSiteAccessCreate, UserSiteAccessUpdate
from app.services.auth_service import (
    get_user_authorized_company_ids,
    get_accessible_site_ids,
    get_vishay_company_ids,
    is_client,
    is_fab_manager,
    is_main_admin,
    is_manager,
    is_ops_executive,
    is_viewer,
    require_site_access,
)


def _require_site_access_inspector(current_user: User) -> None:
    if not (
        is_main_admin(current_user)
        or is_manager(current_user)
        or is_fab_manager(current_user)
        or is_ops_executive(current_user)
    ):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only authorized site administrators may inspect site access.",
        )


def _site_access_scope(db: Session, current_user: User, site_id: UUID | None = None) -> list[UUID]:
    _require_site_access_inspector(current_user)
    allowed = get_accessible_site_ids(db, current_user, required_level="WRITE")
    if site_id is not None and site_id not in set(allowed):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You do not have access to this site")
    return allowed


def list_site_access(
    db: Session,
    current_user: User,
    site_id: UUID | None = None,
    page: int = 1,
    page_size: int = 50,
) -> dict:
    allowed_site_ids = _site_access_scope(db, current_user, site_id)
    if not allowed_site_ids:
        return {"items": [], "page": page, "page_size": page_size, "total": 0, "total_pages": 0}

    filters = [UserSiteAccess.site_id.in_(allowed_site_ids)]
    if site_id is not None:
        filters.append(UserSiteAccess.site_id == site_id)
    base = (
        select(UserSiteAccess, User.full_name, User.email, CompanySite.site_code, CompanySite.site_name)
        .join(User, User.user_id == UserSiteAccess.user_id)
        .join(CompanySite, CompanySite.site_id == UserSiteAccess.site_id)
        .where(*filters)
        .order_by(CompanySite.site_code, User.full_name, User.email)
    )
    total = db.scalar(
        select(func.count()).select_from(UserSiteAccess).where(*filters)
    ) or 0
    rows = db.execute(base.offset((page - 1) * page_size).limit(page_size)).all()
    items = [
        {
            "access_id": access.user_site_access_id,
            "user_id": access.user_id,
            "user_name": name,
            "user_email": email,
            "site_id": access.site_id,
            "site_code": site_code,
            "site_name": site_name,
            "access_level": access.access_level,
            "is_active": access.is_active,
            "granted_by": access.granted_by,
            "updated_by": access.updated_by,
            "created_at": access.created_at,
            "updated_at": access.updated_at,
        }
        for access, name, email, site_code, site_name in rows
    ]
    return {
        "items": items,
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": (total + page_size - 1) // page_size,
    }


def list_eligible_site_access_users(db: Session, current_user: User) -> list[User]:
    _site_access_scope(db, current_user)
    authorized_company_ids = get_user_authorized_company_ids(db, current_user)
    vishay_company_ids = get_vishay_company_ids(db, authorized_company_ids)
    if not vishay_company_ids:
        return []
    membership_user_ids = select(UserCompany.user_id).where(
        UserCompany.company_id.in_(vishay_company_ids)
    )
    return list(
        db.scalars(
            select(User)
            .where(
                User.is_active.is_(True),
                or_(User.company_id.in_(vishay_company_ids), User.user_id.in_(membership_user_ids)),
            )
            .order_by(User.full_name, User.email)
        ).all()
    )


def list_accessible_sites(db: Session, current_user: User) -> list[CompanySite]:
    from app.services.auth_service import get_accessible_site_ids

    site_ids = get_accessible_site_ids(db, current_user, required_level="READ")
    if not site_ids:
        return []
    return list(
        db.scalars(
            select(CompanySite)
            .where(CompanySite.site_id.in_(site_ids), CompanySite.is_active.is_(True))
            .order_by(CompanySite.site_code)
        ).all()
    )


def get_site_capabilities(
    db: Session, site_id: UUID, current_user: User
) -> list[FabWaferCapability]:
    site = require_site_access(db, current_user, site_id, required_level="READ")
    return list(
        db.scalars(
            select(FabWaferCapability)
            .where(FabWaferCapability.site_id == site.site_id)
            .order_by(FabWaferCapability.wafer_size_mm)
        ).all()
    )


def _authorized_admin_for_site(
    db: Session, current_user: User, site_id: UUID
) -> CompanySite:
    site = require_site_access(db, current_user, site_id, required_level="WRITE")
    if current_user.role not in ("Main Admin", "Global Admin", "Manager", "Company Admin"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only authorized administrators may manage site access.",
        )
    return site


def grant_site_access(
    db: Session, current_user: User, data: UserSiteAccessCreate
) -> UserSiteAccess:
    site = _authorized_admin_for_site(db, current_user, data.site_id)
    target = db.get(User, data.user_id)
    if target is None or not target.is_active:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if data.access_level == "WRITE" and (is_client(target) or is_viewer(target)):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Client and Viewer users may only receive READ site access.",
        )

    authorized_companies = set(get_user_authorized_company_ids(db, target))
    if site.company_id not in authorized_companies:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The target user must belong to the site company before site access is granted.",
        )

    existing = db.scalar(
        select(UserSiteAccess).where(
            UserSiteAccess.user_id == data.user_id,
            UserSiteAccess.site_id == data.site_id,
        )
    )
    if existing is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Site access already exists")

    now = datetime.utcnow()
    access = UserSiteAccess(
        user_site_access_id=uuid4(),
        user_id=data.user_id,
        site_id=site.site_id,
        access_level=data.access_level,
        is_active=data.is_active,
        granted_by=current_user.user_id,
        updated_by=current_user.user_id,
        created_at=now,
        updated_at=now,
    )
    db.add(access)
    db.commit()
    db.refresh(access)
    return access


def update_site_access(
    db: Session, current_user: User, access_id: UUID, data: UserSiteAccessUpdate
) -> UserSiteAccess:
    access = db.get(UserSiteAccess, access_id)
    if access is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Site access not found")
    _authorized_admin_for_site(db, current_user, access.site_id)

    values = data.model_dump(exclude_unset=True)
    if "access_level" in values:
        access.access_level = values["access_level"]
    if "is_active" in values:
        access.is_active = values["is_active"]
    access.updated_by = current_user.user_id
    access.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(access)
    return access


def revoke_site_access(db: Session, current_user: User, access_id: UUID) -> None:
    access = db.get(UserSiteAccess, access_id)
    if access is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Site access not found")
    _authorized_admin_for_site(db, current_user, access.site_id)
    # DELETE is a true assignment removal. Authorization is checked before the
    # delete; the production database trigger remains the audit authority.
    db.delete(access)
    db.commit()
