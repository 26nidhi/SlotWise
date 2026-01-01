from typing import List
from app.models.timetable import TimetableEntry
from app.models.course import Course
from app.models.room import Room
from app.schemas.clash import ClashResponse
from app.schemas.room import RoomType


class ClashService:
    """
    Detects all types of scheduling clashes.
    """

    def detect_clashes(
        self,
        existing_entries: List[TimetableEntry],
        new_course: Course,
        room: Room,
        time_slot_id
    ) -> List[ClashResponse]:

        clashes: List[ClashResponse] = []

        # 1️⃣ Room & Faculty time clashes
        for entry in existing_entries:
            if entry.time_slot_id == time_slot_id:
                if entry.room_id == room.id:
                    clashes.append(
                        ClashResponse(
                            clash_type="ROOM_CLASH",
                            message="Room already booked for this time slot",
                            room_id=room.id,
                            time_slot_id=time_slot_id
                        )
                    )

                if entry.faculty_id == new_course.faculty_id:
                    clashes.append(
                        ClashResponse(
                            clash_type="FACULTY_CLASH",
                            message="Faculty already assigned in this time slot",
                            faculty_id=new_course.faculty_id,
                            time_slot_id=time_slot_id
                        )
                    )

        # 2️⃣ Capacity clash
        if room.capacity < new_course.student_count:
            clashes.append(
                ClashResponse(
                    clash_type="CAPACITY_CLASH",
                    message="Room capacity is less than student count",
                    room_id=room.id
                )
            )

        # 3️⃣ Room type mismatch
        if room.room_type != new_course.course_type:
            clashes.append(
                ClashResponse(
                    clash_type="ROOM_TYPE_MISMATCH",
                    message="Course type does not match room type",
                    room_id=room.id
                )
            )

        return clashes
