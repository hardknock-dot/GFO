from datetime import date, datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field, model_validator
from typing import Self

class SkillCreate(BaseModel):
    country: str | None = None
    fab: str | None = None
    wafer_size: str | None = None
    tool_type: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    number_of_tools: int | None = Field(None, ge=0)
    role: str | None = None
    previous_process_startup: bool | None = None
    previous_cm_pm: bool | None = None
    ready_for_primary_role: bool | None = None
    comments: str | None = None
    # Vishay skill-matrix fields. These are used only for Vishay engineers.
    equipment_manufacturer: str | None = None
    model: str | None = None
    process: str | None = None
    chamber: str | None = None
    years_experience: float | None = None
    last_time_on_tool: date | None = None
    skill_level: str | None = None
    preventive_maintenance: bool | None = None
    corrective_maintenance: bool | None = None
    process_startup: bool | None = None
    installation_experience: bool | None = None
    decommission_experience: bool | None = None
    vendor_trained: bool | None = None
    most_relevant_position: str | None = None
    certification_level: str | None = None

    @model_validator(mode="after")
    def validate_dates(self) -> Self:
        if self.start_date is not None and self.end_date is not None:
            if self.end_date < self.start_date:
                raise ValueError("end_date should not be earlier than start_date")
        return self

class SkillUpdate(BaseModel):
    country: str | None = None
    fab: str | None = None
    wafer_size: str | None = None
    tool_type: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    number_of_tools: int | None = Field(None, ge=0)
    role: str | None = None
    previous_process_startup: bool | None = None
    previous_cm_pm: bool | None = None
    ready_for_primary_role: bool | None = None
    comments: str | None = None
    equipment_manufacturer: str | None = None
    model: str | None = None
    process: str | None = None
    chamber: str | None = None
    years_experience: float | None = None
    last_time_on_tool: date | None = None
    skill_level: str | None = None
    preventive_maintenance: bool | None = None
    corrective_maintenance: bool | None = None
    process_startup: bool | None = None
    installation_experience: bool | None = None
    decommission_experience: bool | None = None
    vendor_trained: bool | None = None
    most_relevant_position: str | None = None
    certification_level: str | None = None

    @model_validator(mode="after")
    def validate_dates(self) -> Self:
        if self.start_date is not None and self.end_date is not None:
            if self.end_date < self.start_date:
                raise ValueError("end_date should not be earlier than start_date")
        return self

class SkillResponse(BaseModel):
    skill_id: UUID
    engineer_id: UUID
    country: str | None = None
    fab: str | None = None
    wafer_size: str | None = None
    tool_type: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    number_of_tools: int | None = None
    role: str | None = None
    previous_process_startup: bool | None = None
    previous_cm_pm: bool | None = None
    ready_for_primary_role: bool | None = None
    comments: str | None = None
    created_at: datetime | None = None
    updated_at: datetime | None = None
    skill_matrix_id: UUID | None = None
    company_id: UUID | None = None
    created_by: UUID | None = None
    updated_by: UUID | None = None
    equipment_manufacturer: str | None = None
    model: str | None = None
    process: str | None = None
    chamber: str | None = None
    years_experience: float | None = None
    last_time_on_tool: date | None = None
    skill_level: str | None = None
    preventive_maintenance: bool | None = None
    corrective_maintenance: bool | None = None
    installation_experience: bool | None = None
    decommission_experience: bool | None = None
    vendor_trained: bool | None = None
    most_relevant_position: str | None = None
    certification_level: str | None = None

    model_config = ConfigDict(from_attributes=True)
