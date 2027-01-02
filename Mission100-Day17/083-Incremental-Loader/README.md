# 083 — Incremental-Loader

**AI-assisted learning example — student ka independently completed work nahi hai.**

## Problem aur analogy
Naye event IDs save karo, repeat events ignore karo. Jaise attendance mein ek roll number ko do baar count na karna.

## What / Why / How
Pipeline matlab data ko steps mein process karna. Is tool se manual kaam kam hota hai. Input file se data lo, rules lagao, output folder mein result save karo.

## Prerequisites aur Ubuntu setup
Python 3.9+ ka basic loop, function aur file knowledge. Ubuntu terminal mein `sudo apt install python3` (agar Python nahi hai). Is project folder mein `cd` karo. External package nahi chahiye.

## File tree
```text
main.py
sample.json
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
Apni file ke liye `python3 main.py sample.json --output output`.

## Code step by step
JSON se events milte hain. Primary key ID ko unique rakhti hai. ON CONFLICT duplicate ID ignore karta hai. total_changes naye inserts count karta hai.
`run` input path aur output folder leta hai. Main block argparse se command line options padhta hai, folder banata hai aur JSON result print karta hai.

## Sample input
```
[{"id": "a", "message": "login"}, {"id": "a", "message": "login"}, {"id": "b", "message": "logout"}]
```
## Expected first-run output (fresh output folder)
```json
{
  "inserted": 2,
  "total": 2
}
```

## Common errors
FileNotFoundError: sahi folder aur filename check karo. ValueError: sample ke format aur valid values follow karo. PermissionError: writable output folder use karo. Existing output data ko samajh kar hi replace karo.

## Tests
Sample result, invalid input aur repeat execution test hote hain. Temporary folder se real data safe rehta hai.

## Upgrades
Beginner: apni 5 sample rows banao. Intermediate: logging aur clear error messages add karo. Advanced: Checkpoint aur late-arriving events ki policy add karo.

## Interview questions
- Idempotency kya hai? Same input repeat karne par final state same rehna.
- ETL kya hai? Extract, Transform, Load: data lo, badlo, save karo.
- Test temporary folder mein kyun? Real files ko badle bina result check karne ke liye.

## Independent rebuild
README ka problem padho, main.py band karo. Pehle input read karne ka function likho, phir rules, phir output. Sample aur invalid input se check karo. Last mein original code se compare karo.
