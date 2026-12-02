import logging
from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import List, Optional
from uuid import UUID
from app.models.company import Company
from app.models.company_theme import CompanyThemeSettings

import uuid
from datetime import datetime
from app.schemas.company import CompanyCreate, CompanyUpdate
from app.services.company_theme_service import get_or_create_company_theme

logger = logging.getLogger(__name__)

def get_companies(db: Session, include_inactive: bool = False) -> List[Company]:
    """
    Retrieve companies from PostgreSQL and populate theme_key.
    """
    if include_inactive:
        stmt = select(Company)
    else:
        stmt = select(Company).where(Company.is_active == True)
    companies = list(db.scalars(stmt).all())
    for comp in companies:
        theme = get_or_create_company_theme(db, comp.company_id)
        setattr(comp, "theme_key", theme.theme_key if theme else "default")
    return companies

def get_company_by_id(db: Session, company_id: UUID) -> Optional[Company]:
    """
    Retrieve a single company by UUID from PostgreSQL and populate theme_key.
    """
    comp = db.get(Company, company_id)
    if comp:
        theme = get_or_create_company_theme(db, comp.company_id)
        setattr(comp, "theme_key", theme.theme_key if theme else "default")
    return comp

from app.schemas.company_theme import ALLOWED_THEME_KEYS

