from typing import Optional, Literal
from pydantic import BaseModel, ConfigDict

class OperationalAlert(BaseModel):
    id: str
    type: str  # 'schedule' | 'leave' | 'visa' | 'travel' | 'performance' | 'skills' | 'missed_schedule' | 'tier_progression'
    severity: str  # 'info' | 'warning' | 'critical'
    priority: Literal["P1", "P2", "P3", "P4"] = "P3"  # P1 Critical, P2 High, P3 Medium, P4 Routine
    alert_class: Literal["exception", "reminder", "validation"] = "validation"  # 'exception', 'reminder', 'validation'
    title: str
    message: str
    engineer_id: Optional[str] = None
    schedule_id: Optional[str] = None
    company_id: Optional[str] = None
    company_name: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)
