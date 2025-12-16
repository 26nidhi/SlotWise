from pydantic import BaseModel, Field
from uuid import UUID
from enum import Enum


class RoomType(str, Enum):
    LECTURE = "LECTURE"
    LAB = "LAB"


class RoomCreate(BaseModel):
    name: str = Field(..., min_length=2)
    capacity: int = Field(..., gt=0)
    room_type: RoomType


class RoomResponse(BaseModel):
    id: UUID
    name: str
    capacity: int
    room_type: RoomType
