import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from app.database import get_db
from app.models.user import User
from app.schemas.missed_schedule import MissedScheduleResponse, MissedScheduleUpdate
from app.services import missed_schedule_service
from app.services.auth_service import get_current_user, get_missed_schedule_and_verify, enforce_write_permission, enforce_delete_permission
from app.services.audit_service import log_audit, object_to_dict

logger = logging.getLogger(__name__)

from typing import Optional, List
from fastapi import Query
from app.schemas.pagination import PaginatedResponse
from app.services.auth_service import enforce_company_isolation, get_authorized_vishay_site_ids, get_vishay_company_ids

router = APIRouter(prefix="/missed-schedules", tags=["missed-schedules"], dependencies=[Depends(get_current_user)])

@router.get("", response_model=PaginatedResponse[MissedScheduleResponse])
def read_missed_schedules(
    company_id: Optional[UUID] = Query(None),
    company_ids: Optional[List[UUID]] = Query(None),
    schedule_id: Optional[UUID] = Query(None),
    engineer_id: Optional[UUID] = Query(None),
    search: Optional[str] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve paginated missed schedule records with tenant isolation and optional filters.
    """
    try:
        target_cids = company_ids if company_ids is not None else ([company_id] if company_id else None)
        validated_cids = enforce_company_isolation(db, current_user, target_cids)
        scope_cids = validated_cids if isinstance(validated_cids, list) else ([validated_cids] if validated_cids else None)
        res = missed_schedule_service.get_missed_schedules_paginated(
            db=db,
            company_id=validated_cids,
            schedule_id=schedule_id,
            engineer_id=engineer_id,
            search=search,
            site_ids=get_authorized_vishay_site_ids(db, current_user, scope_cids),
            vishay_company_ids=get_vishay_company_ids(db, scope_cids),
            page=page,
            page_size=page_size
        )
        return PaginatedResponse[MissedScheduleResponse](
            items=[MissedScheduleResponse.model_validate(item) for item in res["items"]],
            page=res["page"],
            page_size=res["page_size"],
            total=res["total"],
            total_pages=res["total_pages"]
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error retrieving missed schedules: %s", str(e), exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve missed schedule records from database"
        )

@router.put("/{missed_schedule_id}", response_model=MissedScheduleResponse)
def update_existing_missed_schedule(
    missed_schedule_id: UUID,
    missed_schedule_data: MissedScheduleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        enforce_write_permission(current_user)
        ms = get_missed_schedule_and_verify(db, missed_schedule_id, current_user)
        old_dict = object_to_dict(ms)
        updated = missed_schedule_service.update_missed_schedule(db, missed_schedule_id, missed_schedule_data)
        log_audit(
            db=db,
            user_id=current_user.user_id,
            company_id=current_user.company_id,
            action="UPDATE",
            entity_type="MissedSchedule",
            entity_id=missed_schedule_id,
            description=f"Missed schedule updated ({missed_schedule_id})",
            old_values=old_dict,
            new_values=object_to_dict(updated)
        )
        return updated
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error updating missed schedule record %s: %s", str(missed_schedule_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update missed schedule record in database"
        )

@router.delete("/{missed_schedule_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_missed_schedule(
    missed_schedule_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        enforce_write_permission(current_user)
        enforce_delete_permission(current_user)
        ms = get_missed_schedule_and_verify(db, missed_schedule_id, current_user)
        old_dict = object_to_dict(ms)
        missed_schedule_service.delete_missed_schedule(db, missed_schedule_id)
        log_audit(
            db=db,
            user_id=current_user.user_id,
            company_id=current_user.company_id,
            action="DELETE",
            entity_type="MissedSchedule",
            entity_id=missed_schedule_id,
            description=f"Missed schedule deleted ({missed_schedule_id})",
            old_values=old_dict,
            new_values=None
        )
        return
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error deleting missed schedule record %s: %s", str(missed_schedule_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete missed schedule record from database"
        )
