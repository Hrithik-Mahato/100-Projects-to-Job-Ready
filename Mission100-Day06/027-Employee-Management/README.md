# 027 Employee Management

AI-assisted learning example; independently completed student work nahi hai.

## Problem / analogy
Employee ki salary update karo aur chhod chuke employee ko delete karo. Socho ek Office staff register hai. Database us register ka digital version hai.

## What, why, how
Aaj seekhenge: UPDATE, DELETE, WHERE. SQL database ko instruction dene ki language hai. SQLite ek lightweight database engine hai; alag server ki zarurat nahi. Python ka sqlite3 module SQL engine se baat karta hai.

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
CREATE TABLE employees(id INTEGER PRIMARY KEY, name TEXT NOT NULL, salary INTEGER CHECK(salary>=0));
INSERT INTO employees VALUES(1,'Asha',20000),(2,'Ravi',18000),(3,'Neha',22000);
UPDATE employees SET salary=25000 WHERE id=1;
DELETE FROM employees WHERE id=2;
```
CREATE TABLE register ke columns banata hai. INTEGER number aur TEXT text store karta hai. PRIMARY KEY har row ki unique pehchan hai. INSERT INTO sample rows dalta hai. UPDATE existing row badalta hai. DELETE row hata deta hai. WHERE id se sirf ek employee select hota hai.

Report query:
```sql
SELECT name,salary FROM employees ORDER BY id;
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
Asha | 25000
Neha | 22000
```

## Common errors
- `no such table`: setup pehle run karo.
- `IntegrityError`: duplicate ID ya constraint violation check karo.
- `SyntaxError` / `OperationalError`: SQL spelling, comma aur quotes check karo.
- `python not found`: Python install karo ya Ubuntu mein python3 use karo.

## Tests
Ubuntu: `python3 -m unittest -v`; Windows: `python -m unittest -v`. Test expected report ko actual report se compare karta hai. Negative test database constraint ya rollback verify karta hai.

## Beginner to advanced
Basic: sample rows manually padho. Intermediate: Neha ki salary 24000 karo. Advanced (not implemented): Salary change history aur audit table banao. File-based database aur parameterized user input add karo.

## Interview questions
- SQL aur SQLite mein difference? SQL language hai, SQLite database engine.
- Primary key kyun? Har row ki unique identity ke liye.
- Is project mein UPDATE, DELETE, WHERE ka use kyun hua? UPDATE existing row badalta hai. DELETE row hata deta hai. WHERE id se sirf ek employee select hota hai.
- In-memory DB band hone par kya hota hai? Data chala jata hai.

## Independent rebuild
Blank folder mein pehle schema banao, teen sample rows insert karo, report query likho, phir Python se run karo. Neha ki salary 24000 karo. Expected output khud calculate karo aur test likho. Bina original code dekhe explain karo.
