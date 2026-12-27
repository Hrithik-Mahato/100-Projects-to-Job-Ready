# 51 — User Directory
AI-assisted learning example; student ka independently completed work nahi.

## Problem aur analogy
Users ko API se lao aur naam se filter karo. Socho School ki phone diary: information maangne par register se jawab milta hai.
## What / Why / How
React screen banata hai; HTTP API data deti hai. Dono alag rakhne se UI aur server ko alag test kar sakte hain. Yeh local demo API hai, live public service nahi.
## Prerequisites
HTML, JS arrays, functions, promises, React useState; Ubuntu WSL, Node 22 aur npm.
## File tree
```text
051-User-Directory/
  sample.json
  logic.mjs
  api.mjs
  package.json
  vite.config.mjs
  index.html
  main.jsx
  style.css
  .gitignore
  App.jsx
  server.mjs
  test.mjs
  README.md
```
## Ubuntu setup
Project folder mein terminal kholo. `node -v` aur `npm -v` check karo.
```bash
npm install
npm run api
```
Doosre terminal mein isi folder se `npm run dev` chalao. Browser mein Vite ka URL kholo. Dono terminal Ctrl+C se band karo.
## Code step by step
1. sample.json mein demo records hain: [{"name": "Asha", "email": "asha@example.test"}, {"name": "Ravi", "email": "ravi@example.test"}].
2. server.mjs Node HTTP server banata hai. GET /api/users JSON records deta hai; fail=1 par 503 deta hai.
3. vite.config.mjs /api request ko port 3001 tak bhejta hai.
4. api.mjs fetch se response leta hai. HTTP error par throw karta hai, warna JSON parse karta hai.
5. main.jsx React ko root div mein mount karta hai. App.jsx useState mein rows, input, error aur loading rakhta hai. useEffect pehli request chalata hai. load mein sequence number purane response ko ignore karta hai.
6. logic.mjs ka function: `export const select=(rows,q)=>rows.filter(x=>x.name.toLowerCase().includes(q.toLowerCase()));`. UI isi function se result nikalti hai. Users ko API se lao aur naam se filter karo.
7. style.css spacing aur colors set karta hai.
## Sample input/output
Asha search karne par Asha ka email dikhega.
## Common errors
Connection refused: API terminal start karo. Port busy: purana server band karo. Module not found: npm install karo. HTTP 503: Retry dabao.
## Tests
`npm test` (ya `node --test test.mjs`) se normal, edge aur real local HTTP request test karo. `npm run build` se JSX build check karo. Browser mein sample input try karo.
## Upgrades
Beginner: sample data badlo. Intermediate: sorting aur empty state add karo. Advanced: real API/database, authentication aur browser tests add karo. Yeh upgrades abhi implemented nahi hain.
## Interview questions
- fetch aur response.json alag kyun? Pehla HTTP response, doosra body parse karta hai.
- useEffect kyun? Render ke bahar network request chalane ke liye.
- HTTP 503 kya hai? Service abhi available nahi.
- select function ka output kya hai? logic.mjs aur test.mjs dekhkar samjhao.
## Independent rebuild
README padhkar files band karo. Pehle server aur sample data banao, curl se GET check karo, phir React UI aur loading/error state banao. Tests bina solution copy kiye likho.
