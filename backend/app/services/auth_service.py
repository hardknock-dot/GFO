from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from sqlalchemy import select, or_
from uuid import UUID
from typing import Optional, List, Any

from app.database import get_db
from app.models.user import User
from app.services.security import decode_access_token

security_scheme = HTTPBearer()

# Role Constants
ROLE_MAIN_ADMIN = "Main Admin"
ROLE_MANAGER = "Manager"
ROLE_OPS_EXECUTIVE = "Ops Executive"
ROLE_ENGINEER = "Engineer"
ROLE_VIEWER = "Viewer"
ROLE_CLIENT = "Client"
ROLE_FAB_MANAGER = "Fab Manager"

def is_main_admin(user: User) -> bool:
    return user.role in (ROLE_MAIN_ADMIN, "Global Admin")

def is_manager(user: User) -> bool:
    return user.role in (ROLE_MANAGER, "Company Admin")

def is_ops_executive(user: User) -> bool:
    return user.role in (ROLE_OPS_EXECUTIVE, "Resource Manager")

def is_engineer_user(user: User) -> bool:
    return user.role in (ROLE_ENGINEER, "Field Engineer")

def is_viewer(user: User) -> bool:
    return user.role == ROLE_VIEWER

def is_client(user: User) -> bool:
    return user.role in (ROLE_CLIENT, "CLIENT", "Client")


def is_fab_manager(user: User) -> bool:
    return user.role == ROLE_FAB_MANAGER


def _is_vishay_company(company: Any) -> bool:
    value = f"{getattr(company, 'short_name', '')} {getattr(company, 'company_name', '')}".lower()
    return "vishay" in value


def is_vishay_company(db: Session, company_id: UUID) -> bool:
    from app.models.company import Company

    return _is_vishay_company(db.get(Company, company_id))


def get_vishay_company_ids(db: Session, company_ids: Optional[List[UUID]] = None) -> set[UUID]:
    from app.models.company import Company

    rows = db.execute(
        select(Company.company_id).where(
            Company.is_active.is_(True),
            *( [Company.company_id.in_(company_ids)] if company_ids else [] ),
            (Company.short_name.ilike("%vishay%") | Company.company_name.ilike("%vishay%")),
        )
    ).scalars().all()
    return set(rows)


def get_accessible_site_ids(
    db: Session,
    current_user: User,
    required_level: str = "READ",
    company_ids: Optional[List[UUID]] = None,
) -> list[UUID]:
    """Resolve active Vishay site access without trusting client-supplied IDs."""
    from app.models.company_site import CompanySite
    from app.models.user_site_access import UserSiteAccess

    authorized_companies = set(get_user_authorized_company_ids(db, current_user))
    if company_ids is not None:
        authorized_companies &= set(company_ids)
    vishay_companies = get_vishay_company_ids(db, list(authorized_companies))
    if not vishay_companies:
        return []

    sites = list(
        db.scalars(
            select(CompanySite).where(
                CompanySite.company_id.in_(vishay_companies),
                CompanySite.is_active.is_(True),
            )
        ).all()
    )
    if is_main_admin(current_user) or is_manager(current_user) or is_client(current_user) or is_viewer(current_user):
        return [site.site_id for site in sites]

    access_rows = db.scalars(
        select(UserSiteAccess).where(
            UserSiteAccess.user_id == current_user.user_id,
            UserSiteAccess.is_active.is_(True),
            UserSiteAccess.site_id.in_([site.site_id for site in sites]),
        )
    ).all()
    allowed = []
    for row in access_rows:
        if not row.is_active:
            continue
        if required_level == "WRITE" and row.access_level != "WRITE":
            continue
        allowed.append(row.site_id)
    return allowed


def get_authorized_vishay_site_ids(
    db: Session,
    current_user: User,
    company_ids: Optional[List[UUID]] = None,
    required_level: str = "READ",
) -> list[UUID]:
    """Return the caller's active Vishay site scope for aggregate queries."""
    normalized = company_ids
    if isinstance(normalized, UUID):
        normalized = [normalized]
    return get_accessible_site_ids(db, current_user, required_level=required_level, company_ids=normalized)


def apply_vishay_engineer_site_scope(stmt, site_ids, vishay_company_ids, company_col, primary_site_col):
    """Apply the authoritative primary-site predicate to engineer-owned queries.

    ``site_ids=[]`` is intentionally restrictive for Vishay.  Non-Vishay rows are
    left unchanged so existing LAM/Axcelis company behavior is preserved.
    """
    if site_ids is None or vishay_company_ids is None:
        return stmt
    return stmt.where(or_(~company_col.in_(vishay_company_ids), primary_site_col.in_(site_ids)))


