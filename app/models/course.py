from uuid import UUID, uuid4
from app.schemas.room import RoomType


class Course:
    """
    Core Course domain model.
    """

    def __init__(
        self,
        name: str,
        course_type: RoomType,
        student_count: int,
        faculty_id: UUID
    ):
        self.id: UUID = uuid4()
        self.name = name
        self.course_type = course_type
        self.student_count = student_count
        self.faculty_id = faculty_id
