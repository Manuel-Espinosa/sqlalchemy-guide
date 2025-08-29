import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, joinedload
from models.student_course import Student

engine = create_engine("sqlite:///sample.db", echo=True, future=True)

print("Fetching all students with their courses (1 JOIN query)...\n")
with Session(engine) as session:
    students = session.query(Student).options(joinedload(Student.courses)).all()  # 1 JOIN query
    for student in students:
        print(f"{student.name}: {[course.title for course in student.courses]}")
