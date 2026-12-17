from sqlalchemy import select, and_, or_, func
from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any, Union
from uuid import UUID
import uuid
import math
from datetime import datetime

from app.models.skill import Skill
from app.models.vishay_skill_matrix import VishaySkillMatrix
from app.models.engineer import Engineer
from app.schemas.skill import SkillCreate, SkillUpdate
from fastapi import HTTPException, status
from app.services.auth_service import apply_vishay_engineer_site_scope, is_vishay_company


def _is_vishay_company_id(db: Session, company_id: UUID) -> bool:
    return is_vishay_company(db, company_id)

def get_skills_paginated(
    db: Session,
    company_id: Optional[Union[UUID, List[UUID]]] = None,
    engineer_id: Optional[UUID] = None,
    site_ids=None,
    vishay_company_ids=None,
    search: Optional[str] = None,
    category: Optional[str] = None,
    page: int = 1,
    page_size: int = 20
) -> Dict[str, Any]:
    requested_company_ids = set(company_id) if isinstance(company_id, (list, set, tuple)) else ({company_id} if company_id else set())
    vishay_ids = set(vishay_company_ids or [])
    if requested_company_ids and requested_company_ids.issubset(vishay_ids):
        stmt = select(VishaySkillMatrix).join(Engineer, VishaySkillMatrix.engineer_id == Engineer.engineer_id)
        conditions = [Engineer.company_id.in_(requested_company_ids)]
        if engineer_id:
            conditions.append(VishaySkillMatrix.engineer_id == engineer_id)
        if search:
            search_pattern = f"%{search.strip()}%"
            conditions.append(or_(
                VishaySkillMatrix.equipment_manufacturer.ilike(search_pattern),
                VishaySkillMatrix.model.ilike(search_pattern),
                VishaySkillMatrix.process.ilike(search_pattern),
                VishaySkillMatrix.chamber.ilike(search_pattern),
                VishaySkillMatrix.skill_level.ilike(search_pattern),
                VishaySkillMatrix.most_relevant_position.ilike(search_pattern),
                Engineer.engineer_name.ilike(search_pattern),
            ))
        stmt = apply_vishay_engineer_site_scope(stmt, site_ids, vishay_ids, Engineer.company_id, Engineer.primary_site_id)
        count_stmt = select(func.count()).select_from(stmt.where(and_(*conditions)).subquery())
        total = db.scalar(count_stmt) or 0
        total_pages = math.ceil(total / page_size) if page_size > 0 else (1 if total > 0 else 0)
        stmt = stmt.where(and_(*conditions)).order_by(VishaySkillMatrix.last_time_on_tool.desc().nullslast(), VishaySkillMatrix.skill_matrix_id.desc()).offset((page - 1) * page_size).limit(page_size)
        return {
            "items": list(db.scalars(stmt).all()),
            "page": page,
            "page_size": page_size,
            "total": total,
            "total_pages": total_pages,
        }

    stmt = select(Skill).join(Engineer, Skill.engineer_id == Engineer.engineer_id)
    
    conditions = []
    if company_id is not None:
        if isinstance(company_id, (list, set, tuple)):
            conditions.append(Engineer.company_id.in_(company_id))
        else:
            conditions.append(Engineer.company_id == company_id)

    if engineer_id:
        conditions.append(Skill.engineer_id == engineer_id)

    if category:
        conditions.append(Skill.tool_type.ilike(f"%{category}%"))

    stmt = apply_vishay_engineer_site_scope(stmt, site_ids, vishay_company_ids, Engineer.company_id, Engineer.primary_site_id)

    if search:
        search_pattern = f"%{search.strip()}%"
        conditions.append(
            or_(
                Skill.tool_type.ilike(search_pattern),
                Skill.country.ilike(search_pattern),
                Skill.fab.ilike(search_pattern),
                Skill.role.ilike(search_pattern),
                Skill.comments.ilike(search_pattern),
                Engineer.engineer_name.ilike(search_pattern),
                Engineer.orbit_id.ilike(search_pattern)
            )
        )

    if conditions:
        stmt = stmt.where(and_(*conditions))

    count_stmt = select(func.count()).select_from(stmt.subquery())
    total = db.scalar(count_stmt) or 0

    total_pages = math.ceil(total / page_size) if page_size > 0 else (1 if total > 0 else 0)
    offset = (page - 1) * page_size
    stmt = stmt.order_by(Skill.created_at.desc()).offset(offset).limit(page_size)

    items = list(db.scalars(stmt).all())

    return {
        "items": items,
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages
    }

