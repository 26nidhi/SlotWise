from fastapi import APIRouter, HTTPException
from uuid import UUID

from app.schemas.timetable import TimetableEntryResponse
from app.services.timetable_service import TimetableService
from app.services.optimization_service import OptimizationService
from app.services.course_service import course_service
from app.services.room_service import room_service
from app.services.time_slot_service import time_slot_service

router = APIRouter(prefix="/timetable", tags=["Timetable"])

timetable_service = TimetableService()
optimization_service = OptimizationService()


# --------------------------------------------------
# MANUAL ASSIGNMENT (ADMIN CONTROL)
# --------------------------------------------------
@router.post("/assign", response_model=TimetableEntryResponse)
def assign_class(
    course_id: UUID,
    room_id: UUID,
    time_slot_id: UUID
):
    course = course_service.get_course(course_id)
    room = room_service.get_room(room_id)

    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    try:
        entry = timetable_service.assign_class(
            course=course,
            room=room,
            time_slot_id=time_slot_id
        )
        return entry.__dict__

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


# --------------------------------------------------
# VIEW CURRENT TIMETABLE
# --------------------------------------------------
@router.get("/", response_model=list[TimetableEntryResponse])
def get_timetable():
    return [entry.__dict__ for entry in timetable_service.list_timetable()]


# --------------------------------------------------
# AUTOMATIC TIMETABLE GENERATION (OPTIMIZATION)
# --------------------------------------------------
@router.post("/generate")
def generate_timetable():
    try:
        timetable = optimization_service.generate_timetable(
            courses=course_service.list_courses(),
            rooms=room_service.list_rooms(),
            time_slots=time_slot_service.list_slots()
        )

        return {
            "status": "SUCCESS",
            "entries": timetable
        }

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
