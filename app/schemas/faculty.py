from pydantic import BaseModel, Field
from typing import List
from uuid import UUID


class FacultyCreate(BaseModel):
    name: str = Field(..., min_length=2)
    department: str
    max_subjects_allowed: int = Field(..., gt=0)


class FacultyResponse(BaseModel):
    id: UUID
    name: str
    department: str
    max_subjects_allowed: int
    subjects: List[str]
