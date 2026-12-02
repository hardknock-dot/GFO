from datetime import datetime
from typing import Optional, Literal
from uuid import UUID
from pydantic import BaseModel, ConfigDict, model_validator

class ReviewTaskBase(BaseModel):
    task_type: str
    title: str
    description: Optional[str] = None
    current_tier: Optional[str] = None
    proposed_tier: Optional[str] = None
    target_tier: Optional[str] = None
    eligibility_details: Optional[str] = None

class ReviewTaskCreate(ReviewTaskBase):
    company_id: UUID
    engineer_id: UUID

class ReviewTaskReview(BaseModel):
    action: Literal["APPROVE", "REJECT", "DEFER"]
    review_notes: Optional[str] = None

class ReviewTaskResponse(ReviewTaskBase):
    task_id: Optional[UUID] = None
    id: Optional[UUID] = None
    company_id: UUID
    engineer_id: UUID
    engineer_name: Optional[str] = None
    orbit_id: Optional[str] = None
    status: str
    reviewed_by: Optional[UUID] = None
    reviewer_name: Optional[str] = None
    review_notes: Optional[str] = None
    reviewed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

    @model_validator(mode="after")
    def resolve_and_populate_aliases(self) -> "ReviewTaskResponse":
        """
        Enforce canonical field consistency and maintain backward compatibility:
        - Canonical identifier: 'task_id' (mirrored to alias 'id')
        - Canonical tier target: 'proposed_tier' (mirrored to alias 'target_tier')
        Raises ValueError if conflicting explicit values are provided.
        """
        # 1. Resolve task_id and id
        if self.task_id is not None and self.id is not None:
            if self.task_id != self.id:
                raise ValueError(
                    f"Conflicting values provided for canonical 'task_id' ({self.task_id}) and alias 'id' ({self.id})"
                )
        elif self.task_id is not None:
            self.id = self.task_id
        elif self.id is not None:
            self.task_id = self.id
        else:
            raise ValueError("ReviewTaskResponse requires either 'task_id' or 'id'")

        # 2. Resolve proposed_tier and target_tier
        if self.proposed_tier is not None and self.target_tier is not None:
            if self.proposed_tier != self.target_tier:
                raise ValueError(
                    f"Conflicting values provided for canonical 'proposed_tier' ('{self.proposed_tier}') and alias 'target_tier' ('{self.target_tier}')"
                )
        elif self.proposed_tier is not None:
            self.target_tier = self.proposed_tier
        elif self.target_tier is not None:
            self.proposed_tier = self.target_tier

        return self
