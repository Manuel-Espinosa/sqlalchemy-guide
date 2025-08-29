import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models.student_course import Student

engine = create_engine("sqlite:///sample.db", future=True)

session = Session(engine)

try:
    print("Adding a new student manually...")
    new_student = Student(name="Valentina")
    session.add(new_student)

    # Force an error to test rollback (uncomment to test)
    # raise ValueError("Simulated failure")

    session.commit()
    print("Commit successful!")

except Exception as e:
    print(f"Error occurred: {e}. Rolling back...")
    session.rollback()
    raise

finally:
    session.close()
    print("Session closed.")