def apply_vishay_schedule_site_scope(stmt, site_ids, vishay_company_ids, company_col, schedule_site_col):
    """Apply the authoritative schedule-site predicate to schedule-owned queries."""
    if site_ids is None or vishay_company_ids is None:
        return stmt
    return stmt.where(or_(~company_col.in_(vishay_company_ids), schedule_site_col.in_(site_ids)))


def require_site_access(
    db: Session,
    current_user: User,
    site_id: UUID,
    required_level: str = "READ",
):
    from app.models.company_site import CompanySite

    site = db.get(CompanySite, site_id)
    if site is None or not site.is_active:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Site not found")
    if site_id not in set(get_accessible_site_ids(db, current_user, required_level)):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="You do not have access to this site")
    return site


def validate_schedule_site_access(
    db: Session,
    current_user: User,
    company_id: UUID,
    source_site_id: Optional[UUID],
    destination_site_id: Optional[UUID],
    wafer_size: Optional[int],
) -> None:
    """Validate destination capability and write access for schedule changes."""
    from app.models.company_site import CompanySite
    from app.models.fab_wafer_capability import FabWaferCapability
    from app.models.company import Company

    company = db.get(Company, company_id)
    if not _is_vishay_company(company):
        return
    if destination_site_id is None:
        if wafer_size is not None:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Wafer size requires a schedule site")
        if source_site_id is not None:
            require_site_access(db, current_user, source_site_id, "WRITE")
        return
    destination = require_site_access(db, current_user, destination_site_id, "WRITE")
    if destination.company_id != company_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Schedule site must belong to the engineer's company")
    if source_site_id and source_site_id != destination_site_id:
        source = db.get(CompanySite, source_site_id)
        if source is None or source.company_id != company_id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid schedule source site")
        require_site_access(db, current_user, source_site_id, "WRITE")
    if wafer_size is not None:
        capability = db.scalar(select(FabWaferCapability).where(
            FabWaferCapability.site_id == destination_site_id,
            FabWaferCapability.wafer_size_mm == wafer_size,
        ))
        if capability is None:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Wafer size is not supported at the selected site")


def validate_primary_site_change(
    db: Session,
    current_user: User,
    company_id: UUID,
    source_site_id: Optional[UUID],
    destination_site_id: Optional[UUID],
) -> None:
    from app.models.company import Company
    from app.models.company_site import CompanySite

    company = db.get(Company, company_id)
    if not _is_vishay_company(company) or source_site_id == destination_site_id:
        return
    # Primary-site edits are direct assigned-fab changes. Any authenticated
    # caller with WRITE access to the affected Vishay site(s) may perform the
    # change; the database company/site relationship remains authoritative.
    if source_site_id:
        source = db.get(CompanySite, source_site_id)
        if source is None or source.company_id != company_id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Primary site must belong to the engineer's company")
        require_site_access(db, current_user, source_site_id, "WRITE")
    if destination_site_id:
        destination = require_site_access(db, current_user, destination_site_id, "WRITE")
        if destination.company_id != company_id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Primary site must belong to the engineer's company")


def enforce_record_site_access(
    db: Session,
    current_user: User,
    company_id: UUID,
    site_id: Optional[UUID],
) -> None:
    """Protect Vishay records while leaving non-Vishay behavior unchanged."""
    from app.models.company import Company

    company = db.get(Company, company_id)
    if not _is_vishay_company(company) or site_id is None:
        if _is_vishay_company(company) and site_id is None and not (
            is_main_admin(current_user)
            or is_manager(current_user)
            or is_client(current_user)
            or is_viewer(current_user)
            or is_engineer_user(current_user)
        ):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="This Vishay record has no authorized site")
        return
    require_site_access(db, current_user, site_id, "READ")

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    db: Session = Depends(get_db)
) -> User:
    token = credentials.credentials
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    user_id_str = payload.get("sub")
    if not user_id_str:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        user_uuid = UUID(user_id_str)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = db.get(User, user_uuid)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User session invalid",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User account is deactivated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user

from app.models.user_company import UserCompany
from app.models.company import Company

