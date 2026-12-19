# Personal Portfolio

AI-assisted learning example — independently completed work nahi hai.

## Problem / What / Why
Apne skills aur projects ko ek digital visiting card par dikhana. HTML structure banata hai aur CSS usko readable aur responsive banata hai.

## Story
School exhibition mein apna poster lagana.

## Prerequisites
Browser, VS Code optional; Python 3 sirf tests ya local server ke liye. Koi npm package nahi.

## File tree
```text
011-Personal-Portfolio/
  index.html
  style.css
  README.md
  test_structure.py
  .gitignore
```

## Run
Windows 11: folder mein index.html double click karo. PowerShell mein optional `python -m http.server 8000`. Ubuntu WSL mein `python3 -m http.server 8000` chalao. Windows browser mein http://localhost:8000 kholo. Server band karne ke liye Ctrl+C.

## Basic to working code
1. `<!doctype html>` browser ko modern HTML mode batata hai.
2. `head` mein title, viewport aur stylesheet link hain. Viewport mobile width ko respect karta hai.
3. `body` mein visible content hai. Pehle sirf `<h1>Hello</h1>` try karo.
4. section, article aur nav page ko meaningful parts mein divide karte hain. href="#projects" same page ke section par le jata hai.
5. CSS mein `box-sizing` padding ko width mein include karta hai. `max-width` content ko bahut wide hone se rokta hai. `gap` cards ke beech space deta hai. Media query 480px tak single-column layout banati hai.
6. Tab key se links aur controls check karo; focus outline location batati hai.

## Sample input / expected output
Input: index.html browser mein kholo; demo content HTML mein diya hai. Projects link click karne par learning projects section dikhega.

## Common errors
CSS missing? style.css ka spelling aur same folder check karo. Mobile layout wrong? viewport tag check karo. Port busy? 8001 use karo.

## Tests
Windows: `python -m unittest -v test_structure`
Ubuntu: `python3 -m unittest -v test_structure`
Browser mein 375px aur 1280px widths check karo. Tab navigation aur links/form behavior manually verify karo.

## Advanced upgrade (not implemented)
Apne independently rebuilt project ka link aur accessible screenshot add karo.

## Interview
Semantic HTML kya hai? Meaningful tags jo content ka role batate hain.

## Independent rebuild
Blank folder se HTML skeleton banao, CSS link karo, phir bina original code dekhe content aur responsive layout recreate karo. Ek naya section add karo aur tests run karo.
