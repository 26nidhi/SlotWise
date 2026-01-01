from solver.timetable_solver import TimetableSolver


class OptimizationService:

    def generate_timetable(self, courses, rooms, time_slots):
        solver = TimetableSolver(courses, rooms, time_slots)
        return solver.solve()
