from pydantic import BaseModel, Field
from uuid import UUID
from app.schemas.room import RoomType


class CourseCreate(BaseModel):
    name: str = Field(..., min_length=2)
    course_type: RoomType
    student_count: int = Field(..., gt=0)
    faculty_id: UUID


class CourseResponse(BaseModel):
    id: UUID
    name: str
    course_type: RoomType
    student_count: int
    faculty_id: UUID
