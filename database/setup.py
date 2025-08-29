from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models.base import Base
from models.student_course import Student, Course

engine = create_engine("sqlite:///sample.db", echo=True, future=True)

def setup():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        math = Course(title="Math")
        history = Course(title="History")
        physics = Course(title="Physics")

        john = Student(name="John", courses=[math, physics])
        maria = Student(name="Maria", courses=[math, history])
        lucas = Student(name="Lucas", courses=[history])

        session.add_all([john, maria, lucas])
        session.commit()

if __name__ == "__main__":
    setup()
