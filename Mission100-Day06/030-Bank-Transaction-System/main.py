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

def transfer(db, source, target, amount):
    if type(amount) is not int or amount <= 0 or source == target:
        raise ValueError("Invalid transfer")
    with db:
        debit = db.execute("UPDATE accounts SET balance=balance-? WHERE id=? AND balance>=?", (amount, source, amount))
        if debit.rowcount != 1:
            raise ValueError("Insufficient funds or missing source")
        credit = db.execute("UPDATE accounts SET balance=balance+? WHERE id=?", (amount, target))
        if credit.rowcount != 1:
            raise ValueError("Missing target")

if __name__ == "__main__":
    db = create_db()
    try:
        transfer(db, 1, 2, 200)
        for row in report(db):
            print(*row, sep=" | ")
    finally:
        db.close()
