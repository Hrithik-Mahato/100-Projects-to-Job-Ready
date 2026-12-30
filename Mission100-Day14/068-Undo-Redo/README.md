# Undo/Redo Engine

AI-assisted learning example — student ka independently completed work nahi.

## Problem aur analogy
Text editor ki history manage karna. Socho: Plates ke stack se last plate uthana.

## What, why, how
Ye Python CLI sample JSON padhta hai, solve function se result nikalta hai aur JSON print karta hai. Isse interview ke liye logic aur testing alag-alag practice kar sakte ho.

## Prerequisites aur Ubuntu setup
Python 3.9+, functions, lists aur dictionaries ki basic knowledge. External package nahi chahiye.
```bash
sudo apt install python3
cd 068-Undo-Redo
python3 main.py
python3 -m unittest -v
```
## File tree
```text
068-Undo-Redo/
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
2. Editor current text aur do stacks rakhta hai. write purana text past mein push karta hai. undo past se pop karta hai aur future mein current text rakhta hai. redo ulta karta hai. Naya write future clear karta hai.
3. solve result return karta hai; main block sirf direct run par file padhta aur print karta hai.
4. test_main.py sample output compare karta hai aur edge cases check karta hai.

## Complexity / engineering note
Stack append/pop amortized O(1); full text snapshots memory lete hain.

## Sample input
```json
[
  {
    "op": "write",
    "text": "A"
  },
  {
    "op": "write",
    "text": "AB"
  },
  {
    "op": "undo"
  },
  {
    "op": "redo"
  }
]
```
## Expected output
```json
[
  "A",
  "AB",
  "A",
  "AB"
]
```
## Common errors
- FileNotFoundError: project folder se command run karo.
- JSONDecodeError: JSON mein double quotes aur commas check karo.
- AssertionError: expected.json aur actual output compare karo; test ko bas pass karane ke liye expected result mat badlo.

## Tests
`python3 -m unittest -v` sample aur boundary/error cases check karta hai. Apna input `python3 main.py my-input.json` se try karo.

## Beginner to advanced upgrades
History limit lagao; phir command pattern aur file save add karo.

## Interview questions
- LIFO kya hai? Last In First Out.
- Logic ko CLI se alag kyun rakha? Taki function ko directly test aur reuse kar sakein.
- Edge case kya hai? Aisa input jo normal example se alag ya boundary par ho.

## Independent rebuild
README ka problem aur sample dekho, main.py band karo. Blank file mein solve likho, phir tests likho. Original se compare karo aur apni galti journal mein note karo.
