# JSON Inventory Manager — Project 010

> AI-assisted learning example. Abhi ise apna independently completed project mat samjho.

## Problem / What / Why
JSON Inventory Manager ka working demo banayenge. Main skill: CRUD, validation aur persistence. Isse real software mein data aur logic manage karna seekhoge.

## Real-life analogy
Dukaan ka stock register.

## Prerequisites and setup
Python 3.10+ aur VS Code recommended. Koi external package nahi. Project folder mein terminal kholo.

Windows 11 PowerShell:
```powershell
python main.py
python -m unittest -v
```
Ubuntu WSL:
```bash
python3 main.py
python3 -m unittest -v
```

## File tree
```text
.gitignore
expected_output.txt
main.py
requirements.txt
sample_input.txt
test_main.py
README.md
```

## Basic se working implementation
Pehle `main.py` ko padho. Function ek reusable machine hai: input leta hai, kaam karta hai, result return kar sakta hai.

```python
import json
from pathlib import Path

def load(path):
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}

def save(path, stock):
    path.write_text(json.dumps(stock, indent=2), encoding='utf-8')

def set_stock(stock, item, quantity):
    if not item.strip() or type(quantity) is not int or quantity < 0:
        raise ValueError('Valid item and nonnegative integer required')
    stock[item] = quantity

def sell(stock, item, quantity):
    if type(quantity) is not int or quantity <= 0 or stock.get(item, 0) < quantity:
        raise ValueError('Invalid sale or insufficient stock')
    stock[item] -= quantity

def delete(stock, item):
    del stock[item]

def main():
    path = Path(__file__).with_name('inventory.json')
    stock = load(path)
    set_stock(stock, 'Pen', 10)
    sell(stock, 'Pen', 3)
    save(path, stock)
    print('Pen stock:', stock['Pen'])

if __name__ == '__main__':
    main()
```

## Step-by-step explanation
set_stock() item create/update karta hai. sell() stock check karke quantity subtract karta hai. delete() key remove karta hai. save() aur load() data ko program band hone ke baad bhi preserve karte hain.
`if __name__ == '__main__':` ka matlab: main.py direct run ho tabhi demo chalao; tests import karein tab demo nahi chalega.

## Sample input/output
Input: `sample_input.txt` dekho. Demo ko fresh folder mein run karo.
```text
Pen stock: 7
```

## Common errors
- `python` not found: Python install/PATH check karo; Ubuntu mein python3 try karo.
- FileNotFoundError: sample files ko project ke saath rakho.
- JSONDecodeError: JSON file ka syntax check karo; backup ke bina data delete mat karo.
- ValueError: input rules check karo.

## Testing
`test_main.py` mein unittest assertions expected result se actual result compare karte hain. Upar diya test command run karo. Test pass hona har possible bug ke absent hone ka proof nahi hai.

## Beginner to advanced upgrades (not implemented)
Interactive CRUD menu, low-stock alert, atomic writes aur SQLite add karo.

## Interview question
CRUD ka full form? Create, Read, Update, Delete.

## Independent rebuild
Code band karo. Pehle ek function khud likho, phir sample data se test karo. Ek invalid input ka test add karo. Phir upgrade mein se ek feature implement karke apna commit banao.
