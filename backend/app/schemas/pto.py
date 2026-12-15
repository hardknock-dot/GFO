from datetime import date
from uuid import UUID
from pydantic import BaseModel


class PTOResponse(BaseModel):
    pto_id: UUID
    schedule_id: UUID
    engineer_id: UUID
    engineer_name: str
    employee_id: str | None = None
    company_id: UUID
    company_name: str | None = None
    site_id: UUID | None = None
    site_code: str | None = None
    site_name: str | None = None
    deployment_end_date: date
    pto_start_date: date
    pto_completion_date: date
    remaining_days: int
    status: str
    alert: str | None = None
