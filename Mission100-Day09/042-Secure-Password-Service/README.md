# 042-Secure-Password-Service

AI-assisted learning example; student-completed work nahi. Local educational demo, production service nahi.

## Problem aur analogy
Password ko plain text mein store na karna. Socho Locker ki chaabi ka fingerprint.

## What / Why / How
Yeh Python backend logic ka runnable example hai. Password ko plain text mein store na karna zaruri hai taki application sahi result de. Salt random bytes hain; scrypt password se costly digest banata hai; verify same salt se digest banakar compare karta hai.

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
Salt random bytes hain; scrypt password se costly digest banata hai; verify same salt se digest banakar compare karta hai.

## Sample input/output
Input expression: `verify("demo-password", hash_password("demo-password"))`

Expected output: `True`

`sample.json` reference fixture hai; program ise automatically read nahi karta.

## Common errors
ModuleNotFoundError aaye to project folder se command chalao. AssertionError aaye to expected aur actual result compare karo. Real passwords ya tokens GitHub par mat rakho.

## Tests
`test_demo` normal result check karta hai. Baaki tests: 
- `self.assertFalse(verify("wrong",hash_password("right")))`
- `self.assertNotEqual(hash_password("same"),hash_password("same"))`

## Upgrades
Beginner: sample values badlo. Intermediate: command line input add karo. Advanced: Password policy, rate limiting aur vetted production library add karo.

## Interview questions
1. Is project mein validation kahan hoti hai?
2. Invalid input par kya hota hai?
3. Is logic ko HTTP endpoint aur database se kaise jodoge?

## Independent rebuild
Blank main.py banao. Pehle sample result likho, phir function/class banao, phir failure cases test karo. Original code sirf stuck hone par dekho.
