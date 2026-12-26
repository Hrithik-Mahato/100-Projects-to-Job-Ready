# Student Profile Directory

AI-assisted learning example; student ne independently complete nahi kiya hai.

## Problem aur analogy
Students ki profile cards dikhani hain. School ke ID cards jaise.

## What / Why / How
What: Student Profile Directory ek chhota browser app hai. Why: students ki profile cards dikhani hain. How: React components aur props aur reusable components se UI banate hain.

## Prerequisites aur Ubuntu setup
HTML, CSS, JavaScript functions, arrays aur Node.js 22 (supported version) ki basic knowledge. Ubuntu WSL me Node.js aur npm install hone chahiye. `node -v` aur `npm -v` check karo. Is project folder me terminal kholo.

```bash
npm install
npm run dev
```
Terminal me diya localhost URL browser me kholo. Ctrl+C se server band karo.

## File tree
```text
047-Student-Profile-Directory/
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
4. initials naam ke pehle letters nikalta hai. map har student ke liye Profile banata hai. student prop card ko data deta hai. key React ko card pehchanne me help karti hai.
5. style.css layout aur spacing set karta hai.

## Sample input/output
Asha Rao ka card AR aur Python dikhata hai.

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
3. props aur reusable components ka is app me kya role hai? initials naam ke pehle letters nikalta hai. map har student ke liye Profile banata hai. student prop card ko data deta hai. key React ko card pehchanne me help karti hai.

## Independent rebuild
Empty folder se root div, React entry aur App banao. Pehle sample data render karo, phir logic function bina answer dekhe likho. Sample behavior match karo aur teen tests khud likho.

## Scope
Local learning app; reload par state reset hoti hai. Production deployment nahi hai.

