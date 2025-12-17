from uuid import UUID, uuid4


class TimetableEntry:
    """
    Represents one scheduled class.
    """

    def __init__(
        self,
        course_id: UUID,
        faculty_id: UUID,
        room_id: UUID,
        time_slot_id: UUID
    ):
        self.id: UUID = uuid4()
        self.course_id = course_id
        self.faculty_id = faculty_id
        self.room_id = room_id
        self.time_slot_id = time_slot_id