def get_user_authorized_company_ids(db: Session, user: User) -> List[UUID]:
    """
    Retrieve all company UUIDs authorized for the given user from user_companies table.
    """
    if is_main_admin(user):
        comps = db.scalars(select(Company.company_id).where(Company.is_active.is_(True))).all()
        return list(comps)

    stmt = select(UserCompany.company_id).where(UserCompany.user_id == user.user_id)
    cids = list(db.scalars(stmt).all())
    
    if user.company_id and user.company_id not in cids:
        cids.append(user.company_id)
    return cids

def get_user_company_summaries(db: Session, user: User) -> List[dict]:
    cids = get_user_authorized_company_ids(db, user)
    if not cids:
        return []
    comps = db.scalars(select(Company).where(Company.company_id.in_(cids))).all()
    return [
        {
            "company_id": c.company_id,
            "company_name": c.company_name,
            "short_name": c.short_name
        }
        for c in comps
    ]

def enforce_company_isolation(
    db: Any,
    current_user: Any = None,
    company_ids: Optional[Any] = None
) -> Any:
    """
    Ensure non-Main Admin users can only access company scopes assigned to them in user_companies.
    Supports both 2-arg (user, company_ids) and 3-arg (db, user, company_ids).
    Preserves single UUID return type when passed a single UUID.
    Always cleans up transient sessions to prevent pool exhaustion.
    """
    should_close = False
    if isinstance(db, User):
        company_ids = current_user
        current_user = db
        from app.database import SessionLocal
        db = SessionLocal()
        should_close = True

    try:
        was_single = isinstance(company_ids, (UUID, str))
        if isinstance(company_ids, str):
            try:
                company_ids = UUID(company_ids)
            except Exception:
                pass

        authorized_cids = get_user_authorized_company_ids(db, current_user)

        if is_main_admin(current_user):
            if company_ids is None:
                return None
            if isinstance(company_ids, UUID):
                return company_ids if was_single else [company_ids]
            if isinstance(company_ids, list):
                valid = [c for c in company_ids if c is not None]
                return valid if valid else None
            return company_ids

        if company_ids is None:
            return authorized_cids[0] if (was_single and authorized_cids) else authorized_cids

        if isinstance(company_ids, list) and len(company_ids) == 0:
            return authorized_cids

        requested_list: List[UUID] = []
        if isinstance(company_ids, UUID):
            requested_list = [company_ids]
        elif isinstance(company_ids, list):
            for c in company_ids:
                if isinstance(c, str):
                    try:
                        c = UUID(c)
                    except Exception:
                        pass
                if c is not None:
                    requested_list.append(c)

        authorized_set = set(authorized_cids)
        for cid in requested_list:
            if cid not in authorized_set:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"Forbidden: You do not have access to company scope '{cid}'."
                )

        if was_single and len(requested_list) == 1:
            return requested_list[0]
        return requested_list
    finally:
        if should_close:
            db.close()

def enforce_write_permission(current_user: User):
    """
    Ensure Viewers and Clients cannot perform write/mutation operations.
    Engineers can perform limited self-service write operations.
    """
    if is_viewer(current_user) or is_client(current_user):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Forbidden: Your role ({current_user.role}) is read-only and does not have permission to modify data."
        )

def enforce_delete_permission(current_user: User):
    """
    Direct deletion requires Main Admin or Manager role.
    Ops Executive cannot delete directly (must submit Delete Request).
    Viewer and Engineer roles cannot directly delete database records.
    """
    if is_main_admin(current_user) or is_manager(current_user):
        return
    if is_ops_executive(current_user):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden: Ops Executives cannot delete records directly. Please submit a delete request for Manager review."
        )
    raise HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=f"Forbidden: Your role ({current_user.role}) does not have permission to delete records."
    )

def enforce_engineer_self_service(current_user: User, target_engineer_id: Optional[UUID]):
    """
    Ensure users with Engineer role can only access/modify their own engineer profile and records.
    """
    if is_engineer_user(current_user):
        if not current_user.engineer_id or current_user.engineer_id != target_engineer_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Forbidden: Engineers are only allowed to access and modify their own information."
            )

def get_engineer_and_verify(db: Session, engineer_id: UUID, current_user: User) -> Any:
    from app.models.engineer import Engineer
    eng = db.get(Engineer, engineer_id)
    if not eng:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Engineer not found")
    enforce_company_isolation(db, current_user, eng.company_id)
    enforce_engineer_self_service(current_user, eng.engineer_id)
    enforce_record_site_access(db, current_user, eng.company_id, eng.primary_site_id)
    return eng

