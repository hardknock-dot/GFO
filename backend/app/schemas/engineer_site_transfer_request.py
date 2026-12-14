from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class EngineerSiteTransferRequestCreate(BaseModel):
    engineer_id: UUID
    destination_site_id: UUID
    requested_effective_date: date


class EngineerSiteTransferRequestReview(BaseModel):
    decision_remarks: str | None = None


class EngineerSiteTransferRequestResponse(BaseModel):
    transfer_request_id: UUID
    engineer_id: UUID
    engineer_name: str | None = None
    company_id: UUID
    source_site_id: UUID
    destination_site_id: UUID
    source_site_code: str | None = None
    destination_site_code: str | None = None
    requested_effective_date: date
    requested_by: UUID
    requested_by_name: str | None = None
    requested_at: datetime
    status: str
    decided_by: UUID | None = None
    decided_by_name: str | None = None
    decision_timestamp: datetime | None = None
    decision_remarks: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)
