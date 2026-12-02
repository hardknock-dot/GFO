import re
import uuid
import logging
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any, Tuple
from uuid import UUID

from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select, func

from app.models.user import User
from app.models.company import Company
from app.models.engineer import Engineer
from app.models.user_company import UserCompany
from app.services.security import get_password_hash, generate_temporary_password
from app.services.audit_service import log_audit
from app.services.auth_service import get_user_company_summaries

logger = logging.getLogger(__name__)

# Valid roles recognized by the system
VALID_ROLES = {
    "Main Admin", "Global Admin",
    "Manager", "Company Admin",
    "Ops Executive", "Resource Manager",
    "Engineer", "Field Engineer",
    "Viewer", "Client"
}


def normalize_username(username: Optional[str]) -> Optional[str]:
    """Normalize a supplied username without changing existing stored rows."""
    if username is None:
        return None
    normalized = username.strip().lower()
    return normalized or None

def normalize_name_for_username(name: str) -> str:
    """
    Convert a full name into a clean, normalized username base.
    e.g. 'Rahul Sharma' -> 'rahul.sharma'
    e.g. 'John O'Connor' -> 'john.oconnor'
    """
    if not name or not name.strip():
        return "user"
    
    # Remove apostrophes directly (e.g., O'Connor -> OConnor)
    cleaned = name.strip().lower().replace("'", "")
    # Lowercase and replace remaining non-alphanumeric characters with periods
    cleaned = re.sub(r"[^a-zA-Z0-9]+", ".", cleaned)
    # Strip leading/trailing periods and collapse consecutive periods
    cleaned = re.sub(r"\.+", ".", cleaned).strip(".")
    
    return cleaned if cleaned else "user"

def generate_unique_username(
    db: Session,
    full_name: str,
    fallback_prefix: Optional[str] = None
) -> str:
    """
    Generate a unique username based on the person's name (e.g., rahul.sharma).
    If collisions exist, appends an incrementing counter (e.g., rahul.sharma1, rahul.sharma2)
    until uniqueness in the users table is guaranteed.
    """
    base_username = normalize_name_for_username(full_name)
    if base_username == "user" and fallback_prefix:
        cleaned_fallback = normalize_name_for_username(fallback_prefix)
        if cleaned_fallback and cleaned_fallback != "user":
            base_username = cleaned_fallback

    # Truncate base to ensure room for numeric suffixes within 100 char limit
    base_username = base_username[:90]

    candidate = base_username
    counter = 1

    while True:
        existing = db.scalar(
            select(User.user_id).where(func.lower(User.username) == candidate.lower())
        )
        if not existing:
            return candidate

        candidate = f"{base_username}{counter}"
        counter += 1

