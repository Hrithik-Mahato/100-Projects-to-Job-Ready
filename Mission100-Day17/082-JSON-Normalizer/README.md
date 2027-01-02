# 082 — JSON-Normalizer

**AI-assisted learning example — student ka independently completed work nahi hai.**

## Problem aur analogy
Nested order JSON ko flat CSV mein badlo. Jaise bade school register se har student ki alag slip banana.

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
json.loads text ko Python list banata hai. Outer loop order padhta hai. Inner loop har item ko order ID ke saath flat row banata hai. DictWriter CSV likhta hai.
`run` input path aur output folder leta hai. Main block argparse se command line options padhta hai, folder banata hai aur JSON result print karta hai.

## Sample input
```
[{"id": 1, "items": [{"product": "Pen", "quantity": 2}, {"product": "Book", "quantity": 1}]}]
```
## Expected first-run output (fresh output folder)
```json
[
  {
    "order_id": 1,
    "product": "Pen",
    "quantity": 2
  },
  {
    "order_id": 1,
    "product": "Book",
    "quantity": 1
  }
]
```

## Common errors
FileNotFoundError: sahi folder aur filename check karo. ValueError: sample ke format aur valid values follow karo. PermissionError: writable output folder use karo. Existing output data ko samajh kar hi replace karo.

## Tests
Sample result, invalid input aur repeat execution test hote hain. Temporary folder se real data safe rehta hai.

## Upgrades
Beginner: apni 5 sample rows banao. Intermediate: logging aur clear error messages add karo. Advanced: Streaming JSON aur schema validation add karo.

## Interview questions
- Nested JSON kya hai? Object ya list ke andar doosra object ya list.
- ETL kya hai? Extract, Transform, Load: data lo, badlo, save karo.
- Test temporary folder mein kyun? Real files ko badle bina result check karne ke liye.

## Independent rebuild
README ka problem padho, main.py band karo. Pehle input read karne ka function likho, phir rules, phir output. Sample aur invalid input se check karo. Last mein original code se compare karo.
