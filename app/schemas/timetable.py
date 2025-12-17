from pydantic import BaseModel
from uuid import UUID


class TimetableEntryResponse(BaseModel):
    id: UUID
    course_id: UUID
    faculty_id: UUID
    room_id: UUID
    time_slot_id: UUID
