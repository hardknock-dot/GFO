import logging
from fastapi import APIRouter, Depends, HTTPException, status as http_status, Query
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID
from app.database import get_db
from app.schemas.engineer import EngineerResponse, EngineerCreate, EngineerUpdate
from app.schemas.skill import SkillResponse, SkillCreate
from app.schemas.schedule import ScheduleResponse, ScheduleCreate
from app.schemas.visa import VisaResponse, VisaCreate
from app.schemas.travel import TravelResponse
from app.schemas.performance import PerformanceResponse
from app.schemas.leave import LeaveResponse, LeaveCreate
from app.schemas.missed_schedule import MissedScheduleResponse
from app.services import (
    engineer_service,
    skill_service,
    schedule_service,
    visa_service,
    travel_service,
    performance_service,
    leave_service,
    missed_schedule_service,
    company_service,
    readiness_service
)
from app.services.auth_service import (
    get_current_user,
    enforce_company_isolation,
    get_engineer_and_verify,
    enforce_write_permission,
    enforce_delete_permission,
    is_main_admin,
    is_manager,
    is_client,
    is_viewer,
    is_engineer_user,
    get_accessible_site_ids,
    get_vishay_company_ids,
    get_authorized_vishay_site_ids,
    is_vishay_company,
    validate_primary_site_change,
    validate_schedule_site_access,
)
from app.models.user import User
from app.models.engineer import Engineer
from datetime import date
from typing import Optional
from app.schemas.engineer_matching import EngineerMatchRequest, EngineerMatchResponse
from app.services.engineer_matching import match_engineers
from app.services.auth_service import get_user_authorized_company_ids

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/engineers", tags=["engineers"], dependencies=[Depends(get_current_user)])

from app.schemas.pagination import PaginatedResponse

