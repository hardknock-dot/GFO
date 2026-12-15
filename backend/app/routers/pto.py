import logging
from typing import Optional, List
from uuid import UUID
from fastapi import APIRouter, Depends, Query, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.schemas.pto import PTOResponse
from app.services import pto_service
from app.services.auth_service import (
    get_current_user,
    enforce_company_isolation,
    get_authorized_vishay_site_ids,
    get_vishay_company_ids,
)

logger = logging.getLogger(__name__)
router = APIRouter(prefix='/pto', tags=['pto'], dependencies=[Depends(get_current_user)])


@router.get('', response_model=List[PTOResponse])
def read_derived_pto(
    company_id: Optional[UUID] = Query(None),
    site_id: Optional[UUID] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    try:
        target_cids = [company_id] if company_id else None
        validated_cids = enforce_company_isolation(db, current_user, target_cids)
        scope_cids = validated_cids if isinstance(validated_cids, list) else ([validated_cids] if validated_cids else None)
        site_ids = get_authorized_vishay_site_ids(db, current_user, scope_cids)
        if site_id is not None and site_id not in site_ids:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail='Site is outside your authorized scope')
        if site_id is not None:
            site_ids = [site_id]
        return pto_service.get_derived_pto(
            db,
            company_id=validated_cids,
            site_ids=site_ids,
            vishay_company_ids=get_vishay_company_ids(db, scope_cids),
        )
    except HTTPException:
        raise
    except Exception:
        logger.exception('Error deriving post-deployment PTO records')
        raise HTTPException(status_code=500, detail='Failed to retrieve PTO records')
