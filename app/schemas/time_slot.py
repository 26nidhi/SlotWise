from pydantic import BaseModel, Field
from uuid import UUID


class TimeSlotCreate(BaseModel):
    day: str = Field(..., min_length=3)
    period: int = Field(..., gt=0)


class TimeSlotResponse(BaseModel):
    id: UUID
    day: str
    period: int
