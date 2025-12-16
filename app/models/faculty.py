from typing import List
from uuid import UUID, uuid4


class Faculty:
    """
    Core Faculty domain model.
    This is NOT a DB model yet.
    """

    def __init__(
        self,
        name: str,
        department: str,
        max_subjects_allowed: int,
        subjects: List[str] | None = None
    ):
        self.id: UUID = uuid4()
        self.name = name
        self.department = department
        self.max_subjects_allowed = max_subjects_allowed
        self.subjects = subjects or []

    def can_take_more_subjects(self) -> bool:
        return len(self.subjects) < self.max_subjects_allowed
