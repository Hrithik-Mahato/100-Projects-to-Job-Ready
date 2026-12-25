# 044-Role-Based-Access-System

AI-assisted learning example; student-completed work nahi. Local educational demo, production service nahi.

## Problem aur analogy
Har role ko sirf allowed action dena. Socho School mein teacher aur student ke alag adhikar.

## What / Why / How
Yeh Python backend logic ka runnable example hai. Har role ko sirf allowed action dena zaruri hai taki application sahi result de. Dictionary role se permissions jodti hai; allowed membership check karta hai; authorize authentication aur permission failure alag batata hai.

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
Dictionary role se permissions jodti hai; allowed membership check karta hai; authorize authentication aur permission failure alag batata hai.

## Sample input/output
Input expression: `authorize("viewer","delete")`

Expected output: `403`

`sample.json` reference fixture hai; program ise automatically read nahi karta.

## Common errors
ModuleNotFoundError aaye to project folder se command chalao. AssertionError aaye to expected aur actual result compare karo. Real passwords ya tokens GitHub par mat rakho.

## Tests
`test_demo` normal result check karta hai. Baaki tests: 
- `self.assertEqual(authorize(None,"read"),401)`
- `self.assertEqual(authorize("admin","delete"),200)`

## Upgrades
Beginner: sample values badlo. Intermediate: command line input add karo. Advanced: Database roles aur resource ownership checks add karo.

## Interview questions
1. Is project mein validation kahan hoti hai?
2. Invalid input par kya hota hai?
3. Is logic ko HTTP endpoint aur database se kaise jodoge?

## Independent rebuild
Blank main.py banao. Pehle sample result likho, phir function/class banao, phir failure cases test karo. Original code sirf stuck hone par dekho.
