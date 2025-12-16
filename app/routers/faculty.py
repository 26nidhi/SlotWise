from fastapi import APIRouter, HTTPException
from app.schemas.faculty import FacultyCreate, FacultyResponse
from app.services.faculty_service import FacultyService

router = APIRouter(prefix="/faculty", tags=["Faculty"])

faculty_service = FacultyService()


@router.post("/", response_model=FacultyResponse)
def create_faculty(payload: FacultyCreate):
    faculty = faculty_service.create_faculty(
        name=payload.name,
        department=payload.department,
        max_subjects_allowed=payload.max_subjects_allowed
    )
    return faculty.__dict__


@router.get("/", response_model=list[FacultyResponse])
def list_faculty():
    return [f.__dict__ for f in faculty_service.list_faculty()]


@router.post("/{faculty_id}/assign-subject")
def assign_subject(faculty_id: str, subject: str):
    try:
        faculty = faculty_service.assign_subject(faculty_id, subject)
        return {
            "message": "Subject assigned successfully",
            "faculty": faculty.__dict__
        }
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
