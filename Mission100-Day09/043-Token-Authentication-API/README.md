# 043-Token-Authentication-API

AI-assisted learning example; student-completed work nahi. Local educational demo, production service nahi.

## Problem aur analogy
Temporary login pass issue aur revoke karna. Socho Library ka temporary entry pass.

## What / Why / How
Yeh Python backend logic ka runnable example hai. Temporary login pass issue aur revoke karna zaruri hai taki application sahi result de. issue random token banata hai; dictionary user aur expiry rakhti hai; authenticate expiry check karta hai; revoke pass hata deta hai.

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
issue random token banata hai; dictionary user aur expiry rakhti hai; authenticate expiry check karta hai; revoke pass hata deta hai.

## Sample input/output
Input expression: `(lambda t: t.authenticate(t.issue("learner")))(Tokens())`

Expected output: `learner`

`sample.json` reference fixture hai; program ise automatically read nahi karta.

## Common errors
ModuleNotFoundError aaye to project folder se command chalao. AssertionError aaye to expected aur actual result compare karo. Real passwords ya tokens GitHub par mat rakho.

## Tests
`test_demo` normal result check karta hai. Baaki tests: 
- `t=Tokens(); k=t.issue("a"); t.revoke(k); self.assertIsNone(t.authenticate(k))`
- `now=[0]; t=Tokens(lambda:now[0]); k=t.issue("a",1); now[0]=1; self.assertIsNone(t.authenticate(k))`

## Upgrades
Beginner: sample values badlo. Intermediate: command line input add karo. Advanced: Persistent hashed token storage aur real login integration add karo.

## Interview questions
1. Is project mein validation kahan hoti hai?
2. Invalid input par kya hota hai?
3. Is logic ko HTTP endpoint aur database se kaise jodoge?

## Independent rebuild
Blank main.py banao. Pehle sample result likho, phir function/class banao, phir failure cases test karo. Original code sirf stuck hone par dekho.
