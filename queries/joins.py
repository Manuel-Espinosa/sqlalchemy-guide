import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models.student_course import Student, Course

engine = create_engine("sqlite:///sample.db", future=True)

with Session(engine) as session:
    print("\nINNER JOIN: Students with at least one course")
    result = session.query(Student, Course).join(Student.courses).all()
    for student, course in result:
        print(f"{student.name} - {course.title}")

    print("\nLEFT OUTER JOIN: All students (with or without courses)")
    result = session.query(Student).outerjoin(Student.courses).all()
    for student in result:
        print(student.name)
