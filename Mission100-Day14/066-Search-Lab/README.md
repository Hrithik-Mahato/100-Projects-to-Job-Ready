# Search Algorithm Lab

AI-assisted learning example — student ka independently completed work nahi.

## Problem aur analogy
Sorted roll numbers mein target khojna. Socho: Dictionary mein word khojna.

## What, why, how
Ye Python CLI sample JSON padhta hai, solve function se result nikalta hai aur JSON print karta hai. Isse interview ke liye logic aur testing alag-alag practice kar sakte ho.

## Prerequisites aur Ubuntu setup
Python 3.9+, functions, lists aur dictionaries ki basic knowledge. External package nahi chahiye.
```bash
sudo apt install python3
cd 066-Search-Lab
python3 main.py
python3 -m unittest -v
```
## File tree
```text
066-Search-Lab/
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
2. linear har item check karta hai. binary low aur high ke beech mid check karta hai. Target bada ho to left half hatao, warna right half. solve sorted input verify karta hai.
3. solve result return karta hai; main block sirf direct run par file padhta aur print karta hai.
4. test_main.py sample output compare karta hai aur edge cases check karta hai.

## Complexity / engineering note
Linear O(n), binary O(log n); demo ka sorted validation alag O(n log n) worst-case hai. Duplicate target par dono indices alag ho sakte hain.

## Sample input
```json
{
  "values": [
    2,
    4,
    7,
    9,
    12
  ],
  "target": 9
}
```
## Expected output
```json
{
  "linear": 3,
  "binary": 3
}
```
## Common errors
- FileNotFoundError: project folder se command run karo.
- JSONDecodeError: JSON mein double quotes aur commas check karo.
- AssertionError: expected.json aur actual output compare karo; test ko bas pass karane ke liye expected result mat badlo.

## Tests
`python3 -m unittest -v` sample aur boundary/error cases check karta hai. Apna input `python3 main.py my-input.json` se try karo.

## Beginner to advanced upgrades
First occurrence khojo; phir comparison counter banao.

## Interview questions
- Binary search ko sorted list kyun chahiye? Kyunki har step mein aadhi list hata sakte hain.
- Logic ko CLI se alag kyun rakha? Taki function ko directly test aur reuse kar sakein.
- Edge case kya hai? Aisa input jo normal example se alag ya boundary par ho.

## Independent rebuild
README ka problem aur sample dekho, main.py band karo. Blank file mein solve likho, phir tests likho. Original se compare karo aur apni galti journal mein note karo.
