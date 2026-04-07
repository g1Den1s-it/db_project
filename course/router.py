from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from course import schemas, services

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.get("/", response_model=list[schemas.CourseResponse])
def read_courses(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    courses = services.get_courses(db, skip=skip, limit=limit)
    return courses

@router.get("/{course_id}", response_model=schemas.CourseResponse)
def read_course(course_id: int, db: Session = Depends(get_db)):
    course = services.get_course(db, course_id=course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.get("/{course_id}/materials")
def read_course_materials(course_id: int):
    materials = services.get_course_materials(course_id)
    if not materials:
        raise HTTPException(status_code=404, detail="Materials not found in NoSQL")
    return materials

@router.post("/{course_id}/enroll/{user_id}")
def enroll_in_course(course_id: int, user_id: int, db: Session = Depends(get_db)):
    enrollment = services.enroll_student(db, user_id=user_id, course_id=course_id)
    return {"message": "Successfully enrolled", "enrollment_id": enrollment.id}

