# 084 — Pipeline-Quality-Validator

**AI-assisted learning example — student ka independently completed work nahi hai.**

## Problem aur analogy
Valid rows aur rejected rows alag files mein save karo. Jaise factory mein achhe aur defective products alag karna.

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
DictReader column names se values deta hai. set accepted IDs yaad rakhta hai. Rules galat rows ko reason ke saath reject karte hain. JSON files audit ke liye save hoti hain.
`run` input path aur output folder leta hai. Main block argparse se command line options padhta hai, folder banata hai aur JSON result print karta hai.

## Sample input
```
id,email
1,a@example.test
1,b@example.test
2,wrong
3,c@example.test

```
## Expected first-run output (fresh output folder)
```json
{
  "accepted": 2,
  "rejected": 2
}
```

## Common errors
FileNotFoundError: sahi folder aur filename check karo. ValueError: sample ke format aur valid values follow karo. PermissionError: writable output folder use karo. Existing output data ko samajh kar hi replace karo.

## Tests
Sample result, invalid input aur repeat execution test hote hain. Temporary folder se real data safe rehta hai.

## Upgrades
Beginner: apni 5 sample rows banao. Intermediate: logging aur clear error messages add karo. Advanced: Email schema, quality threshold aur alerts add karo.

## Interview questions
- Quarantine kya hai? Galat data ko alag rakhna taki sahi data process ho sake.
- ETL kya hai? Extract, Transform, Load: data lo, badlo, save karo.
- Test temporary folder mein kyun? Real files ko badle bina result check karne ke liye.

## Independent rebuild
README ka problem padho, main.py band karo. Pehle input read karne ka function likho, phir rules, phir output. Sample aur invalid input se check karo. Last mein original code se compare karo.
