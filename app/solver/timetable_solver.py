from ortools.sat.python import cp_model


class TimetableSolver:
    """
    Constraint-based timetable solver using OR-Tools.
    """

    def __init__(self, courses, rooms, time_slots):
        self.courses = courses
        self.rooms = rooms
        self.time_slots = time_slots
        self.model = cp_model.CpModel()
        self.assignments = {}

    def build_variables(self):
        """
        Decision variable:
        assign[(course, room, time_slot)] = 0/1
        """
        for course in self.courses:
            for room in self.rooms:
                for slot in self.time_slots:
                    key = (course.id, room.id, slot.id)
                    self.assignments[key] = self.model.NewBoolVar(
                        f"assign_c{course.id}_r{room.id}_t{slot.id}"
                    )

    def add_constraints(self):
        # 1️⃣ Each course assigned exactly once
        for course in self.courses:
            self.model.Add(
                sum(
                    self.assignments[(course.id, room.id, slot.id)]
                    for room in self.rooms
                    for slot in self.time_slots
                ) == 1
            )

        # 2️⃣ Room cannot have two courses at same time
        for room in self.rooms:
            for slot in self.time_slots:
                self.model.Add(
                    sum(
                        self.assignments[(course.id, room.id, slot.id)]
                        for course in self.courses
                    ) <= 1
                )

        # 3️⃣ Faculty cannot teach two courses at same time
        for slot in self.time_slots:
            for faculty_id in {c.faculty_id for c in self.courses}:
                self.model.Add(
                    sum(
                        self.assignments[(course.id, room.id, slot.id)]
                        for course in self.courses
                        if course.faculty_id == faculty_id
                        for room in self.rooms
                    ) <= 1
                )

        # 4️⃣ Capacity & room type constraints
        for course in self.courses:
            for room in self.rooms:
                if room.capacity < course.student_count or room.room_type != course.course_type:
                    for slot in self.time_slots:
                        self.model.Add(
                            self.assignments[(course.id, room.id, slot.id)] == 0
                        )

    def solve(self):
        self.build_variables()
        self.add_constraints()

        solver = cp_model.CpSolver()
        status = solver.Solve(self.model)

        if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            raise ValueError("No valid timetable found")

        result = []
        for (course_id, room_id, slot_id), var in self.assignments.items():
            if solver.Value(var) == 1:
                result.append({
                    "course_id": course_id,
                    "room_id": room_id,
                    "time_slot_id": slot_id
                })

        return result
