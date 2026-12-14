from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class CompanySiteResponse(BaseModel):
    site_id: UUID
    company_id: UUID
    site_code: str
    site_name: str
    country: str
    city: str | None = None
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class FabWaferCapabilityResponse(BaseModel):
    capability_id: UUID
    site_id: UUID
    wafer_size_mm: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class UserSiteAccessResponse(BaseModel):
    user_site_access_id: UUID
    user_id: UUID
    site_id: UUID
    access_level: str
    is_active: bool
    granted_by: UUID
    updated_by: UUID | None = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class UserSiteAccessCreate(BaseModel):
    user_id: UUID
    site_id: UUID
    access_level: str = Field(pattern="^(READ|WRITE)$")
    is_active: bool = True


class UserSiteAccessUpdate(BaseModel):
    access_level: str | None = Field(default=None, pattern="^(READ|WRITE)$")
    is_active: bool | None = None


class SiteAccessListItem(BaseModel):
    access_id: UUID
    user_id: UUID
    user_name: str
    user_email: str
    site_id: UUID
    site_code: str
    site_name: str
    access_level: str
    is_active: bool
    granted_by: UUID
    updated_by: UUID | None = None
    created_at: datetime
    updated_at: datetime


class EligibleSiteAccessUser(BaseModel):
    user_id: UUID
    full_name: str
    email: str
    role: str
    company_id: UUID | None = None


class SiteAccessListResponse(BaseModel):
    items: list[SiteAccessListItem]
    page: int
    page_size: int
    total: int
    total_pages: int
