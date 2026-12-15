from datetime import date, datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, model_validator
from typing import List, Self, Literal

ShiftType = Literal["GENERAL_SHIFT", "BACKEND_DAY_SHIFT", "BACKEND_NIGHT_SHIFT"]

class ScheduleCreate(BaseModel):
    support_type: str
    country: str
    fab_city: str | None = None
    fab_site: str | None = None
    site_id: UUID | None = None
    wafer_size: int | None = None
    shift_type: ShiftType = "GENERAL_SHIFT"
    start_date: date
    end_date: date | None = None
    travel_insurance_end_date: date | None = None
    schedule_status: str | None = "Upcoming"
    remarks: str | None = None
    comment_adressal: bool | None = None
    owner_id: UUID | None = None
    senior_engineer_id: UUID | None = None

    @model_validator(mode="after")
    def validate_dates(self) -> Self:
        if self.start_date is not None and self.end_date is not None:
            if self.end_date < self.start_date:
                raise ValueError("end_date should not be earlier than start_date")
        return self

class ScheduleUpdate(BaseModel):
    support_type: str | None = None
    country: str | None = None
    fab_city: str | None = None
    fab_site: str | None = None
    site_id: UUID | None = None
    wafer_size: int | None = None
    shift_type: ShiftType | None = None
    start_date: date | None = None
    end_date: date | None = None
    travel_insurance_end_date: date | None = None
    schedule_status: str | None = None
    remarks: str | None = None
    comment_adressal: bool | None = None
    comment_status: str | None = None
    owner_id: UUID | None = None
    site_id: UUID | None = None
    wafer_size: int | None = None
    senior_engineer_id: UUID | None = None

    @model_validator(mode="after")
    def validate_dates(self) -> Self:
        if self.start_date is not None and self.end_date is not None:
            if self.end_date < self.start_date:
                raise ValueError("end_date should not be earlier than start_date")
        return self

class ScheduleCommentUpdate(BaseModel):
    remarks: str

class ScheduleCommentStatusUpdate(BaseModel):
    comment_status: str | None = None
    comment_adressal: bool | None = None

class ScheduleMarkAddressedResponse(BaseModel):
    success: bool = True
    message: str = "Comment marked as addressed successfully"
    schedule_id: UUID
    comment_adressal: bool | None = True

class AssignedEngineerSummary(BaseModel):
    engineer_id: UUID
    engineer_name: str
    orbit_id: str | None = None
    level: str | None = None

class ScheduleResponse(BaseModel):
    schedule_id: UUID
    engineer_id: UUID
    senior_engineer_id: UUID | None = None
    senior_engineer_name: str | None = None
    senior_engineer_orbit_id: str | None = None
    senior_engineer_goes_by: str | None = None
    assigned_engineers: List[AssignedEngineerSummary] | None = None
    engineer_name: str | None = None
    orbit_id: str | None = None
    owner_id: UUID | None = None
    site_id: UUID | None = None
    wafer_size: int | None = None
    shift_type: ShiftType = "GENERAL_SHIFT"
    support_type: str
    country: str
    fab_city: str | None = None
    fab_site: str | None = None
    start_date: date
    end_date: date | None = None
    travel_insurance_end_date: date | None = None
    schedule_status: str | None = None
    remarks: str | None = None
    comment_status: str | None = None
    comment_adressal: bool | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None

    model_config = ConfigDict(from_attributes=True)

ScheduleResponse.model_rebuild()