@router.post("/match", response_model=EngineerMatchResponse)
def match_engineers_endpoint(
    req: EngineerMatchRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Deterministic Engineer Allocation & Matching Engine Endpoint.
    Evaluates candidate engineers for a deployment requirement while strictly enforcing multi-tenant company isolation.
    """
    try:
        # Enforce tenant security: user authorized company IDs ONLY
        authorized_cids = get_user_authorized_company_ids(db, current_user)
        if not authorized_cids:
            raise HTTPException(
                status_code=http_status.HTTP_403_FORBIDDEN,
                detail="User has no authorized companies for engineer matching"
            )
        return match_engineers(
            db=db,
            authorized_company_ids=authorized_cids,
            req=req,
            authorized_site_ids=get_authorized_vishay_site_ids(db, current_user, authorized_cids),
            vishay_company_ids=get_vishay_company_ids(db, authorized_cids),
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error executing engineer matching: %s", str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to execute engineer matching: {str(e)}"
        )

@router.get("/options")
def read_engineer_filter_options(
    company_id: Optional[UUID] = Query(None),
    company_ids: Optional[List[UUID]] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve dynamic filter options metadata (distinct tool modules, distinct tool names, experience ranges).
    Enforces multi-tenant company isolation.
    """
    try:
        target_cids = company_ids if company_ids is not None else ([company_id] if company_id else None)
        validated_cids = enforce_company_isolation(db, current_user, target_cids)
        scope_cids = validated_cids if isinstance(validated_cids, list) else ([validated_cids] if validated_cids else None)
        return engineer_service.get_engineer_filter_options(
            db=db,
            company_id=validated_cids,
            site_ids=get_authorized_vishay_site_ids(db, current_user, scope_cids),
            vishay_company_ids=get_vishay_company_ids(db, scope_cids),
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error retrieving engineer filter options: %s", str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve engineer filter options metadata"
        )

@router.get("", response_model=PaginatedResponse[EngineerResponse])
def read_engineers(
    company_id: Optional[UUID] = Query(None),
    company_ids: Optional[List[UUID]] = Query(None),
    search: Optional[str] = Query(None),
    q: Optional[str] = Query(None),
    status_filter: Optional[str] = Query(None, alias="status"),
    level: Optional[str] = Query(None),
    primary_tool: Optional[str] = Query(None),
    tool_name: Optional[str] = Query(None),
    tool_modules: Optional[List[str]] = Query(None),
    tool_names: Optional[List[str]] = Query(None),
    consumer_min: Optional[float] = Query(None),
    consumer_max: Optional[float] = Query(None),
    customer_min: Optional[float] = Query(None),
    customer_max: Optional[float] = Query(None),
    industry_min: Optional[float] = Query(None),
    industry_max: Optional[float] = Query(None),
    country: Optional[str] = Query(None),
    countries: Optional[List[str]] = Query(None),
    fab: Optional[str] = Query(None),
    fabs: Optional[List[str]] = Query(None),
    primary_site_id: Optional[UUID] = Query(None),
    primary_site_unassigned: bool = Query(False),
    operational_site_id: Optional[UUID] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=1000),
    sort_by: Optional[str] = Query(None),
    sort_order: Optional[str] = Query("asc"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve paginated engineers from the database with optional search and advanced filters.
    """
    try:
        target_cids = company_ids if company_ids is not None else ([company_id] if company_id else None)
        validated_cids = enforce_company_isolation(db, current_user, target_cids)
        scope_cids = validated_cids if isinstance(validated_cids, list) else ([validated_cids] if validated_cids else None)
        vishay_cids = get_vishay_company_ids(db, scope_cids)
        site_ids = get_accessible_site_ids(db, current_user, "READ", scope_cids)
        if primary_site_id is not None and vishay_cids and primary_site_id not in set(site_ids):
            raise HTTPException(status_code=http_status.HTTP_403_FORBIDDEN, detail="You do not have access to this site")
        effective_consumer_min = consumer_min if consumer_min is not None else customer_min
        effective_consumer_max = consumer_max if consumer_max is not None else customer_max

        res = engineer_service.get_engineers_paginated(
            db=db,
            company_id=validated_cids,
            search=search,
            q=q,
            status_filter=status_filter,
            level_filter=level,
            primary_tool_filter=primary_tool,
            tool_name_filter=tool_name,
            tool_modules=tool_modules,
            tool_names=tool_names,
            consumer_min=effective_consumer_min,
            consumer_max=effective_consumer_max,
            industry_min=industry_min,
            industry_max=industry_max,
            country_filter=country,
            countries=countries,
            fab_filter=fab,
            fabs=fabs,
            primary_site_id=primary_site_id,
            primary_site_unassigned=primary_site_unassigned,
            operational_site_id=operational_site_id,
            page=page,
            page_size=page_size,
            sort_by=sort_by,
            sort_order=sort_order,
            accessible_site_ids=site_ids,
            vishay_company_ids=list(vishay_cids),
            include_unassigned_vishay=(
                is_main_admin(current_user)
                or is_manager(current_user)
                or is_client(current_user)
                or is_viewer(current_user)
            ),
            engineer_id_filter=current_user.engineer_id if is_engineer_user(current_user) else None,
        )
        return PaginatedResponse[EngineerResponse](
            items=[EngineerResponse.model_validate(item) for item in res["items"]],
            page=res["page"],
            page_size=res["page_size"],
            total=res["total"],
            total_pages=res["total_pages"]
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error retrieving engineers from database: %s", str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve engineers from database"
        )


@router.post("", response_model=EngineerResponse, status_code=http_status.HTTP_201_CREATED)
def create_engineer(
    engineer_data: EngineerCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new engineer record in PostgreSQL.
    """
    try:
        enforce_write_permission(current_user)
        enforce_company_isolation(current_user, engineer_data.company_id)
        db_company = company_service.get_company_by_id(db, engineer_data.company_id)
        if db_company is None:
            raise HTTPException(
                status_code=http_status.HTTP_404_NOT_FOUND,
                detail="Specified company does not exist"
            )
        if is_vishay_company(db, engineer_data.company_id) and engineer_data.primary_site_id is None:
            raise HTTPException(
                status_code=http_status.HTTP_400_BAD_REQUEST,
                detail="An assigned fab is required for new Vishay engineers",
            )
        if engineer_data.primary_site_id is not None:
            validate_primary_site_change(
                db, current_user, engineer_data.company_id, None, engineer_data.primary_site_id
            )
        return engineer_service.create_engineer(db, engineer_data, current_user_id=current_user.user_id)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error creating engineer in database: %s", str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create engineer record in database"
        )

@router.get("/{engineer_id}", response_model=EngineerResponse)
def read_engineer(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve a single engineer by UUID.
    """
    try:
        db_engineer = get_engineer_and_verify(db, engineer_id, current_user)
        return db_engineer
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error retrieving engineer %s from database: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve engineer from database"
        )

@router.get("/{engineer_id}/report")
def read_engineer_report(
    engineer_id: UUID,
    start_date: Optional[date] = Query(None),
    end_date: Optional[date] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve individual engineer historical report filtered by date range.
    """
    get_engineer_and_verify(db, engineer_id, current_user)
    return engineer_service.get_engineer_report_data(db, engineer_id, start_date=start_date, end_date=end_date)

@router.put("/{engineer_id}", response_model=EngineerResponse)
def update_existing_engineer(
    engineer_id: UUID,
    engineer_data: EngineerUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update an existing engineer record. Engineers can update their own profile (email and phone).
    """
    try:
        enforce_write_permission(current_user)
        if is_engineer_user(current_user) and current_user.engineer_id != engineer_id:
            raise HTTPException(
                status_code=http_status.HTTP_403_FORBIDDEN,
                detail="Engineers can only update their own profile record."
            )
        get_engineer_and_verify(db, engineer_id, current_user)
        if engineer_data.level is not None and engineer_data.level not in {"NONE", "PM_TECH", "SENIOR_ENGINEER"}:
            existing_level = db.get(Engineer, engineer_id).level
            if existing_level != engineer_data.level:
                raise HTTPException(
                    status_code=http_status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail="Competency level must be NONE, PM_TECH, or SENIOR_ENGINEER",
                )
        if "primary_site_id" in engineer_data.model_fields_set:
            existing = db.get(Engineer, engineer_id)
            validate_primary_site_change(
                db,
                current_user,
                existing.company_id if existing else current_user.company_id,
                existing.primary_site_id if existing else None,
                engineer_data.primary_site_id,
            )
        if engineer_data.company_id:
            enforce_company_isolation(current_user, engineer_data.company_id)
        updated = engineer_service.update_engineer(db, engineer_id, engineer_data, current_user_id=current_user.user_id)
        if engineer_data.email:
            linked_user = db.query(User).filter(User.engineer_id == engineer_id).first()
            if linked_user:
                linked_user.email = engineer_data.email
                db.commit()
        return updated
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error updating engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error"
        )

@router.delete("/{engineer_id}")
def delete_existing_engineer(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Delete an engineer record and all associated child records.
    Requires Main Admin or Manager role. Ops Executive receives HTTP 403.
    """
    enforce_write_permission(current_user)
    enforce_delete_permission(current_user)
    eng = get_engineer_and_verify(db, engineer_id, current_user)

    engineer_service.delete_engineer(db, engineer_id, current_user_id=current_user.user_id)
    return {"message": f"Engineer {eng.engineer_name} and all associated child records deleted successfully."}



@router.get("/{engineer_id}/skills", response_model=List[SkillResponse])
def read_engineer_skills(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve all skill-matrix records associated with one engineer.
    """
    try:
        get_engineer_and_verify(db, engineer_id, current_user)
        return skill_service.get_engineer_skills(db, engineer_id)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error retrieving skills for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve skills from database"
        )

@router.post("/{engineer_id}/skills", response_model=SkillResponse, status_code=http_status.HTTP_201_CREATED)
def create_engineer_skill(
    engineer_id: UUID,
    skill_data: SkillCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new skill record associated with one engineer.
    """
    try:
        enforce_write_permission(current_user)
        get_engineer_and_verify(db, engineer_id, current_user)
        return skill_service.create_skill(db, engineer_id, skill_data)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error creating skill for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create skill in database"
        )

@router.get("/{engineer_id}/schedules", response_model=List[ScheduleResponse])
def read_engineer_schedules(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve all schedule records associated with one engineer.
    """
    try:
        engineer = get_engineer_and_verify(db, engineer_id, current_user)
        scope_cids = [engineer.company_id]
        vishay_cids = get_vishay_company_ids(db, scope_cids)
        return schedule_service.get_engineer_schedules(
            db,
            engineer_id,
            accessible_site_ids=get_accessible_site_ids(db, current_user, "READ", scope_cids),
            vishay_company=engineer.company_id in vishay_cids,
            include_unassigned_vishay=(
                is_main_admin(current_user)
                or is_manager(current_user)
                or is_client(current_user)
                or is_viewer(current_user)
            ),
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error retrieving schedules for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve schedules from database"
        )

@router.post("/{engineer_id}/schedules", response_model=ScheduleResponse, status_code=http_status.HTTP_201_CREATED)
def create_engineer_schedule(
    engineer_id: UUID,
    schedule_data: ScheduleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new schedule record associated with one engineer.
    """
    try:
        enforce_write_permission(current_user)
        engineer = get_engineer_and_verify(db, engineer_id, current_user)
        if is_vishay_company(db, engineer.company_id) and schedule_data.site_id is None:
            raise HTTPException(status_code=http_status.HTTP_400_BAD_REQUEST, detail="A Fab Location is required for Vishay schedules")
        if schedule_data.site_id is not None or schedule_data.wafer_size is not None:
            validate_schedule_site_access(
                db,
                current_user,
                engineer.company_id,
                None,
                schedule_data.site_id,
                schedule_data.wafer_size,
            )
        return schedule_service.create_schedule(db, engineer_id, schedule_data)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error creating schedule for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create schedule in database"
        )

@router.get("/{engineer_id}/visa", response_model=List[VisaResponse])
def read_engineer_visa(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve all visa records associated with one engineer.
    """
    try:
        get_engineer_and_verify(db, engineer_id, current_user)
        return visa_service.get_engineer_visa(db, engineer_id)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error retrieving visa for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve visa details from database"
        )

@router.post("/{engineer_id}/visa", response_model=VisaResponse, status_code=http_status.HTTP_201_CREATED)
def create_engineer_visa(
    engineer_id: UUID,
    visa_data: VisaCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new visa record associated with one engineer.
    """
    try:
        enforce_write_permission(current_user)
        get_engineer_and_verify(db, engineer_id, current_user)
        # Derive owner_id from current_user
        return visa_service.create_visa(db, engineer_id, visa_data, owner_id=current_user.user_id)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error creating visa for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create visa details in database"
        )

@router.get("/{engineer_id}/travel", response_model=List[TravelResponse])
def read_engineer_travel(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve all travel arrangement records associated with one engineer.
    """
    try:
        get_engineer_and_verify(db, engineer_id, current_user)
        return travel_service.get_engineer_travel(db, engineer_id)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error retrieving travel for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve travel arrangements from database"
        )

@router.get("/{engineer_id}/performance", response_model=List[PerformanceResponse])
def read_engineer_performance(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve all performance records associated with one engineer.
    """
    try:
        get_engineer_and_verify(db, engineer_id, current_user)
        return performance_service.get_engineer_performance(db, engineer_id)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error retrieving performance for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve performance details from database"
        )

@router.get("/{engineer_id}/leaves", response_model=List[LeaveResponse])
def read_engineer_leaves(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve all leave records associated with one engineer.
    """
    try:
        get_engineer_and_verify(db, engineer_id, current_user)
        return leave_service.get_engineer_leaves(db, engineer_id)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error retrieving leaves for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve leave details from database"
        )

@router.post("/{engineer_id}/leaves", response_model=LeaveResponse, status_code=http_status.HTTP_201_CREATED)
def create_engineer_leave(
    engineer_id: UUID,
    leave_data: LeaveCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new leave record associated with an engineer.
    """
    try:
        enforce_write_permission(current_user)
        get_engineer_and_verify(db, engineer_id, current_user)
        # Derive owner_id from current_user
        return leave_service.create_leave(db, engineer_id, leave_data, owner_id=current_user.user_id)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error creating leave for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create leave record in database"
        )

@router.get("/{engineer_id}/missed-schedules", response_model=List[MissedScheduleResponse])
def read_engineer_missed_schedules(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve all missed schedule records associated with one engineer.
    """
    try:
        get_engineer_and_verify(db, engineer_id, current_user)
        return missed_schedule_service.get_engineer_missed_schedules(db, engineer_id)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error retrieving missed schedules for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retrieve missed schedule details from database"
        )

@router.get("/{engineer_id}/reports/summary")
def read_engineer_reports_summary(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve isolated KPI reports summary for a specific engineer profile.
    """
    try:
        db_engineer = get_engineer_and_verify(db, engineer_id, current_user)
        from app.routers.engineer_me import generate_engineer_report_summary
        return generate_engineer_report_summary(db, db_engineer)
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Error generating reports summary for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate engineer reports summary"
        )

from fastapi import UploadFile, File
import os
import re
from app.services.sharepoint_service import sharepoint_service, SharePointServiceError
from app.services.audit_service import log_audit

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
ALLOWED_MIME_TYPES = {"image/jpeg", "image/jpg", "image/png", "image/webp"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB limit

@router.post("/{engineer_id}/photo", response_model=EngineerResponse)
async def upload_engineer_photo(
    engineer_id: UUID,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Upload engineer photo to SharePoint via Microsoft Graph API and update database record.
    Enforces company tenant isolation and permission checks.
    """
    enforce_write_permission(current_user)
    if is_engineer_user(current_user) and current_user.engineer_id != engineer_id:
        raise HTTPException(
            status_code=http_status.HTTP_403_FORBIDDEN,
            detail="Engineers can only upload photo for their own profile record."
        )

    db_engineer = get_engineer_and_verify(db, engineer_id, current_user)

    # 1. Validate file extension & mime type
    filename = file.filename or "photo.jpg"
    ext = os.path.splitext(filename)[1].lower()
    if not ext or ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=http_status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported image file format '{ext}'. Allowed formats: JPG, PNG, WEBP."
        )

    content_type = file.content_type or ""
    if content_type and content_type.lower() not in ALLOWED_MIME_TYPES:
        raise HTTPException(
            status_code=http_status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported image MIME type '{content_type}'. Allowed types: image/jpeg, image/png, image/webp."
        )

    # 2. Read file content & validate size limit
    contents = await file.read()
    if not contents:
        raise HTTPException(
            status_code=http_status.HTTP_400_BAD_REQUEST,
            detail="Uploaded image file is empty."
        )
    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=http_status.HTTP_400_BAD_REQUEST,
            detail=f"Image file size ({round(len(contents)/(1024*1024), 2)}MB) exceeds maximum limit of 5MB."
        )

    # 3. Generate safe deterministic filename: {orbit_id}.{extension}
    clean_orbit = re.sub(r'[/\\?%*:|"<> ]', '_', db_engineer.orbit_id or str(engineer_id))
    safe_filename = f"{clean_orbit}{ext}"

    # 4. Upload file to SharePoint via Microsoft Graph API
    try:
        mime = content_type if content_type.lower() in ALLOWED_MIME_TYPES else "image/jpeg"
        sp_result = sharepoint_service.upload_photo(safe_filename, contents, mime)
    except SharePointServiceError as err:
        logger.error("SharePoint photo upload error for engineer %s: %s", str(engineer_id), err.message)
        raise HTTPException(
            status_code=err.status_code,
            detail=err.message
        )
    except Exception as e:
        logger.error("Unexpected error uploading photo to SharePoint for engineer %s: %s", str(engineer_id), str(e), exc_info=True)
        raise HTTPException(
            status_code=http_status.HTTP_502_BAD_GATEWAY,
            detail=f"Failed to upload photo to SharePoint repository: {str(e)}"
        )

    # 5. On SharePoint upload success, update PostgreSQL engineer photo URL
    photo_url = sp_result.get("web_url") or f"/api/engineers/{engineer_id}/photo"
    db_engineer.avatar_url = photo_url

    # 6. Audit Logging
    log_audit(
        db=db,
        user_id=current_user.user_id,
        company_id=db_engineer.company_id,
        action="ENGINEER_PHOTO_UPDATED",
        entity_type="Engineer",
        entity_id=db_engineer.engineer_id,
        description=f"Engineer photo updated for {db_engineer.engineer_name} ({db_engineer.orbit_id}) in SharePoint",
        new_values={
            "avatar_url": photo_url,
            "sharepoint_web_url": sp_result.get("web_url"),
            "sharepoint_item_id": sp_result.get("item_id")
        }
    )

    db.commit()
    db.refresh(db_engineer)

    return EngineerResponse.model_validate(db_engineer)


@router.get("/{engineer_id}/photo")
def get_engineer_photo(
    engineer_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Retrieve or proxy engineer photo image.
    """
    db_engineer = get_engineer_and_verify(db, engineer_id, current_user)
    if not db_engineer.avatar_url:
        raise HTTPException(
            status_code=http_status.HTTP_404_NOT_FOUND,
            detail="No profile photo found for this engineer."
        )

    if db_engineer.avatar_url.startswith("http://") or db_engineer.avatar_url.startswith("https://"):
        from fastapi.responses import RedirectResponse
        return RedirectResponse(url=db_engineer.avatar_url, status_code=307)

    raise HTTPException(
        status_code=http_status.HTTP_404_NOT_FOUND,
        detail="Engineer photo image is not stored locally."
    )

@router.post("/{engineer_id}/training-complete")
def complete_engineer_training(
    engineer_id: UUID,
    skill_id: Optional[UUID] = Query(None, description="Optional Skill UUID to mark ready for primary role"),
    schedule_id: Optional[UUID] = Query(None, description="Optional training Schedule UUID to mark completed"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Mark an engineer's training complete and update their readiness record:
      - Sets Skill.ready_for_primary_role = True
      - Transitions Engineer.status from 'Training' -> 'Active' (Available for deployment)
      - Marks training schedule 'Completed'
      - Records audit trail event
    """
    enforce_write_permission(current_user)
    get_engineer_and_verify(db, engineer_id, current_user)
    return readiness_service.complete_engineer_training_workflow(
        db=db,
        engineer_id=engineer_id,
        skill_id=skill_id,
        schedule_id=schedule_id,
        user_id=current_user.user_id
    )


