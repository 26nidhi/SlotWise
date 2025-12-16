from typing import Dict, List
from app.models.room import Room
from app.schemas.room import RoomType

from uuid import UUID
class RoomService:
    """
    Handles room-related business logic.
    """

    def __init__(self):
        self._room_store: Dict[str, Room] = {}

    def create_room(
        self,
        name: str,
        capacity: int,
        room_type: RoomType
    ) -> Room:
        room = Room(
            name=name,
            capacity=capacity,
            room_type=room_type
        )
        self._room_store[str(room.id)] = room
        return room

    def list_rooms(self) -> List[Room]:
        return list(self._room_store.values())

    def get_rooms_by_type(self, room_type: RoomType) -> List[Room]:
        return [
            room for room in self._room_store.values()
            if room.room_type == room_type
        ]

    def find_suitable_rooms(
        self,
        student_count: int,
        room_type: RoomType
    ) -> List[Room]:
        """
        Returns rooms that match type and capacity constraints.
        """
        return [
            room for room in self._room_store.values()
            if room.room_type == room_type
            and room.can_accommodate(student_count)
        ]


def get_room(self, room_id: UUID):
    return self._room_store.get(str(room_id))
