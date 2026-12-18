# Quiz Application — Project 009

> AI-assisted learning example. Abhi ise apna independently completed project mat samjho.

## Problem / What / Why
Quiz Application ka working demo banayenge. Main skill: JSON, loops aur scoring. Isse real software mein data aur logic manage karna seekhoge.

## Real-life analogy
Teacher ki question sheet aur marks checking machine.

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
questions.json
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

def score(questions, answers):
    if len(questions) != len(answers):
        raise ValueError('Answer count mismatch')
    return sum(q['answer'].strip().casefold() == a.strip().casefold() for q,a in zip(questions, answers))

def main():
    questions = json.loads(Path(__file__).with_name('questions.json').read_text(encoding='utf-8'))
    answers = [input(q['question']+' ') for q in questions]
    print(f'Score: {score(questions, answers)}/{len(questions)}')

if __name__ == '__main__':
    main()
```

## Step-by-step explanation
JSON se question list load hoti hai. input() answer leta hai. zip() question aur answer pair karta hai. strip() spaces hatata hai aur casefold() case-insensitive comparison karta hai. sum() correct answers count karta hai.
`if __name__ == '__main__':` ka matlab: main.py direct run ho tabhi demo chalao; tests import karein tab demo nahi chalega.

## Sample input/output
Input: `sample_input.txt` dekho. Demo ko fresh folder mein run karo.
```text
Score: 2/2
```

## Common errors
- `python` not found: Python install/PATH check karo; Ubuntu mein python3 try karo.
- FileNotFoundError: sample files ko project ke saath rakho.
- JSONDecodeError: JSON file ka syntax check karo; backup ke bina data delete mat karo.
- ValueError: input rules check karo.

## Testing
`test_main.py` mein unittest assertions expected result se actual result compare karte hain. Upar diya test command run karo. Test pass hona har possible bug ke absent hone ka proof nahi hai.

## Beginner to advanced upgrades (not implemented)
Multiple choice, randomized questions aur score history add karo.

## Interview question
zip() kya karta hai? Do iterables ke corresponding items ko pair karta hai.

## Independent rebuild
Code band karo. Pehle ek function khud likho, phir sample data se test karo. Ek invalid input ka test add karo. Phir upgrade mein se ek feature implement karke apna commit banao.