def get_schedule_and_verify(db: Session, schedule_id: UUID, current_user: User) -> Any:
    from app.models.schedule import Schedule
    from app.models.engineer import Engineer
    sch = db.get(Schedule, schedule_id)
    if not sch:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Schedule not found")
    eng = db.get(Engineer, sch.engineer_id)
    enforce_company_isolation(db, current_user, eng.company_id if eng else None)
    enforce_engineer_self_service(current_user, sch.engineer_id)
    if eng:
        enforce_record_site_access(db, current_user, eng.company_id, sch.site_id or eng.primary_site_id)
    return sch

def get_visa_and_verify(db: Session, visa_id: UUID, current_user: User) -> Any:
    from app.models.visa import Visa
    from app.models.engineer import Engineer
    visa = db.get(Visa, visa_id)
    if not visa:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Visa not found")
    eng = db.get(Engineer, visa.engineer_id)
    enforce_company_isolation(db, current_user, eng.company_id if eng else None)
    enforce_engineer_self_service(current_user, visa.engineer_id)
    if eng:
        enforce_record_site_access(db, current_user, eng.company_id, eng.primary_site_id)
    return visa

def get_leave_and_verify(db: Session, leave_id: UUID, current_user: User) -> Any:
    from app.models.leave import Leave
    from app.models.engineer import Engineer
    lv = db.get(Leave, leave_id)
    if not lv:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Leave not found")
    eng = db.get(Engineer, lv.engineer_id)
    enforce_company_isolation(db, current_user, eng.company_id if eng else None)
    enforce_engineer_self_service(current_user, lv.engineer_id)
    if eng:
        enforce_record_site_access(db, current_user, eng.company_id, eng.primary_site_id)
    return lv

def get_travel_and_verify(db: Session, travel_id: UUID, current_user: User) -> Any:
    from app.models.travel import Travel
    from app.models.schedule import Schedule
    from app.models.engineer import Engineer
    tr = db.get(Travel, travel_id)
    if not tr:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Travel arrangement not found")
    sch = db.get(Schedule, tr.schedule_id)
    eng = db.get(Engineer, sch.engineer_id if sch else None)
    enforce_company_isolation(db, current_user, eng.company_id if eng else None)
    if sch:
        enforce_engineer_self_service(current_user, sch.engineer_id)
        if eng:
            enforce_record_site_access(db, current_user, eng.company_id, sch.site_id or eng.primary_site_id)
    return tr

def get_performance_and_verify(db: Session, performance_id: UUID, current_user: User) -> Any:
    from app.models.performance import Performance
    from app.models.schedule import Schedule
    from app.models.engineer import Engineer
    perf = db.get(Performance, performance_id)
    if not perf:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Performance record not found")
    sch = db.get(Schedule, perf.schedule_id)
    eng = db.get(Engineer, sch.engineer_id if sch else None)
    enforce_company_isolation(db, current_user, eng.company_id if eng else None)
    if sch:
        enforce_engineer_self_service(current_user, sch.engineer_id)
        if eng:
            enforce_record_site_access(db, current_user, eng.company_id, sch.site_id or eng.primary_site_id)
    return perf

def get_missed_schedule_and_verify(db: Session, missed_id: UUID, current_user: User) -> Any:
    from app.models.missed_schedule import MissedSchedule
    from app.models.schedule import Schedule
    from app.models.engineer import Engineer
    ms = db.get(MissedSchedule, missed_id)
    if not ms:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Missed schedule record not found")
    sch = db.get(Schedule, ms.schedule_id)
    eng = db.get(Engineer, sch.engineer_id if sch else None)
    enforce_company_isolation(db, current_user, eng.company_id if eng else None)
    if sch:
        enforce_engineer_self_service(current_user, sch.engineer_id)
        if eng:
            enforce_record_site_access(db, current_user, eng.company_id, sch.site_id or eng.primary_site_id)
    return ms

def get_skill_and_verify(db: Session, skill_id: UUID, current_user: User) -> Any:
    from app.models.skill import Skill
    from app.models.vishay_skill_matrix import VishaySkillMatrix
    from app.models.engineer import Engineer
    skill = db.get(Skill, skill_id)
    if not skill:
        skill = db.get(VishaySkillMatrix, skill_id)
    if not skill:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Skill record not found")
    eng = db.get(Engineer, skill.engineer_id)
    enforce_company_isolation(db, current_user, eng.company_id if eng else None)
    enforce_engineer_self_service(current_user, skill.engineer_id)
    if eng:
        enforce_record_site_access(db, current_user, eng.company_id, eng.primary_site_id)
    return skill
