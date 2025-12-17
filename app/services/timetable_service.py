from typing import Dict, List
from uuid import UUID
from app.models.timetable import TimetableEntry
from app.services.clash_service import ClashService
from app.models.course import Course
from app.models.room import Room


class TimetableService:
    """
    Handles timetable assignments.
    """

    def __init__(self):
        self._entries: Dict[str, TimetableEntry] = {}
        self._clash_service = ClashService()

    def assign_class(
        self,
        course: Course,
        room: Room,
        time_slot_id: UUID
    ) -> TimetableEntry:

        clashes = self._clash_service.detect_clashes(
            existing_entries=list(self._entries.values()),
            new_course=course,
            room=room,
            time_slot_id=time_slot_id
        )

        if clashes:
            raise ValueError(clashes)

        entry = TimetableEntry(
            course_id=course.id,
            faculty_id=course.faculty_id,
            room_id=room.id,
            time_slot_id=time_slot_id
        )

        self._entries[str(entry.id)] = entry
        return entry


