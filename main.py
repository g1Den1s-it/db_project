import uvicorn
from fastapi import FastAPI
from database import Base, engine

from course.router import router as course_router
from user.router import router as user_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user_router)
app.include_router(course_router)

@app.get("/")
def read_root():
    return {"message": "API is running. Database initialized."}


if __name__ == "__main__":
    uvicorn.run(app, port=8000, host="0.0.0.0")

