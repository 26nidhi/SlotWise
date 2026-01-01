from fastapi import APIRouter
from uuid import UUID
from app.services.clash_service import ClashService
from app.services.timetable_service import TimetableService
from app.services.course_service import course_service
from app.services.room_service import room_service

router = APIRouter(prefix="/clashes", tags=["Clashes"])

clash_service = ClashService()
timetable_service = TimetableService()


@router.get("/")
def detect_clashes(
    course_id: UUID,
    room_id: UUID,
    time_slot_id: UUID
):
    course = course_service._course_store.get(str(course_id))
    room = room_service._room_store.get(str(room_id))

    clashes = clash_service.detect_clashes(
        existing_entries=timetable_service.list_timetable(),
        new_course=course,
        room=room,
        time_slot_id=time_slot_id
    )

    return clashes
