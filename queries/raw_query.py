import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session

engine = create_engine("sqlite:///sample.db", future=True)

with Session(engine) as session:
    print("Executing raw SQL to get students whose name starts with 'M'...\n")

    result = session.execute(
        text("SELECT * FROM students WHERE name LIKE :pattern"),
        {"pattern": "M%"}
    )

    for row in result.mappings():
        print(row)
