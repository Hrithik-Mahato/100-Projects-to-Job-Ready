# Dependency Task Scheduler

AI-assisted learning example — student ka independently completed work nahi.

## Problem aur analogy
Prerequisite ke order mein tasks karna. Socho: Chai banane se pehle paani garam karna.

## What, why, how
Ye Python CLI sample JSON padhta hai, solve function se result nikalta hai aur JSON print karta hai. Isse interview ke liye logic aur testing alag-alag practice kar sakte ho.

## Prerequisites aur Ubuntu setup
Python 3.9+, functions, lists aur dictionaries ki basic knowledge. External package nahi chahiye.
```bash
sudo apt install python3
cd 069-Dependency-Scheduler
python3 main.py
python3 -m unittest -v
```
## File tree
```text
069-Dependency-Scheduler/
  main.py
  test_main.py
  sample.json
  expected.json
  requirements.txt
  .gitignore
  README.md
```
## Code step by step
1. json aur Path import karo: file se data padhna hai.
2. degree har task ki pending dependencies count karta hai. next_tasks reverse graph banata hai. ready queue mein zero degree tasks aate hain. Task nikalne par children ka count kam karo. Sab tasks na nikle to cycle hai.
3. solve result return karta hai; main block sirf direct run par file padhta aur print karta hai.
4. test_main.py sample output compare karta hai aur edge cases check karta hai.

## Complexity / engineering note
Kahn algorithm O(V+E) time aur space, average hash operations ke saath. Multiple valid orders possible hain.

## Sample input
```json
{
  "design": [],
  "code": [
    "design"
  ],
  "test": [
    "code"
  ],
  "deploy": [
    "test"
  ]
}
```
## Expected output
```json
[
  "design",
  "code",
  "test",
  "deploy"
]
```
## Common errors
- FileNotFoundError: project folder se command run karo.
- JSONDecodeError: JSON mein double quotes aur commas check karo.
- AssertionError: expected.json aur actual output compare karo; test ko bas pass karane ke liye expected result mat badlo.

## Tests
`python3 -m unittest -v` sample aur boundary/error cases check karta hai. Apna input `python3 main.py my-input.json` se try karo.

## Beginner to advanced upgrades
Task durations add karo; phir parallel batches nikalo.

## Interview questions
- Cycle mein schedule kyun impossible hai? Har task kisi aur pending task ka wait karta hai.
- Logic ko CLI se alag kyun rakha? Taki function ko directly test aur reuse kar sakein.
- Edge case kya hai? Aisa input jo normal example se alag ya boundary par ho.

## Independent rebuild
README ka problem aur sample dekho, main.py band karo. Blank file mein solve likho, phir tests likho. Original se compare karo aur apni galti journal mein note karo.
