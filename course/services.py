from sqlalchemy.orm import Session
from tinydb import Query
from database import nosql_db
from course.models import Course, Enrollment


def get_course(db: Session, course_id: int):
    return db.query(Course).filter(Course.id == course_id).first()

def get_courses(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Course).offset(skip).limit(limit).all()

def enroll_student(db: Session, user_id: int, course_id: int):
    enrollment = Enrollment(user_id=user_id, course_id=course_id)
    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)
    return enrollment

def get_student_enrollments(db: Session, user_id: int):
    return db.query(Enrollment).filter(Enrollment.user_id == user_id).all()

def add_course_materials(course_id: int, modules: list):
    """Saves unstructured course materials into NoSQL JSON"""
    nosql_db.insert({"course_id": course_id, "modules": modules})
    return {"status": "success"}

def get_course_materials(course_id: int):
    """Retrieves course materials from NoSQL"""
    Material = Query()
    result = nosql_db.search(Material.course_id == course_id)
    return result[0] if result else None

