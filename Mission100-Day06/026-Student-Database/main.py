from pathlib import Path
import sqlite3

BASE = Path(__file__).resolve().parent

def create_db():
    db = sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript((BASE / "setup.sql").read_text(encoding="utf-8"))
    return db

def report(db):
    return db.execute((BASE / "report.sql").read_text(encoding="utf-8")).fetchall()

if __name__ == "__main__":
    db = create_db()
    try:
        for row in report(db):
            print(*row, sep=" | ")
    finally:
        db.close()