def create_company(db: Session, data: CompanyCreate) -> Company:
    comp = Company(
        company_id=uuid.uuid4(),
        company_name=data.company_name,
        short_name=data.short_name,
        logo=data.logo,
        is_active=data.is_active,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    db.add(comp)
    db.commit()
    db.refresh(comp)

    # Create associated company_theme_settings row
    tk = str(data.theme_key).strip().lower() if data.theme_key else "default"
    if tk not in ALLOWED_THEME_KEYS:
        tk = "default"

    theme = CompanyThemeSettings(
        company_theme_id=uuid.uuid4(),
        company_id=comp.company_id,
        theme_key=tk,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    db.add(theme)
    db.commit()

    setattr(comp, "theme_key", tk)
    return comp

def update_company(db: Session, company_id: UUID, data: CompanyUpdate) -> Company:
    comp = db.get(Company, company_id)
    if not comp:
        raise ValueError("Company not found")
    if data.company_name is not None:
        comp.company_name = data.company_name
    if data.short_name is not None:
        comp.short_name = data.short_name
    if data.logo is not None:
        comp.logo = data.logo
    if data.is_active is not None:
        comp.is_active = data.is_active
    comp.updated_at = datetime.utcnow()

    if data.theme_key is not None:
        tk = str(data.theme_key).strip().lower()
        if tk in ALLOWED_THEME_KEYS:
            theme = get_or_create_company_theme(db, company_id)
            theme.theme_key = tk
            theme.updated_at = datetime.utcnow()
            db.add(theme)

    db.commit()
    db.refresh(comp)


    theme = get_or_create_company_theme(db, company_id)
    setattr(comp, "theme_key", theme.theme_key if theme else "default")
    return comp


from fastapi import HTTPException, status
from sqlalchemy import text

def delete_company(db: Session, company_id: UUID) -> None:
    comp = db.get(Company, company_id)
    if not comp:
        return

    cid_param = {"cid": company_id}

    blocking_queries = {
        "schedules": "SELECT COUNT(*) FROM schedules s JOIN engineers e ON e.engineer_id = s.engineer_id WHERE e.company_id = :cid",
        "visa_details": "SELECT COUNT(*) FROM visa_details v JOIN engineers e ON e.engineer_id = v.engineer_id WHERE e.company_id = :cid",
        "travel_arrangements": "SELECT COUNT(*) FROM travel_arrangements t JOIN schedules s ON s.schedule_id = t.schedule_id JOIN engineers e ON e.engineer_id = s.engineer_id WHERE e.company_id = :cid",
        "missed_schedules": "SELECT COUNT(*) FROM missed_schedules m JOIN schedules s ON s.schedule_id = m.schedule_id JOIN engineers e ON e.engineer_id = s.engineer_id WHERE e.company_id = :cid",
        "review_tasks": "SELECT COUNT(*) FROM review_tasks WHERE company_id = :cid OR engineer_id IN (SELECT engineer_id FROM engineers WHERE company_id = :cid)",
        "delete_requests": "SELECT COUNT(*) FROM delete_requests WHERE company_id = :cid",
        "bulk_uploads": "SELECT COUNT(*) FROM bulk_uploads WHERE company_id = :cid",
        "engineer_status_change_requests": "SELECT COUNT(*) FROM engineer_status_change_requests WHERE company_id = :cid",
        "engineer_deletion_requests_requested_by": "SELECT COUNT(*) FROM engineer_deletion_requests r JOIN users u ON u.user_id = r.requested_by WHERE u.company_id = :cid AND u.role NOT IN ('Main Admin', 'Global Admin') AND NOT EXISTS (SELECT 1 FROM user_companies WHERE user_companies.user_id = u.user_id AND user_companies.company_id <> :cid)",
        "engineer_status_change_requests_requested_by": "SELECT COUNT(*) FROM engineer_status_change_requests r JOIN users u ON u.user_id = r.requested_by WHERE u.company_id = :cid AND u.role NOT IN ('Main Admin', 'Global Admin') AND NOT EXISTS (SELECT 1 FROM user_companies WHERE user_companies.user_id = u.user_id AND user_companies.company_id <> :cid)",
        "deployment_diary": "SELECT COUNT(*) FROM deployment_diary WHERE company_id = :cid OR engineer_id IN (SELECT engineer_id FROM engineers WHERE company_id = :cid)",
        "ion_skill_experiences": "SELECT COUNT(*) FROM ion_skill_experiences WHERE company_id = :cid",
        "ion_skill_assessments": "SELECT COUNT(*) FROM ion_skill_assessments WHERE company_id = :cid OR engineer_id IN (SELECT engineer_id FROM engineers WHERE company_id = :cid)",
    }
    blockers = []
    try:
        for name, stmt in blocking_queries.items():
            count = db.execute(text(stmt), cid_param).scalar_one()
            if count:
                blockers.append(f"{name}={count}")
    except Exception:
        db.rollback()
        logger.exception("Unable to verify company deletion dependencies")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to verify company deletion dependencies.",
        )
    if blockers:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Company cannot be deleted because dependent records exist: " + ", ".join(blockers),
        )

    # Delete only records whose approved policy permits application cleanup.
    cascade_queries = [
        # No schedule-linked RESTRICT records remain after the preflight above.
        ("DELETE FROM performances WHERE schedule_id IN (SELECT schedule_id FROM schedules WHERE engineer_id IN (SELECT engineer_id FROM engineers WHERE company_id = :cid))", cid_param),
        # Application-enforced relationships retain their existing cleanup.
        ("DELETE FROM skills WHERE engineer_id IN (SELECT engineer_id FROM engineers WHERE company_id = :cid)", cid_param),
        ("DELETE FROM leaves WHERE engineer_id IN (SELECT engineer_id FROM engineers WHERE company_id = :cid)", cid_param),
        # Approved CASCADE relationships.
        ("DELETE FROM engineer_deletion_requests WHERE company_id = :cid", cid_param),
        # Delete only users whose primary company is being removed and who have
        # no membership in another company. Multi-company users are retained.
        ("DELETE FROM users WHERE company_id = :cid AND role NOT IN ('Main Admin', 'Global Admin') AND NOT EXISTS (SELECT 1 FROM user_companies WHERE user_companies.user_id = users.user_id AND user_companies.company_id <> :cid)", cid_param),
        # users.company_id is approved SET NULL for retained users.
        ("UPDATE users SET company_id = NULL WHERE company_id = :cid", cid_param),
        ("DELETE FROM user_companies WHERE company_id = :cid", cid_param),
        ("DELETE FROM company_theme_settings WHERE company_id = :cid", cid_param),
        ("DELETE FROM company_settings WHERE company_id = :cid", cid_param),
        # Engineers.company_id remains application-enforced.
        ("UPDATE users SET engineer_id = NULL WHERE engineer_id IN (SELECT engineer_id FROM engineers WHERE company_id = :cid)", cid_param),
        ("DELETE FROM engineers WHERE company_id = :cid", cid_param),
    ]

    try:
        for stmt, params in cascade_queries:
            db.execute(text(stmt), params)
        comp = db.get(Company, company_id)
        if comp:
            db.delete(comp)
        db.commit()
    except Exception:
        db.rollback()
        logger.exception("Company deletion failed; transaction rolled back")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Company deletion failed; no changes were committed.",
        )


