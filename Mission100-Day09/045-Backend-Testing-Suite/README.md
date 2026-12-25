# 045-Backend-Testing-Suite

AI-assisted learning example; student-completed work nahi. Local educational demo, production service nahi.

## Problem aur analogy
Booking logic ke edge cases test karna. Socho Bus seat counter ki checking.

## What / Why / How
Yeh Python backend logic ka runnable example hai. Booking logic ke edge cases test karna zaruri hai taki application sahi result de. Constructor initial seats validate karta hai; reserve invalid count reject karta hai; stock check ke baad seats kam hoti hain; tests state bhi check karte hain.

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
Constructor initial seats validate karta hai; reserve invalid count reject karta hai; stock check ke baad seats kam hoti hain; tests state bhi check karte hain.

## Sample input/output
Input expression: `Booking(5).reserve(3)`

Expected output: `201`

`sample.json` reference fixture hai; program ise automatically read nahi karta.

## Common errors
ModuleNotFoundError aaye to project folder se command chalao. AssertionError aaye to expected aur actual result compare karo. Real passwords ya tokens GitHub par mat rakho.

## Tests
`test_demo` normal result check karta hai. Baaki tests: 
- `b=Booking(2); self.assertEqual(b.reserve(3),409); self.assertEqual(b.seats,2)`
- `b=Booking(2); self.assertEqual(b.reserve(0),400); self.assertEqual(b.reserve(2),201); self.assertEqual(b.seats,0)`

## Upgrades
Beginner: sample values badlo. Intermediate: command line input add karo. Advanced: Mock database, integration tests aur concurrent booking tests add karo.

## Interview questions
1. Is project mein validation kahan hoti hai?
2. Invalid input par kya hota hai?
3. Is logic ko HTTP endpoint aur database se kaise jodoge?

## Independent rebuild
Blank main.py banao. Pehle sample result likho, phir function/class banao, phir failure cases test karo. Original code sirf stuck hone par dekho.
