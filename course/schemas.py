from pydantic import BaseModel, ConfigDict
from typing import List, Dict, Any

class CourseBase(BaseModel):
    title: str
    price: int

class CourseResponse(CourseBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class CourseMaterial(BaseModel):
    course_id: int
    modules: List[Dict[str, Any]]

