from typing import Dict, List
from uuid import UUID
from app.models.course import Course
from app.services.faculty_service import FacultyService
from app.schemas.room import RoomType


class CourseService:
    """
    Handles course-related business rules.
    """

    def __init__(self, faculty_service: FacultyService):
        self._course_store: Dict[str, Course] = {}
        self._faculty_service = faculty_service

    def create_course(
        self,
        name: str,
        course_type: RoomType,
        student_count: int,
        faculty_id: UUID
    ) -> Course:
        """
        Constraint:
        - Faculty must not exceed max_subjects_allowed
        """
        faculty = self._faculty_service._faculty_store.get(str(faculty_id))

        if not faculty:
            raise ValueError("Faculty not found")

        if not faculty.can_take_more_subjects():
            raise ValueError(
                f"Faculty cannot take more than {faculty.max_subjects_allowed} subjects"
            )

        course = Course(
            name=name,
            course_type=course_type,
            student_count=student_count,
            faculty_id=faculty_id
        )

        # Assign subject to faculty (important constraint)
        faculty.subjects.append(name)

        self._course_store[str(course.id)] = course
        return course

    def list_courses(self) -> List[Course]:
        return list(self._course_store.values())

def get_course(self, course_id: UUID):
    return self._course_store.get(str(course_id))
