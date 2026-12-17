# Project 005: Expense tracker

AI-assisted learning example | Day 01 | Python fundamentals. Abhi independently complete nahi kiya gaya hai.

## Problem, what aur why
Pocket money ki notebook mein kharche likhna. Hum is kaam ko Python se automate karenge. Isse input, variables, decisions aur reusable functions seekhenge.

## Prerequisites
Python 3.10+ aur terminal. Windows 11 primary OS hai; Ubuntu WSL optional hai. VS Code optional. Koi external package nahi.

## Files
```text
main.py             # working application
test_main.py        # automated checks
sample_input.txt    # practice input
expected_output.txt # expected result lines
requirements.txt    # dependency information
.gitignore          # cache Git mein nahi jayega
```

## Setup and run
Is project folder ko terminal mein kholo.
Windows PowerShell:
```powershell
python --version
python main.py
python -m unittest -v
```
Ubuntu WSL:
```bash
python3 --version
python3 main.py
python3 -m unittest -v
```
Agar Windows mein python command nahi milti, `py` try karo. WSL mein Python missing ho to `sudo apt install python3` use karo.

## Level 1: basic idea
```python
print(0)
```
Yeh sirf expected answer dikhata hai, calculation nahi karta. Ab real implementation samjho.

## Level 2: working logic
```python
def add_expense(expenses, name, amount):
    if not name.strip() or amount <= 0: raise ValueError('Invalid expense')
    expenses.append((name.strip(), amount))

def total(expenses):
    return sum(amount for name, amount in expenses)
```
List ek notebook hai. append naya tuple jodta hai. for har entry padhta hai. sum sab amounts jodta hai. Data memory mein hai, exit ke baad nahi bachega.

## Level 3: complete application
`main.py` mein input lene wala `main()` function hai. `input()` text leta hai. `int()` ya `float()` number banata hai. Function ko values pass karte hain aur `print()` result dikhata hai. `try/except ValueError` galat input par readable error dikhata hai. `if __name__ == "__main__"` direct run par hi menu chalata hai, import par nahi. Isliye tests bina interactive input ke chal sakte hain.

## Example
Input (har value alag line): tea, 10, rice, 40, blank
```text
tea: 10
rice: 40
Total INR: 50
```
Actual terminal mein prompts bhi dikhte hain.

## Common errors
- `ValueError`: number ki jagah text ya invalid value di. Valid number try karo.
- `IndentationError`: Python mein block ke andar 4 spaces rakho.
- `ModuleNotFoundError`: test command project folder se chalao.

## Level 4: tests
`test_main.py` normal aur invalid cases check karta hai. `assertEqual` actual aur expected result compare karta hai. `assertRaises` check karta hai ki galat input reject hua. Test pass hone ka matlab sirf tested cases sahi hain.

## Level 5: advanced upgrade (exercise, not implemented)
CSV storage, categories aur monthly summary add karo. Phir logic ko API ya GUI se connect karne ki koshish karo.

## Interview revision
1. Function kyun? — Logic reuse aur test karne ke liye.
2. input aur int mein difference? — input text leta hai, int whole number banata hai.
3. Error handling kyun? — Invalid input ko safely reject karne ke liye.
4. Is project ka main rule apne words mein explain karo aur boundary case batao.

## Independent rebuild
README padho, source band karo, khud function likho, phir input/output jodo. Tests run karo. Ek naya boundary test aur ek upgrade implement karo. Tabhi independently completed mark karo.
