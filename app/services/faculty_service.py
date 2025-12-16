from typing import Dict
from app.models.faculty import Faculty


class FacultyService:
    """
    Handles faculty-related business rules.
    """

    def __init__(self):
        # In-memory store (temporary)
        self._faculty_store: Dict[str, Faculty] = {}

    def create_faculty(
        self,
        name: str,
        department: str,
        max_subjects_allowed: int
    ) -> Faculty:
        faculty = Faculty(
            name=name,
            department=department,
            max_subjects_allowed=max_subjects_allowed
        )
        self._faculty_store[str(faculty.id)] = faculty
        return faculty

    def list_faculty(self) -> list[Faculty]:
        return list(self._faculty_store.values())

    def assign_subject(self, faculty_id: str, subject: str) -> Faculty:
        faculty = self._faculty_store.get(faculty_id)

        if not faculty:
            raise ValueError("Faculty not found")

        if not faculty.can_take_more_subjects():
            raise ValueError(
                f"Faculty already assigned max {faculty.max_subjects_allowed} subjects"
            )

        faculty.subjects.append(subject)
        return faculty
