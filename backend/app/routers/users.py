import logging
import uuid
from uuid import UUID
from datetime import datetime
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select, delete, func, text

from app.database import get_db
from app.models.user import User
from app.models.company import Company
from app.models.user_company import UserCompany
from app.schemas.user import UserResponse, UserCreateRequest, UserUpdateRequest, CompanySummary, UserProfileUpdateRequest, UserMeResponse
from app.services.security import get_password_hash
from app.services.user_service import normalize_username
from app.services.auth_service import get_current_user, is_main_admin, get_user_company_summaries, get_user_authorized_company_ids
from app.services.audit_service import log_audit

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/users", tags=["users"], dependencies=[Depends(get_current_user)])

def check_global_admin(user: User):
    if not is_main_admin(user):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forbidden: Only Main Admin can manage system users and roles."
        )

@router.get("/me", response_model=UserMeResponse)
def get_current_user_profile(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Retrieve authenticated user profile with detailed attributes.
    """
    cids = get_user_authorized_company_ids(db, current_user)
    accessible = [str(c) for c in cids]
    if is_main_admin(current_user):
        accessible.append("all-data")
    comp_summaries = get_user_company_summaries(db, current_user)
    comp = db.get(Company, current_user.company_id) if current_user.company_id else None

    return UserMeResponse(
        id=current_user.user_id,
        name=current_user.full_name,
        email=current_user.email,
        avatar=current_user.avatar_url or "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150&auto=format&fit=crop&q=80",
        avatar_url=current_user.avatar_url,
        goes_by=current_user.goes_by,
        role=current_user.role,
        company_name=comp.company_name if comp else None,
        currentCompanyId=current_user.company_id,
        engineer_id=current_user.engineer_id,
        engineerId=current_user.engineer_id,
        is_active=bool(current_user.is_active),
        last_login=current_user.last_login,
        accessibleCompanies=accessible,
        companies=[CompanySummary.model_validate(c) for c in comp_summaries]
    )

@router.put("/me", response_model=UserMeResponse)
def update_current_user_profile(req: UserProfileUpdateRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Self-service profile update for the currently authenticated user.
    Allows editing non-security sensitive fields: full_name, goes_by, avatar_url.
    """
    old_values = {
        "full_name": current_user.full_name,
        "goes_by": current_user.goes_by,
        "avatar_url": current_user.avatar_url,
    }
    
    if req.full_name is not None and req.full_name.strip():
        current_user.full_name = req.full_name.strip()
    if req.goes_by is not None:
        current_user.goes_by = req.goes_by.strip() or None
    if req.avatar_url is not None:
        current_user.avatar_url = req.avatar_url.strip() or None

    current_user.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(current_user)

    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=current_user.company_id,
        action="USER_PROFILE_UPDATED",
        entity_type="User",
        entity_id=current_user.user_id,
        description=f"User updated their own profile: {current_user.full_name}",
        old_values=old_values,
        new_values={
            "full_name": current_user.full_name,
            "goes_by": current_user.goes_by,
            "avatar_url": current_user.avatar_url,
        }
    )

    cids = get_user_authorized_company_ids(db, current_user)
    accessible = [str(c) for c in cids]
    if is_main_admin(current_user):
        accessible.append("all-data")
    comp_summaries = get_user_company_summaries(db, current_user)
    comp = db.get(Company, current_user.company_id) if current_user.company_id else None

    return UserMeResponse(
        id=current_user.user_id,
        name=current_user.full_name,
        email=current_user.email,
        avatar=current_user.avatar_url or "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=150&auto=format&fit=crop&q=80",
        avatar_url=current_user.avatar_url,
        goes_by=current_user.goes_by,
        role=current_user.role,
        company_name=comp.company_name if comp else None,
        currentCompanyId=current_user.company_id,
        engineer_id=current_user.engineer_id,
        engineerId=current_user.engineer_id,
        is_active=bool(current_user.is_active),
        last_login=current_user.last_login,
        accessibleCompanies=accessible,
        companies=[CompanySummary.model_validate(c) for c in comp_summaries]
    )

