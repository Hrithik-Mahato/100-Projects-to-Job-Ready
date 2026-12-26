# Product Filter Interface

AI-assisted learning example; student ne independently complete nahi kiya hai.

## Problem aur analogy
Budget aur naam se products dhundhne hain. Dukaan me apne budget ka samaan chunna.

## What / Why / How
What: Product Filter Interface ek chhota browser app hai. Why: budget aur naam se products dhundhne hain. How: React components aur controlled inputs aur conditional rendering se UI banate hain.

## Prerequisites aur Ubuntu setup
HTML, CSS, JavaScript functions, arrays aur Node.js 22 (supported version) ki basic knowledge. Ubuntu WSL me Node.js aur npm install hone chahiye. `node -v` aur `npm -v` check karo. Is project folder me terminal kholo.

```bash
npm install
npm run dev
```
Terminal me diya localhost URL browser me kholo. Ctrl+C se server band karo.

## File tree
```text
049-Product-Filter-Interface/
  logic.mjs
  sample.json
  App.jsx
  main.jsx
  index.html
  style.css
  package.json
  .gitignore
  test.mjs
  README.md
```

## Code step by step
1. index.html root div banata hai.
2. main.jsx React root banakar App render karta hai.
3. sample.json demo data deta hai.
4. Inputs state se controlled hain. search naam aur price dono check karta hai. Har render par found calculate hota hai. Ternary result ya empty message dikhata hai.
5. style.css layout aur spacing set karta hai.

## Sample input/output
Search Pen, budget 100: Pen: Rs 20.

## Common errors
- npm not found: Node.js Ubuntu ke andar install karo, sirf Windows me nahi.
- Module not found: npm install isi folder me chalao.
- Port busy: terminal me Vite ka naya URL dekho.
- Page blank: browser console me error dekho.

## Tests
`npm test` teen logic cases check karta hai; `npm run build` bundling check karta hai. Browser me sample steps manually try karo.

## Upgrades (abhi implemented nahi)
Beginner: CSS aur sample data badlo. Intermediate: input validation aur localStorage jodo. Advanced: backend API aur browser integration tests jodo.

## Interview questions
1. Component kya hai? Reusable UI function.
2. Props aur state me farq? Props parent se milte hain; state component ki changing memory hai.
3. controlled inputs aur conditional rendering ka is app me kya role hai? Inputs state se controlled hain. search naam aur price dono check karta hai. Har render par found calculate hota hai. Ternary result ya empty message dikhata hai.

## Independent rebuild
Empty folder se root div, React entry aur App banao. Pehle sample data render karo, phir logic function bina answer dekhe likho. Sample behavior match karo aur teen tests khud likho.

## Scope
Local learning app; reload par state reset hoti hai. Production deployment nahi hai.

