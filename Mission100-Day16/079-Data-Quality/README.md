# Data Quality Inspector

AI-assisted learning example — independently completed student work nahi hai.

## Problem aur analogy
Missing cells aur duplicate rows identify karna. Socho: Attendance register mein khaali aur repeat entries check karna.

## What / Why / How
CSV ek table jaisi text file hai. Pandas usko DataFrame mein padhta hai. Is tool ka goal: missing cells aur duplicate rows identify karna. Manual calculation ki jagah repeatable report milti hai.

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
079-Data-Quality/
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
3. `analyze` actual calculation karta hai. isna khaali cells pehchanta hai; duplicated pehli entry ke baad repeat rows count karta hai.
4. `to_csv` report file aur terminal output banata hai.

## Sample input
```csv
name,city
Asha,Chennai
Ravi,
Asha,Chennai
```
## Expected output
```csv
metric,count
rows,3
missing_cells,1
duplicate_rows,1
```
Apna input: `python main.py sample.csv --output report.csv`

## Common errors
- ModuleNotFoundError: virtual environment activate karke pip install karo.
- KeyError: CSV header sample jaisa rakho.
- ValueError (No columns): input rules check karo.

## Tests
`python -m unittest -v` sample result aur ek edge case check karta hai. Expected: 2 tests OK.

## Upgrades
Beginner: naye sample rows add karo. Intermediate: missing ya galat data ke liye clear validation aur tests likho. Advanced: FastAPI endpoint aur React report UI banao, bade CSV ke liye chunk processing explore karo.

## Interview questions
- DataFrame kya hai? Rows aur columns wala data object.
- Is project ka main calculation kya hai? isna khaali cells pehchanta hai; duplicated pehli entry ke baad repeat rows count karta hai.
- Test kyun? Code change ke baad expected result verify karne ke liye.

## Independent rebuild
README padhkar main.py band karo. Missing cells aur duplicate rows ka report banao. Phir apna output expected.csv se compare karo. Naya edge case khud test karo.
