# 085 — Automated-Report-Pipeline

**AI-assisted learning example — student ka independently completed work nahi hai.**

## Problem aur analogy
Extract, validate, summarize aur report publish steps ko order mein chalao. Jaise khana banane se pehle sabzi dhona aur kaatna.

## What / Why / How
Pipeline matlab data ko steps mein process karna. Is tool se manual kaam kam hota hai. Input file se data lo, rules lagao, output folder mein result save karo.

## Prerequisites aur Ubuntu setup
Python 3.9+ ka basic loop, function aur file knowledge. Ubuntu terminal mein `sudo apt install python3` (agar Python nahi hai). Is project folder mein `cd` karo. External package nahi chahiye.

## File tree
```text
main.py
sample.csv
expected.json
requirements.txt
.gitignore
test_main.py
README.md
```

## Run
```bash
python3 main.py
python3 -m unittest -v
```
Apni file ke liye `python3 main.py sample.csv --output output`.

## Code step by step
extract CSV padhta hai. transform team ke minutes jodta hai. Temporary file mein report likhte hain. os.replace complete report ko publish karta hai; validation fail ho to purani report nahi badalti.
`run` input path aur output folder leta hai. Main block argparse se command line options padhta hai, folder banata hai aur JSON result print karta hai.

## Sample input
```
team,minutes
IT,20
HR,10
IT,15

```
## Expected first-run output (fresh output folder)
```json
{
  "IT": 35,
  "HR": 10
}
```

## Common errors
FileNotFoundError: sahi folder aur filename check karo. ValueError: sample ke format aur valid values follow karo. PermissionError: writable output folder use karo. Existing output data ko samajh kar hi replace karo.

## Tests
Sample result, invalid input aur repeat execution test hote hain. Temporary folder se real data safe rehta hai.

## Upgrades
Beginner: apni 5 sample rows banao. Intermediate: logging aur clear error messages add karo. Advanced: Cron, structured logs aur Airflow DAG add karo.

## Interview questions
- Atomic publish kya hai? Reader ko aadhi likhi report ki jagah complete file milti hai.
- ETL kya hai? Extract, Transform, Load: data lo, badlo, save karo.
- Test temporary folder mein kyun? Real files ko badle bina result check karne ke liye.

## Independent rebuild
README ka problem padho, main.py band karo. Pehle input read karne ka function likho, phir rules, phir output. Sample aur invalid input se check karo. Last mein original code se compare karo.
