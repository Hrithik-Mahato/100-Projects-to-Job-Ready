# SQL Business KPI Dashboard

AI-assisted learning example — independently completed student work nahi hai.

## Problem aur analogy
SQL se daily orders aur revenue report banana. Socho: Cashier har din ka register summary banata hai.

## What / Why / How
CSV ek table jaisi text file hai. Pandas usko DataFrame mein padhta hai. Is tool ka goal: sql se daily orders aur revenue report banana. Manual calculation ki jagah repeatable report milti hai.

## Prerequisites aur Ubuntu setup
Python 3.9+, pip, venv, basic functions aur CSV. Terminal mein isi folder se:
```bash
sudo apt install python3-venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
python -m unittest -v
```
## File tree
```text
080-SQL-Business-KPI/
  sample.csv
  expected.csv
  requirements.txt
  .gitignore
  main.py
  test_main.py
  README.md
```
## Code step by step
1. `argparse` input file aur output path leta hai.
2. `pd.read_csv` CSV ko DataFrame banata hai.
3. `analyze` actual calculation karta hai. to_sql table banata hai; WHERE paid orders rakhta hai; GROUP BY day ka total aur count nikalta hai.
4. `to_csv` report file aur terminal output banata hai.

## Sample input
```csv
day,amount,status
2027-01-01,100,paid
2027-01-01,50,cancelled
2027-01-02,200,paid
2027-01-02,50,paid
```
## Expected output
```csv
day,orders,revenue
2027-01-01,1,100
2027-01-02,2,250
```
Apna input: `python main.py sample.csv --output report.csv`

## Common errors
- ModuleNotFoundError: virtual environment activate karke pip install karo.
- KeyError: CSV header sample jaisa rakho.
- ValueError (Invalid order): input rules check karo.

## Tests
`python -m unittest -v` sample result aur ek edge case check karta hai. Expected: 2 tests OK.

## Upgrades
Beginner: naye sample rows add karo. Intermediate: missing ya galat data ke liye clear validation aur tests likho. Advanced: FastAPI endpoint aur React report UI banao, bade CSV ke liye chunk processing explore karo.

## Interview questions
- DataFrame kya hai? Rows aur columns wala data object.
- Is project ka main calculation kya hai? to_sql table banata hai; WHERE paid orders rakhta hai; GROUP BY day ka total aur count nikalta hai.
- Test kyun? Code change ke baad expected result verify karne ke liye.

## Independent rebuild
README padhkar main.py band karo. SQL query likho jo paid orders ka daily total de. Phir apna output expected.csv se compare karo. Naya edge case khud test karo.
