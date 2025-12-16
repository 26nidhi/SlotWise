from uuid import UUID, uuid4


class Room:
    """
    Core Room domain model.
    """

    def __init__(
        self,
        name: str,
        capacity: int,
        room_type: str
    ):
        self.id: UUID = uuid4()
        self.name = name
        self.capacity = capacity
        self.room_type = room_type  # LECTURE or LAB

    def can_accommodate(self, student_count: int) -> bool:
        return self.capacity >= student_count
