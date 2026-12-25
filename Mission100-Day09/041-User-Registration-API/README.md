# 041-User-Registration-API

AI-assisted learning example; student-completed work nahi. Local educational demo, production service nahi.

## Problem aur analogy
Registration mein galat email aur duplicate account rokna. Socho School admission counter.

## What / Why / How
Yeh Python backend logic ka runnable example hai. Registration mein galat email aur duplicate account rokna zaruri hai taki application sahi result de. Registry set banata hai; register email normalize karta hai; regex format check karta hai; set duplicate rokta hai; status code result batata hai.

## Prerequisites
Python functions, variables, conditions, classes aur dictionaries ki basic knowledge. Ubuntu WSL mein Python 3.10+.

## File tree
```text
main.py
test_main.py
sample.json
requirements.txt
.gitignore
README.md
```
## Setup
```bash
sudo apt install python3
python3 main.py
python3 -m unittest -v
```
Koi external pip package nahi chahiye.

## Step by step code
Registry set banata hai; register email normalize karta hai; regex format check karta hai; set duplicate rokta hai; status code result batata hai.

## Sample input/output
Input expression: `Registry().register("a@example.org")`

Expected output: `201`

`sample.json` reference fixture hai; program ise automatically read nahi karta.

## Common errors
ModuleNotFoundError aaye to project folder se command chalao. AssertionError aaye to expected aur actual result compare karo. Real passwords ya tokens GitHub par mat rakho.

## Tests
`test_demo` normal result check karta hai. Baaki tests: 
- `r=Registry(); self.assertEqual(r.register("bad"),400)`
- `r=Registry(); r.register("a@example.org"); self.assertEqual(r.register("A@example.org"),409)`

## Upgrades
Beginner: sample values badlo. Intermediate: command line input add karo. Advanced: Email verification aur SQLite uniqueness add karo.

## Interview questions
1. Is project mein validation kahan hoti hai?
2. Invalid input par kya hota hai?
3. Is logic ko HTTP endpoint aur database se kaise jodoge?

## Independent rebuild
Blank main.py banao. Pehle sample result likho, phir function/class banao, phir failure cases test karo. Original code sirf stuck hone par dekho.
