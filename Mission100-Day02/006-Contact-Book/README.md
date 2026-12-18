# Contact Book — Project 006

> AI-assisted learning example. Abhi ise apna independently completed project mat samjho.

## Problem / What / Why
Contact Book ka working demo banayenge. Main skill: Dictionary aur JSON persistence. Isse real software mein data aur logic manage karna seekhoge.

## Real-life analogy
Phone diary jisme naam se number milta hai.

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

def add(contacts, name, phone):
    name = name.strip()
    if not name or not phone.isdigit():
        raise ValueError('Name and numeric phone required')
    contacts[name] = phone

def save(path, contacts):
    path.write_text(json.dumps(contacts, indent=2), encoding='utf-8')

def main():
    path = Path(__file__).with_name('contacts.json')
    contacts = load(path)
    add(contacts, 'Asha', '1234567890')
    save(path, contacts)
    print('Asha:', contacts['Asha'])

if __name__ == '__main__':
    main()
```

## Step-by-step explanation
add() naam ko key aur phone ko value banata hai. load() JSON file se dictionary wapas banata hai. save() dictionary ko JSON text mein likhta hai. main() demo contact add karta hai.
`if __name__ == '__main__':` ka matlab: main.py direct run ho tabhi demo chalao; tests import karein tab demo nahi chalega.

## Sample input/output
Input: `sample_input.txt` dekho. Demo ko fresh folder mein run karo.
```text
Asha: 1234567890
```

## Common errors
- `python` not found: Python install/PATH check karo; Ubuntu mein python3 try karo.
- FileNotFoundError: sample files ko project ke saath rakho.
- JSONDecodeError: JSON file ka syntax check karo; backup ke bina data delete mat karo.
- ValueError: input rules check karo.

## Testing
`test_main.py` mein unittest assertions expected result se actual result compare karte hain. Upar diya test command run karo. Test pass hona har possible bug ke absent hone ka proof nahi hai.

## Beginner to advanced upgrades (not implemented)
Search, delete aur interactive menu add karo; baad mein SQLite aur duplicate validation.

## Interview question
Dictionary mein key unique kyun hoti hai? Ek key ek value ko identify karti hai.

## Independent rebuild
Code band karo. Pehle ek function khud likho, phir sample data se test karo. Ek invalid input ka test add karo. Phir upgrade mein se ek feature implement karke apna commit banao.
