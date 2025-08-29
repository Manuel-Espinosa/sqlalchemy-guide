import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models.student_course import Student
from contextlib import contextmanager

engine = create_engine("sqlite:///sample.db", future=True)

@contextmanager
def transactional_session():
    session = Session(engine)
    try:
        yield session
        session.commit()
        print("Commit successful!")
    except Exception as e:
        print(f"Error occurred: {e}. Rolling back...")
        session.rollback()
        raise
    finally:
        session.close()
        print("Session closed.")

# Example
if __name__ == "__main__":
    with transactional_session() as session:
        print("Adding student inside context manager...")
        session.add(Student(name="Gabriel"))
