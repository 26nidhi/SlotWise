from pydantic import BaseModel
from uuid import UUID
from typing import Optional


class ClashResponse(BaseModel):
    clash_type: str
    message: str
    course_id: Optional[UUID] = None
    faculty_id: Optional[UUID] = None
    room_id: Optional[UUID] = None
    time_slot_id: Optional[UUID] = None
