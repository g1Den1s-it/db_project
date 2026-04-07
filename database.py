from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from tinydb import TinyDB


class Base(DeclarativeBase):
    pass


SQLALCHEMY_DATABASE_URL = "sqlite:///./education.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

nosql_db = TinyDB('learning_meterials.json')

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

