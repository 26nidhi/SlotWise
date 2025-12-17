from uuid import UUID, uuid4


class TimeSlot:
    """
    Represents a day + period combination.
    Example: Monday, Period 1
    """

    def __init__(self, day: str, period: int):
        self.id: UUID = uuid4()
        self.day = day
        self.period = period
