from fastapi import APIRouter
from app.schemas.room import RoomCreate, RoomResponse, RoomType
from app.services.room_service import RoomService

router = APIRouter(prefix="/rooms", tags=["Rooms"])

room_service = RoomService()


@router.post("/", response_model=RoomResponse)
def create_room(payload: RoomCreate):
    room = room_service.create_room(
        name=payload.name,
        capacity=payload.capacity,
        room_type=payload.room_type
    )
    return room.__dict__


@router.get("/", response_model=list[RoomResponse])
def list_rooms():
    return [room.__dict__ for room in room_service.list_rooms()]


@router.get("/search", response_model=list[RoomResponse])
def find_rooms(
    student_count: int,
    room_type: RoomType
):
    rooms = room_service.find_suitable_rooms(
        student_count=student_count,
        room_type=room_type
    )
    return [room.__dict__ for room in rooms]
