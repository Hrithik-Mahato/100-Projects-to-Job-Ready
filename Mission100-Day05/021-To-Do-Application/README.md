# 021 To Do Application

AI-assisted learning example — independently completed work nahi hai.

## Problem / What / Why
Task list browser mein banana hai. School diary mein homework tick karne jaisa. HTML structure deta hai, CSS design aur JS interaction. DOM browser ke elements ka tree hai.

## Setup
Windows 11 PowerShell: `python -m http.server 8000`.
Ubuntu WSL: `python3 -m http.server 8000`.
Pehle terminal mein isi project folder mein cd karo. Browser mein http://localhost:8000 kholo. Python 3 server ke liye, Node.js 18+ tests ke liye; npm dependencies nahi hain. Server Ctrl+C se band karo.

## Files
- index.html: form, input, status, list
- style.css: layout
- logic.mjs: reusable functions
- app.mjs: DOM events aur rendering
- sample.json: demo data
- test.mjs: four assertions
- package.json: test command
- .gitignore: Git exclusions

## Basic experiment
Browser console mein `document.querySelector('h1').textContent` run karo. Heading milegi. `document.querySelector('h1').textContent = 'Hello'` try karo; screen change hogi, source file nahi.

## Code kaise kaam karta hai
1. index.html form aur labels banata hai. type=module se imports allowed hote hain.
2. app.mjs querySelector se elements pakadta hai. fetch sample JSON load karta hai.
3. add() trim se blank task rokta hai; spread naya array banata hai. toggle() map se selected task badalta hai; remove() filter se hata deta hai. render() har task ke liye li aur buttons banata hai.
4. onsubmit mein preventDefault page reload rokta hai. User input field.value se milta hai.
5. CSS padding space aur max-width layout control karta hai.

## Sample input / output
Revise Bash initially dikhega; Read add karo, Toggle se tick aur Delete se remove.

## Common errors
- file:// se module/fetch error: HTTP server use karo.
- Port busy: 8001 use karo aur URL badlo.
- null element: HTML id aur selector match karo.
- Node not found: Node install karo, terminal restart karo.

## Tests
`node test.mjs` ya `npm test`: expected `4 assertions passed`. Ye logic tests hain; browser mein sample steps manually check karo.

## Beginner to advanced
Pehle static HTML banao, phir ek event jodo, phir logic function alag karo. Next upgrade (not implemented): Page refresh par tasks reset honge; localStorage add karo.

## Interview questions
Q: DOM kya hai? A: Browser mein document ka object tree.
Q: preventDefault kyun? A: Form ka default navigation/reload rokne ke liye.
Q: Logic aur UI alag kyun? A: Logic independently test aur reuse kar sakte hain.

## Independent rebuild
README padhkar files band karo. Khud form, ek function aur render step likho. Sample output match karo, phir ek invalid input test add karo.
