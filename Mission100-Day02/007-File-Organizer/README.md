# File Organizer — Project 007

> AI-assisted learning example. Abhi ise apna independently completed project mat samjho.

## Problem / What / Why
File Organizer ka working demo banayenge. Main skill: pathlib aur file copying. Isse real software mein data aur logic manage karna seekhoge.

## Real-life analogy
School ki copies ko subject ke hisab se alag folders mein rakhna.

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
sample_files/marks.csv
sample_files/notes.txt
sample_input.txt
test_main.py
README.md
```

## Basic se working implementation
Pehle `main.py` ko padho. Function ek reusable machine hai: input leta hai, kaam karta hai, result return kar sakta hai.

```python
from pathlib import Path
import shutil

def organize(source, destination):
    source, destination = Path(source), Path(destination)
    count = 0
    for file in sorted(source.iterdir()):
        if not file.is_file():
            continue
        category = file.suffix.lower().lstrip('.') or 'other'
        folder = destination / category
        folder.mkdir(parents=True, exist_ok=True)
        target = folder / file.name
        if target.exists():
            continue
        shutil.copy2(file, target)
        count += 1
    return count

def main():
    base = Path(__file__).parent
    print('Copied:', organize(base/'sample_files', base/'organized'))

if __name__ == '__main__':
    main()
```

## Step-by-step explanation
iterdir() folder ke items deta hai. is_file() directories skip karta hai. suffix extension nikalta hai. mkdir() category folder banata hai. copy2() original ko safe rakhkar copy karta hai. Existing target skip hota hai.
`if __name__ == '__main__':` ka matlab: main.py direct run ho tabhi demo chalao; tests import karein tab demo nahi chalega.

## Sample input/output
Input: `sample_input.txt` dekho. Demo ko fresh folder mein run karo.
```text
Copied: 2
```

## Common errors
- `python` not found: Python install/PATH check karo; Ubuntu mein python3 try karo.
- FileNotFoundError: sample files ko project ke saath rakho.
- JSONDecodeError: JSON file ka syntax check karo; backup ke bina data delete mat karo.
- ValueError: input rules check karo.

## Testing
`test_main.py` mein unittest assertions expected result se actual result compare karte hain. Upar diya test command run karo. Test pass hona har possible bug ke absent hone ka proof nahi hai.

## Beginner to advanced upgrades (not implemented)
Dry-run report, recursive traversal aur collision handling add karo.

## Interview question
copy aur move mein difference? Copy original ko rakhta hai; move location badalta hai.

## Independent rebuild
Code band karo. Pehle ek function khud likho, phir sample data se test karo. Ek invalid input ka test add karo. Phir upgrade mein se ek feature implement karke apna commit banao.
