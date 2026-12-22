# 026 Student Database

AI-assisted learning example; independently completed student work nahi hai.

## Problem / analogy
Student ka naam aur marks store karke 60 ya usse zyada marks wale students dhundho. Socho ek School register hai. Database us register ka digital version hai.

## What, why, how
Aaj seekhenge: CREATE, INSERT, SELECT, WHERE, ORDER BY. SQL database ko instruction dene ki language hai. SQLite ek lightweight database engine hai; alag server ki zarurat nahi. Python ka sqlite3 module SQL engine se baat karta hai.

## Setup
Python 3.10+ chahiye. VS Code mein isi project folder ko kholo. Ubuntu WSL Bash: `python3 main.py`; Windows PowerShell: `python main.py`. Koi pip package nahi chahiye. Database memory mein hai, har run fresh sample se start hota hai.

## File tree
```text
main.py
setup.sql
report.sql
test_main.py
expected_output.txt
requirements.txt
.gitignore
README.md
```

## Data aur experiment
`setup.sql` mein fictional sample data hai:
```sql
CREATE TABLE students(id INTEGER PRIMARY KEY, name TEXT NOT NULL, marks INTEGER CHECK(marks BETWEEN 0 AND 100));
INSERT INTO students VALUES (1,'Asha',85),(2,'Ravi',45),(3,'Neha',70);
```
CREATE TABLE register ke columns banata hai. INTEGER number aur TEXT text store karta hai. PRIMARY KEY har row ki unique pehchan hai. INSERT INTO sample rows dalta hai. WHERE sirf matching rows rakhta hai. ORDER BY marks DESC bade marks pehle rakhta hai.

Report query:
```sql
SELECT name, marks FROM students WHERE marks >= 60 ORDER BY marks DESC;
```
SELECT batata hai kaunse columns chahiye; FROM batata hai kis table se data lena hai. Query ko badal kar program dobara run karo aur output compare karo.

## Python code kaise padhein
1. `Path(__file__).resolve().parent` current script ka folder dhundhta hai, taki SQL files sahi jagah se milen.
2. `sqlite3.connect(":memory:")` temporary database kholta hai.
3. `PRAGMA foreign_keys = ON` foreign key rules enforce karta hai.
4. `executescript()` setup file ke multiple SQL statements chalata hai.
5. `execute()` report query chalata hai aur `fetchall()` saari result rows list mein deta hai.
6. `if __name__ == "__main__"` demo sirf direct run par chalata hai. `print(*row, sep=" | ")` columns ko separator ke saath dikhata hai. `finally` connection close karta hai.

## Expected output
```text
Asha | 85
Neha | 70
```

## Common errors
- `no such table`: setup pehle run karo.
- `IntegrityError`: duplicate ID ya constraint violation check karo.
- `SyntaxError` / `OperationalError`: SQL spelling, comma aur quotes check karo.
- `python not found`: Python install karo ya Ubuntu mein python3 use karo.

## Tests
Ubuntu: `python3 -m unittest -v`; Windows: `python -m unittest -v`. Test expected report ko actual report se compare karta hai. Negative test database constraint ya rollback verify karta hai.

## Beginner to advanced
Basic: sample rows manually padho. Intermediate: Marks ka filter 75 karo. Advanced (not implemented): Class aur subject ki alag tables banao. File-based database aur parameterized user input add karo.

## Interview questions
- SQL aur SQLite mein difference? SQL language hai, SQLite database engine.
- Primary key kyun? Har row ki unique identity ke liye.
- Is project mein CREATE, INSERT, SELECT, WHERE, ORDER BY ka use kyun hua? WHERE sirf matching rows rakhta hai. ORDER BY marks DESC bade marks pehle rakhta hai.
- In-memory DB band hone par kya hota hai? Data chala jata hai.

## Independent rebuild
Blank folder mein pehle schema banao, teen sample rows insert karo, report query likho, phir Python se run karo. Marks ka filter 75 karo. Expected output khud calculate karo aur test likho. Bina original code dekhe explain karo.
