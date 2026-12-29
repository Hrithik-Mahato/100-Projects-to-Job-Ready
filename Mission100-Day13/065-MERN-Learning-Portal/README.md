# 065 — MERN Learning Portal

**AI-assisted learning example — independently completed student work nahi hai.**

## Problem, analogy, what/why/how
React se lessons add karo aur complete mark karo. Socho School lesson checklist hai. Har entry ek document hai; documents ka group collection hai. Express request leta hai, validate function galat input rokta hai, database record save karta hai. Server restart ke baad bhi data reh sakta hai.

## Prerequisites aur Ubuntu setup
JavaScript objects, async/await, terminal, Node.js 22, npm, Docker Engine aur Compose plugin. Docker Desktop WSL integration ya Ubuntu Docker Engine pehle setup karo. Internet pehli install ke liye chahiye.

```bash
npm install
docker compose up -d
npm start
```
MongoDB ready hone ke baad server start karo. Local MongoDB pehle se chal raha hai to compose ki zarurat nahi. Ek samay ek project run karo. Local demo mein database authentication nahi hai; public network par expose mat karo.

## File tree
```text
  .gitignore
  app.mjs
  compose.yaml
  db.mjs
  http-test.mjs
  index.html
  logic.mjs
  main.jsx
  package.json
  sample.json
  server.mjs
  style.css
  test.mjs
  vite.config.mjs
  README.md
```

## Code step by step
1. `logic.mjs`: input object check karo, `title` aur `done` nikalo. Galat type par Error throw karo. Sirf allowed fields return karo.
2. `db.mjs`: database se connect karo. list records padhta hai, add naya document banata hai, update ID se record badalta hai, remove delete karta hai.
3. `app.mjs`: express.json body padhta hai. GET list, POST create, PUT replace allowed fields, DELETE remove. Invalid ID ya body par 400, missing record par 404.
4. `server.mjs`: store ko app mein inject karo aur localhost port 3000 par suno.
5. React state list ko screen par dikhati hai. Checkbox PUT bhejta hai; refresh database se nayi list lata hai.

## Sample input/output
```bash
curl -X POST http://127.0.0.1:3000/api/lessons -H 'Content-Type: application/json' -d @sample.json
curl http://127.0.0.1:3000/api/lessons
```
POST expected 201: `{"title": "MongoDB", "done": false, "_id": "<generated id>"}`. GET expected 200: documents ki array. ID copy karke PUT aur DELETE mein use karo.

Doosre terminal mein `npm run dev` chalao aur Vite ka localhost URL kholo. Lesson add karo, checkbox tick karo aur reload karke persistence dekho.

## Common errors
- ECONNREFUSED: MongoDB start hua ya nahi dekho: `docker compose logs mongo`.
- EADDRINUSE: purana server Ctrl+C se band karo.
- Cannot find package: npm install chalao.
- 400: sample.json ke types dekho.

## Tests
`npm test` teen validation tests chalata hai. `npm run test:http` Express ke routes ko fake store ke saath check karta hai. Real DB smoke test: sample POST, GET, server restart, GET, PUT, DELETE. Fake store DB ka replacement nahi hai.

## Upgrades
Beginner: ek aur sample add karo. Intermediate: search aur pagination banao. Advanced: authentication, indexes, real database integration tests aur deployment security add karo.

## Interview questions
- Document aur collection kya hain? Ek record aur records ka group.
- Validation kyun? Galat data save hone se rokne ke liye.
- ObjectId kya hai? Document ki unique identity.
- React aur Express kaise connect hote hain? HTTP JSON requests se.

## Independent rebuild
Code band karo. Pehle validate function likho, phir GET aur POST, phir update/delete. Sample se test karo. React state list ko screen par dikhati hai. Checkbox PUT bhejta hai; refresh database se nayi list lata hai. Apne changes aur errors journal mein likho.

Stop: Ctrl+C, phir `docker compose down` (volume preserve hota hai).
