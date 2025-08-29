from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models.student_course import Student, Course

engine = create_engine("sqlite:///sample.db", future=True)

with Session(engine) as session:
    course = session.query(Course).filter_by(title="Math").first()
    new_student = Student(name="Eva", courses=[course])
    session.add(new_student)
    session.commit()
