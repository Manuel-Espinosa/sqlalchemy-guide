from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models.student_course import Student

engine = create_engine("sqlite:///sample.db", future=True)

with Session(engine) as session:
    student = session.query(Student).filter_by(name="Eva Maria").first()
    if student:
        session.delete(student)
        session.commit()
