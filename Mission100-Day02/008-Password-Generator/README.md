# Password Generator — Project 008

> AI-assisted learning example. Abhi ise apna independently completed project mat samjho.

## Problem / What / Why
Password Generator ka working demo banayenge. Main skill: secrets, string aur functions. Isse real software mein data aur logic manage karna seekhoge.

## Real-life analogy
Random lock code banane wali machine.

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
import secrets
import string

def generate(length=16):
    if length < 4:
        raise ValueError('Minimum length is 4')
    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits, '!@#$%']
    chars = [secrets.choice(group) for group in groups]
    chars += [secrets.choice(''.join(groups)) for _ in range(length-4)]
    secrets.SystemRandom().shuffle(chars)
    return ''.join(chars)

def main():
    print(generate(16))

if __name__ == '__main__':
    main()
```

## Step-by-step explanation
groups mein character categories hain. secrets.choice() secure random selection karta hai. Har group se ek character lekar baaki fill karte hain. shuffle() order badalta hai; join() list ko string banata hai.
`if __name__ == '__main__':` ka matlab: main.py direct run ho tabhi demo chalao; tests import karein tab demo nahi chalega.

## Sample input/output
Input: `sample_input.txt` dekho. Demo ko fresh folder mein run karo.
```text
A random 16-character password (har run alag ho sakta hai).
```

## Common errors
- `python` not found: Python install/PATH check karo; Ubuntu mein python3 try karo.
- FileNotFoundError: sample files ko project ke saath rakho.
- JSONDecodeError: JSON file ka syntax check karo; backup ke bina data delete mat karo.
- ValueError: input rules check karo.

## Testing
`test_main.py` mein unittest assertions expected result se actual result compare karte hain. Upar diya test command run karo. Test pass hona har possible bug ke absent hone ka proof nahi hai.

## Beginner to advanced upgrades (not implemented)
Length CLI argument aur custom symbol options add karo. Real passwords logs ya GitHub mein mat rakho.

## Interview question
random ke bajaye secrets kyun? secrets security-sensitive random values ke liye designed hai.

## Independent rebuild
Code band karo. Pehle ek function khud likho, phir sample data se test karo. Ek invalid input ka test add karo. Phir upgrade mein se ek feature implement karke apna commit banao.
