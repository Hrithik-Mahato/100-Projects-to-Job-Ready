# Sorting Algorithm Lab

AI-assisted learning example — student ka independently completed work nahi.

## Problem aur analogy
Marks ko ascending order mein lagana. Socho: Cards ko chhote se bade order mein rakhna.

## What, why, how
Ye Python CLI sample JSON padhta hai, solve function se result nikalta hai aur JSON print karta hai. Isse interview ke liye logic aur testing alag-alag practice kar sakte ho.

## Prerequisites aur Ubuntu setup
Python 3.9+, functions, lists aur dictionaries ki basic knowledge. External package nahi chahiye.
```bash
sudo apt install python3
cd 067-Sorting-Lab
python3 main.py
python3 -m unittest -v
```
## File tree
```text
067-Sorting-Lab/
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
2. insertion list copy karta hai, key uthata hai aur bade items right shift karta hai. merge_sort list ko aadha karta hai, recursively sort karta hai aur do sorted halves merge karta hai.
3. solve result return karta hai; main block sirf direct run par file padhta aur print karta hai.
4. test_main.py sample output compare karta hai aur edge cases check karta hai.

## Complexity / engineering note
Insertion worst O(n²), merge O(n log n), merge extra O(n) peak space.

## Sample input
```json
[
  5,
  2,
  9,
  2,
  -1
]
```
## Expected output
```json
{
  "insertion": [
    -1,
    2,
    2,
    5,
    9
  ],
  "merge": [
    -1,
    2,
    2,
    5,
    9
  ]
}
```
## Common errors
- FileNotFoundError: project folder se command run karo.
- JSONDecodeError: JSON mein double quotes aur commas check karo.
- AssertionError: expected.json aur actual output compare karo; test ko bas pass karane ke liye expected result mat badlo.

## Tests
`python3 -m unittest -v` sample aur boundary/error cases check karta hai. Apna input `python3 main.py my-input.json` se try karo.

## Beginner to advanced upgrades
Descending order add karo; phir timeit se benchmark karo.

## Interview questions
- Stable sort kya hai? Equal keys ka original order preserve hota hai.
- Logic ko CLI se alag kyun rakha? Taki function ko directly test aur reuse kar sakein.
- Edge case kya hai? Aisa input jo normal example se alag ya boundary par ho.

## Independent rebuild
README ka problem aur sample dekho, main.py band karo. Blank file mein solve likho, phir tests likho. Original se compare karo aur apni galti journal mein note karo.
