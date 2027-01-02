# Student Result Analytics

AI-assisted learning example — independently completed student work nahi hai.

## Problem aur analogy
Subject wise average aur pass rate nikalna. Socho: Teacher har subject ki answer sheets ka summary banata hai.

## What / Why / How
CSV ek table jaisi text file hai. Pandas usko DataFrame mein padhta hai. Is tool ka goal: subject wise average aur pass rate nikalna. Manual calculation ki jagah repeatable report milti hai.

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
077-Student-Results/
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
3. `analyze` actual calculation karta hai. between marks check karta hai; passed True ya False hai; agg average aur pass fraction nikalta hai.
4. `to_csv` report file aur terminal output banata hai.

## Sample input
```csv
subject,marks
Math,80
Math,20
English,60
```
## Expected output
```csv
subject,average,pass_rate
English,60.0,1.0
Math,50.0,0.5
```
Apna input: `python main.py sample.csv --output report.csv`

## Common errors
- ModuleNotFoundError: virtual environment activate karke pip install karo.
- KeyError: CSV header sample jaisa rakho.
- ValueError (Marks must be): input rules check karo.

## Tests
`python -m unittest -v` sample result aur ek edge case check karta hai. Expected: 2 tests OK.

## Upgrades
Beginner: naye sample rows add karo. Intermediate: missing ya galat data ke liye clear validation aur tests likho. Advanced: FastAPI endpoint aur React report UI banao, bade CSV ke liye chunk processing explore karo.

## Interview questions
- DataFrame kya hai? Rows aur columns wala data object.
- Is project ka main calculation kya hai? between marks check karta hai; passed True ya False hai; agg average aur pass fraction nikalta hai.
- Test kyun? Code change ke baad expected result verify karne ke liye.

## Independent rebuild
README padhkar main.py band karo. 40 marks ka boundary test banao. Phir apna output expected.csv se compare karo. Naya edge case khud test karo.
