import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine, func
from sqlalchemy.orm import Session
from models.student_course import Student, Course

engine = create_engine("sqlite:///sample.db", future=True)

with Session(engine) as session:
    print("\nNumber of courses per student (only those with >1):")
    result = (
        session.query(Student.name, func.count(Course.id).label("course_count"))
        .join(Student.courses)
        .group_by(Student.id)
        .having(func.count(Course.id) > 1)
        .all()
    )

    for name, count in result:
        print(f"{name} is enrolled in {count} courses")
