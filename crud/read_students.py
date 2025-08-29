from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models.student_course import Student

engine = create_engine("sqlite:///sample.db", future=True)

with Session(engine) as session:
    students = session.query(Student).all()
    for student in students:
        print(f"{student.name}")