@router.get("", response_model=List[UserResponse])
def get_all_users(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Retrieve all user accounts with complete multi-tenant company mappings.
    """
    check_global_admin(current_user)
    users = db.scalars(select(User)).all()
    companies_map = {c.company_id: c for c in db.scalars(select(Company)).all()}
    
    result = []
    for u in users:
        summaries = get_user_company_summaries(db, u)
        comp_obj = companies_map.get(u.company_id) if u.company_id else None
        
        eff_company_id = u.company_id
        eff_company_name = comp_obj.company_name if comp_obj else "Unknown"
        if not eff_company_id and summaries:
            eff_company_id = summaries[0].get("company_id")
            eff_company_name = summaries[0].get("company_name", "Unknown")

        result.append(UserResponse(
            user_id=u.user_id,
            company_id=eff_company_id,
            company_name=eff_company_name,
            full_name=u.full_name,
            email=u.email,
            role=u.role,
            engineer_id=u.engineer_id,
            is_active=bool(u.is_active),
            companies=[CompanySummary.model_validate(c) for c in summaries]
        ))
    return result

@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_new_user(req: UserCreateRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Provision a new user account with multi-company access support.
    """
    check_global_admin(current_user)

    from app.services.user_service import create_user_account
    new_user, _ = create_user_account(
        db=db,
        admin_user=current_user,
        email=req.email,
        full_name=req.full_name,
        role=req.role,
        username=req.username,
        password=req.password,
        must_change_password=req.must_change_password,
        company_id=req.company_id,
        company_ids=req.company_ids,
        engineer_id=req.engineer_id,
        goes_by=req.goes_by,
        avatar_url=req.avatar_url
    )

    summaries = get_user_company_summaries(db, new_user)
    comp = db.get(Company, new_user.company_id) if new_user.company_id else None

    return UserResponse(
        user_id=new_user.user_id,
        company_id=new_user.company_id,
        company_name=comp.company_name if comp else "Unknown",
        full_name=new_user.full_name,
        email=new_user.email,
        username=new_user.username,
        role=new_user.role,
        engineer_id=new_user.engineer_id,
        is_active=bool(new_user.is_active),
        companies=[CompanySummary.model_validate(c) for c in summaries]
    )

@router.put("/{target_user_id}", response_model=UserResponse)
def update_user_details(target_user_id: UUID, req: UserUpdateRequest, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Update user details, role, active status, or multi-company scope transactionally.
    Emits USER_COMPANY_ACCESS_CHANGED audit event when company assignments change.
    """
    check_global_admin(current_user)
    target_user = db.get(User, target_user_id)
    if not target_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    
    old_summaries = get_user_company_summaries(db, target_user)
    old_cids = set(s["company_id"] for s in old_summaries)
    old_comp_names = [s["company_name"] for s in old_summaries]

    if req.full_name is not None:
        target_user.full_name = req.full_name
    if req.username is not None:
        normalized_username = normalize_username(req.username)
        if normalized_username:
            existing_username = db.scalar(
                select(User.user_id).where(
                    func.lower(User.username) == normalized_username,
                    User.user_id != target_user_id,
                )
            )
            if existing_username:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail=f"Username '{normalized_username}' is already taken.",
                )
        target_user.username = normalized_username
    if req.role is not None:
        target_user.role = req.role
    if req.engineer_id is not None:
        target_user.engineer_id = req.engineer_id
    if req.is_active is not None:
        target_user.is_active = req.is_active
    if req.password and req.password.strip():
        target_user.password_hash = get_password_hash(req.password)

    # Handle multi-company scope updates
    company_access_changed = False
    if req.company_ids is not None:
        company_access_changed = True
        new_cids = set(req.company_ids)
        if req.company_id and req.company_id not in new_cids:
            new_cids.add(req.company_id)

        added_cids = new_cids - old_cids
        removed_cids = old_cids - new_cids

        # Delete removed assignments
        if removed_cids:
            db.execute(delete(UserCompany).where(
                UserCompany.user_id == target_user_id,
                UserCompany.company_id.in_(removed_cids)
            ))

        # Add new assignments
        for cid in added_cids:
            comp = db.get(Company, cid)
            if comp:
                db.add(UserCompany(user_id=target_user_id, company_id=cid))

        if req.company_id:
            target_user.company_id = req.company_id
        elif new_cids:
            target_user.company_id = list(new_cids)[0]
    elif req.company_id is not None:
        target_user.company_id = req.company_id
        existing_uc = db.scalar(select(UserCompany).where(UserCompany.user_id == target_user_id, UserCompany.company_id == req.company_id))
        if not existing_uc:
            db.add(UserCompany(user_id=target_user_id, company_id=req.company_id))

    target_user.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(target_user)

    new_summaries = get_user_company_summaries(db, target_user)
    new_comp_names = [s["company_name"] for s in new_summaries]

    if company_access_changed:
        log_audit(
            db=db,
            user_id=current_user.user_id,
            company_id=target_user.company_id,
            action="USER_COMPANY_ACCESS_CHANGED",
            entity_type="User",
            entity_id=target_user.user_id,
            description=f"Company access updated for user '{target_user.full_name}' by {current_user.full_name}",
            old_values={"companies": old_comp_names},
            new_values={
                "companies": new_comp_names,
                "added_companies": [s["company_name"] for s in new_summaries if s["company_id"] in (new_cids - old_cids)],
                "removed_companies": [s["company_name"] for s in old_summaries if s["company_id"] in (old_cids - new_cids)]
            }
        )

    comp = db.get(Company, target_user.company_id)
    return UserResponse(
        user_id=target_user.user_id,
        company_id=target_user.company_id,
        company_name=comp.company_name if comp else "Unknown",
        full_name=target_user.full_name,
        email=target_user.email,
        username=target_user.username,
        role=target_user.role,
        engineer_id=target_user.engineer_id,
        is_active=bool(target_user.is_active),
        companies=[CompanySummary.model_validate(c) for c in new_summaries]
    )

@router.delete("/{target_user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_account(target_user_id: UUID, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    """
    Delete a user account safely by unlinking associated foreign key relationships.
    """
    check_global_admin(current_user)
    if target_user_id == current_user.user_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot delete your own active Main Admin account.")
    target_user = db.get(User, target_user_id)
    if not target_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    # The legacy table is intentionally outside the Fresh-RDS schema. Refuse
    # this workflow explicitly when its contract cannot be verified instead of
    # swallowing a failed cleanup and reporting success.
    try:
        legacy_table = db.execute(
            text("SELECT to_regclass('public.general_delete_requests')")
        ).scalar_one_or_none()
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="User deletion is unavailable because the legacy deletion contract could not be verified.",
        )
    if legacy_table is None:
        raise HTTPException(
            status_code=status.HTTP_501_NOT_IMPLEMENTED,
            detail="User deletion is unavailable on this deployment until the legacy deletion contract is resolved.",
        )
    
    legacy_queries = [
        ("UPDATE general_delete_requests SET requested_by = NULL WHERE requested_by = :uid", {"uid": target_user_id}),
        ("UPDATE general_delete_requests SET reviewed_by = NULL WHERE reviewed_by = :uid", {"uid": target_user_id}),
    ]
    try:
        for stmt, params in legacy_queries:
            db.execute(text(stmt), params)
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="User deletion is unavailable because legacy deletion cleanup could not be completed.",
        )

    safe_queries = [
        ("UPDATE bulk_uploads SET uploaded_by = NULL WHERE uploaded_by = :uid", {"uid": target_user_id}),
        ("UPDATE schedules SET owner_id = NULL WHERE owner_id = :uid", {"uid": target_user_id}),
        ("UPDATE visa_details SET owner_id = NULL WHERE owner_id = :uid", {"uid": target_user_id}),
        ("DELETE FROM user_companies WHERE user_id = :uid", {"uid": target_user_id}),
    ]

    for stmt, params in safe_queries:
        try:
            db.execute(text(stmt), params)
            db.commit()
        except Exception:
            db.rollback()

    try:
        db.delete(target_user)
        db.commit()
    except Exception as e:
        db.rollback()
        logger.error(f"Error deleting user {target_user_id}: {e}", exc_info=True)
        target_user = db.get(User, target_user_id)
        if target_user:
            target_user.is_active = False
            db.commit()
    return
