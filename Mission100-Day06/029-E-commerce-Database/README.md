# 029 E commerce Database

AI-assisted learning example; independently completed student work nahi hai.

## Problem / analogy
Har product ki total sales revenue nikalo. Socho ek Shop sales register hai. Database us register ka digital version hai.

## What, why, how
Aaj seekhenge: JOIN, SUM, GROUP BY. SQL database ko instruction dene ki language hai. SQLite ek lightweight database engine hai; alag server ki zarurat nahi. Python ka sqlite3 module SQL engine se baat karta hai.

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
CREATE TABLE products(id INTEGER PRIMARY KEY,name TEXT NOT NULL);
CREATE TABLE sales(id INTEGER PRIMARY KEY,product_id INTEGER REFERENCES products(id),qty INTEGER CHECK(qty>0),unit_price INTEGER CHECK(unit_price>=0));
INSERT INTO products VALUES(1,'Pen'),(2,'Book');
INSERT INTO sales VALUES(1,1,3,10),(2,1,2,10),(3,2,2,50);
```
CREATE TABLE register ke columns banata hai. INTEGER number aur TEXT text store karta hai. PRIMARY KEY har row ki unique pehchan hai. INSERT INTO sample rows dalta hai. qty * unit_price ek sale ka paisa hai. GROUP BY product ki rows ka group banata hai. SUM group ka total nikalta hai.

Report query:
```sql
SELECT p.name,SUM(s.qty*s.unit_price) AS revenue FROM sales s JOIN products p ON p.id=s.product_id GROUP BY p.id,p.name ORDER BY revenue DESC;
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
Book | 100
Pen | 50
```

## Common errors
- `no such table`: setup pehle run karo.
- `IntegrityError`: duplicate ID ya constraint violation check karo.
- `SyntaxError` / `OperationalError`: SQL spelling, comma aur quotes check karo.
- `python not found`: Python install karo ya Ubuntu mein python3 use karo.

## Tests
Ubuntu: `python3 -m unittest -v`; Windows: `python -m unittest -v`. Test expected report ko actual report se compare karta hai. Negative test database constraint ya rollback verify karta hai.

## Beginner to advanced
Basic: sample rows manually padho. Intermediate: Pen ki ek aur sale add karo. Advanced (not implemented): Monthly revenue aur unsold products ki report banao. File-based database aur parameterized user input add karo.

## Interview questions
- SQL aur SQLite mein difference? SQL language hai, SQLite database engine.
- Primary key kyun? Har row ki unique identity ke liye.
- Is project mein JOIN, SUM, GROUP BY ka use kyun hua? qty * unit_price ek sale ka paisa hai. GROUP BY product ki rows ka group banata hai. SUM group ka total nikalta hai.
- In-memory DB band hone par kya hota hai? Data chala jata hai.

## Independent rebuild
Blank folder mein pehle schema banao, teen sample rows insert karo, report query likho, phir Python se run karo. Pen ki ek aur sale add karo. Expected output khud calculate karo aur test likho. Bina original code dekhe explain karo.
