from fastapi import APIRouter, HTTPException
from app.schemas.course import CourseCreate, CourseResponse
from app.services.course_service import CourseService
from app.routers.faculty import faculty_service

router = APIRouter(prefix="/courses", tags=["Courses"])

course_service = CourseService(faculty_service)


@router.post("/", response_model=CourseResponse)
def create_course(payload: CourseCreate):
    try:
        course = course_service.create_course(
            name=payload.name,
            course_type=payload.course_type,
            student_count=payload.student_count,
            faculty_id=payload.faculty_id
        )
        return course.__dict__
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@router.get("/", response_model=list[CourseResponse])
def list_courses():
    return [course.__dict__ for course in course_service.list_courses()]