def get_engineer_skills(db: Session, engineer_id: UUID) -> List[Skill]:
    """
    Retrieve skill-matrix records associated with one engineer from PostgreSQL.
    """
    engineer = db.get(Engineer, engineer_id)
    if engineer is not None and _is_vishay_company_id(db, engineer.company_id):
        stmt = select(VishaySkillMatrix).where(VishaySkillMatrix.engineer_id == engineer_id)
        return list(db.scalars(stmt).all())
    stmt = select(Skill).where(Skill.engineer_id == engineer_id)
    result = db.scalars(stmt).all()
    return list(result)

def create_skill(db: Session, engineer_id: UUID, skill_data: SkillCreate) -> Skill:
    """
    Create a new skill record associated with one engineer.
    """
    # 1. Verify the engineer exists
    engineer = db.get(Engineer, engineer_id)
    if engineer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Engineer not found"
        )

    if _is_vishay_company_id(db, engineer.company_id):
        db_skill = VishaySkillMatrix(
            skill_matrix_id=uuid.uuid4(),
            engineer_id=engineer_id,
            company_id=engineer.company_id,
            equipment_manufacturer=skill_data.equipment_manufacturer,
            wafer_size=skill_data.wafer_size,
            model=skill_data.model,
            process=skill_data.process,
            chamber=skill_data.chamber,
            years_experience=skill_data.years_experience,
            last_time_on_tool=skill_data.last_time_on_tool,
            skill_level=skill_data.skill_level,
            preventive_maintenance=skill_data.preventive_maintenance,
            corrective_maintenance=skill_data.corrective_maintenance,
            process_startup=skill_data.process_startup,
            installation_experience=skill_data.installation_experience,
            decommission_experience=skill_data.decommission_experience,
            vendor_trained=skill_data.vendor_trained,
            most_relevant_position=skill_data.most_relevant_position,
            certification_level=skill_data.certification_level,
        )
        db.add(db_skill)
        db.commit()
        db.refresh(db_skill)
        return db_skill

    # 2. Create the legacy LAM/CCS skill
    db_skill = Skill(
        skill_id=uuid.uuid4(),
        engineer_id=engineer_id,
        country=skill_data.country,
        fab=skill_data.fab,
        wafer_size=skill_data.wafer_size,
        tool_type=skill_data.tool_type,
        start_date=skill_data.start_date,
        end_date=skill_data.end_date,
        number_of_tools=skill_data.number_of_tools,
        role=skill_data.role,
        previous_process_startup=skill_data.previous_process_startup,
        previous_cm_pm=skill_data.previous_cm_pm,
        ready_for_primary_role=skill_data.ready_for_primary_role,
        comments=skill_data.comments,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    db.add(db_skill)
    db.commit()
    db.refresh(db_skill)
    return db_skill

def update_skill(db: Session, skill_id: UUID, skill_data: SkillUpdate):
    """
    Update an existing skill record.
    """
    # 1. Find the skill
    db_skill = db.get(Skill, skill_id)
    if db_skill is None:
        db_skill = db.get(VishaySkillMatrix, skill_id)
    if db_skill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )

    if isinstance(db_skill, VishaySkillMatrix):
        for field, value in skill_data.model_dump(exclude_unset=True).items():
            if hasattr(db_skill, field):
                setattr(db_skill, field, value)
        db.commit()
        db.refresh(db_skill)
        return db_skill

    # 2. Update allowed legacy fields
    if skill_data.country is not None:
        db_skill.country = skill_data.country
    if skill_data.fab is not None:
        db_skill.fab = skill_data.fab
    if skill_data.wafer_size is not None:
        db_skill.wafer_size = skill_data.wafer_size
    if skill_data.tool_type is not None:
        db_skill.tool_type = skill_data.tool_type
    if skill_data.start_date is not None:
        db_skill.start_date = skill_data.start_date
    if skill_data.end_date is not None:
        db_skill.end_date = skill_data.end_date
    if skill_data.number_of_tools is not None:
        db_skill.number_of_tools = skill_data.number_of_tools
    if skill_data.role is not None:
        db_skill.role = skill_data.role
    if skill_data.previous_process_startup is not None:
        db_skill.previous_process_startup = skill_data.previous_process_startup
    if skill_data.previous_cm_pm is not None:
        db_skill.previous_cm_pm = skill_data.previous_cm_pm
    if skill_data.ready_for_primary_role is not None:
        db_skill.ready_for_primary_role = skill_data.ready_for_primary_role
    if skill_data.comments is not None:
        db_skill.comments = skill_data.comments

    db_skill.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(db_skill)
    return db_skill

def delete_skill(db: Session, skill_id: UUID) -> None:
    """
    Delete a skill record.
    """
    # 1. Find the skill
    db_skill = db.get(Skill, skill_id) or db.get(VishaySkillMatrix, skill_id)
    if db_skill is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Skill not found"
        )

    # 2. Delete the skill
    db.delete(db_skill)
    db.commit()
