from typing import Dict, List
from uuid import UUID

from app.models.time_slot import TimeSlot


class TimeSlotService:
    """
    Manages academic time slots (day + period).
    """

    def __init__(self):
        self._slot_store: Dict[str, TimeSlot] = {}

    def create_slot(self, day: str, period: int) -> TimeSlot:
        slot = TimeSlot(day=day, period=period)
        self._slot_store[str(slot.id)] = slot
        return slot

    def list_slots(self) -> List[TimeSlot]:
        return list(self._slot_store.values())

    def get_slot(self, slot_id: UUID) -> TimeSlot | None:
        return self._slot_store.get(str(slot_id))
