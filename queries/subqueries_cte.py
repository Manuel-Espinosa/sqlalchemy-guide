import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine, func
from sqlalchemy.orm import Session
from models.student_course import Student, Course

engine = create_engine("sqlite:///sample.db", future=True)

with Session(engine) as session:
    print("\nSubquery: Students with more than 1 course")

    subq = (
        session.query(
            Student.id.label("student_id"),
            func.count(Course.id).label("course_count")
        )
        .join(Student.courses)
        .group_by(Student.id)
        .subquery()
    )

    result = (
        session.query(Student)
        .join(subq, Student.id == subq.c.student_id)
        .filter(subq.c.course_count > 1)
        .all()
    )

    for student in result:
        print(student.name)

with Session(engine) as session:
    print("\nCTE: student_course_count")

    student_course_count_cte = (
        session.query(
            Student.id.label("student_id"),
            Student.name.label("student_name"),
            func.count(Course.id).label("course_count")
        )
        .join(Student.courses)
        .group_by(Student.id)
        .cte("student_course_count")
    )

    print("All students and their course count (from CTE):")
    results = session.query(
        student_course_count_cte.c.student_name,
        student_course_count_cte.c.course_count
    ).all()

    for name, count in results:
        print(f"{name}: {count} course(s)")

    print("\nStudents with more than 1 course (using the same CTE):")
    results = session.query(
        student_course_count_cte.c.student_name
    ).filter(
        student_course_count_cte.c.course_count > 1
    ).all()

    for row in results:
        print(row.student_name)