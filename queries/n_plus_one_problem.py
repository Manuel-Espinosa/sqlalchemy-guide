import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models.student_course import Student

engine = create_engine("sqlite:///sample.db", echo=True, future=True)

print("Fetching all students (1 query)...\n")
with Session(engine) as session:
    students = session.query(Student).all()  # 1 query here
    for student in students:
        print(f"\nAccessing courses for {student.name} (may trigger a query)...")
        # This will trigger one query PER student if not preloaded
        print(f"{student.name}: {[course.title for course in student.courses]}")