def create_user_account(
    db: Session,
    admin_user: User,
    email: str,
    full_name: str,
    role: str,
    username: Optional[str] = None,
    password: Optional[str] = None,
    must_change_password: Optional[bool] = None,
    company_id: Optional[UUID] = None,
    company_ids: Optional[List[UUID]] = None,
    engineer_id: Optional[UUID] = None,
    goes_by: Optional[str] = None,
    avatar_url: Optional[str] = None,
    is_active: bool = True,
    commit: bool = True
) -> Tuple[User, Optional[str]]:
    """
    Unified, secure user account creation service.
    
    Responsibilities:
    - Validates email uniqueness (case-insensitive)
    - Validates associated engineer record if provided
    - Generates or validates unique username
    - Generates cryptographically secure temporary password if password omitted
    - Sets must_change_password=True and 24-hour expiry for temporary passwords
    - Hashes password using bcrypt
    - Resolves primary company and persists all user_companies junction links
    - Emits sanitized audit log
    - NEVER returns plaintext passwords in standard APIs
    """
    clean_email = email.strip().lower()
    if not clean_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="A valid email address is required."
        )

    # 1. Duplicate email check
    existing_user_email = db.scalar(
        select(User.user_id).where(func.lower(User.email) == clean_email)
    )
    if existing_user_email:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A user with email '{clean_email}' already exists."
        )

    # 2. Validate engineer profile if linked
    if engineer_id:
        eng = db.get(Engineer, engineer_id)
        if not eng:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Associated engineer profile '{engineer_id}' does not exist."
            )

    # 3. Resolve or generate unique username
    clean_username = normalize_username(username)
    if clean_username:
        existing_username = db.scalar(
            select(User.user_id).where(func.lower(User.username) == clean_username.lower())
        )
        if existing_username:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Username '{clean_username}' is already taken."
            )
        final_username = clean_username
    else:
        email_prefix = clean_email.split("@")[0] if "@" in clean_email else None
        final_username = generate_unique_username(db, full_name, fallback_prefix=email_prefix)

    # 4. Resolve password & temporary credential requirements
    is_temporary = False
    if password and password.strip():
        plain_password = password.strip()
        force_change = must_change_password if must_change_password is not None else False
        expires_at = datetime.utcnow() + timedelta(hours=24) if force_change else None
    else:
        # Generate cryptographically secure random temporary password
        plain_password = generate_temporary_password(16)
        force_change = True
        expires_at = datetime.utcnow() + timedelta(hours=24)
        is_temporary = True

    password_hash = get_password_hash(plain_password)

    # 5. Company scope resolution
    target_company_ids: List[UUID] = []
    if company_ids:
        target_company_ids.extend([cid for cid in company_ids if cid])
    if company_id and company_id not in target_company_ids:
        target_company_ids.append(company_id)

    if not target_company_ids:
        if admin_user.company_id:
            target_company_ids = [admin_user.company_id]
        else:
            first_comp = db.scalar(select(Company.company_id).where(Company.is_active.is_(True)).limit(1))
            if not first_comp:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="No active companies exist to associate with the user."
                )
            target_company_ids = [first_comp]

    primary_company_id = company_id if company_id else target_company_ids[0]
    primary_comp = db.get(Company, primary_company_id)
    if not primary_comp:
        primary_company_id = target_company_ids[0]

    # 6. Instantiate & persist new User
    new_user_id = uuid.uuid4()
    new_user = User(
        user_id=new_user_id,
        company_id=primary_company_id,
        engineer_id=engineer_id,
        full_name=full_name.strip(),
        email=clean_email,
        username=final_username,
        password_hash=password_hash,
        goes_by=goes_by.strip() if goes_by else None,
        avatar_url=avatar_url.strip() if avatar_url else None,
        role=role,
        is_active=is_active,
        must_change_password=force_change,
        temp_password_expires_at=expires_at,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    db.add(new_user)
    db.flush()

    # 7. Persist multi-tenant user_companies junction records
    for cid in set(target_company_ids):
        comp = db.get(Company, cid)
        if comp:
            uc = UserCompany(user_id=new_user_id, company_id=cid)
            db.add(uc)

    if commit:
        db.commit()
        db.refresh(new_user)
    else:
        db.flush()

    # 8. Audit Logging (sanitized, password is NEVER logged)
    summaries = get_user_company_summaries(db, new_user)
    log_audit(
        db=db,
        user_id=admin_user.user_id,
        company_id=primary_company_id,
        action="USER_CREATED",
        entity_type="User",
        entity_id=new_user.user_id,
        description=(
            f"User account created: {new_user.full_name} ({new_user.role}, @{new_user.username}) "
            f"with {len(summaries)} company scope(s). Must change password: {force_change}."
        ),
        new_values={
            "email": new_user.email,
            "username": new_user.username,
            "role": new_user.role,
            "must_change_password": new_user.must_change_password,
            "engineer_id": str(new_user.engineer_id) if new_user.engineer_id else None,
            "companies": [s["company_name"] for s in summaries]
        },
        commit=commit
    )

    # Return created user and in-memory temporary password (if generated).
    # Used solely by one-time authorized export generators. Standard APIs discard it.
    temp_pwd_for_caller = plain_password if (is_temporary or force_change) else None
    return new_user, temp_pwd_for_caller
