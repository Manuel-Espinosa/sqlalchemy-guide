import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models.student_course import Student

engine = create_engine("sqlite:///sample.db", future=True)

with Session(engine) as session:
    print("\nStudents whose name starts with 'J':")
    students = session.query(Student).filter(Student.name.like('J%')).all()
    for s in students:
        print(s.name)

    print("\nStudent named 'Maria' using filter_by:")
    maria = session.query(Student).filter_by(name="Maria").first()
    print(maria.name if maria else "Not found")
