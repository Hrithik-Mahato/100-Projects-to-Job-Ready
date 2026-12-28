# 059 — Job Application Tracker

**AI-assisted learning example.** Ye independently student-completed project nahi hai.

## Problem aur analogy
Job applications add aur status update karna. Socho Job search ki notebook.

## What / Why / How
What: Express HTTP API. Why: client ko data bhejne aur lene ka fixed rasta chahiye. How: request route par aati hai, JavaScript logic data process karta hai aur JSON response bhejta hai.

## Prerequisites
JavaScript functions, objects, Map, HTTP GET/POST; Ubuntu WSL mein Node.js 22+ aur npm.

## File tree
```text
.gitignore
README.md
app.mjs
http-test.mjs
logic.mjs
package.json
sample.json
server.mjs
test.mjs
```

## Ubuntu setup
```bash
node -v
npm -v
npm install
npm start
```
Doosre terminal mein isi folder se:
```bash
curl -i -X POST -H 'Content-Type: application/json' -d @sample.json http://127.0.0.1:3000/jobs
```
Server band karne ke liye Ctrl+C.

## Code step by step
1. `server.mjs` createApp call karke local port 3000 par server start karta hai.
2. `app.mjs` Express app aur Map banata hai. express.json incoming JSON ko object banata hai.
3. POST naya ID banata hai. PATCH status check karke object copy karta hai. DELETE Map se record hatata hai.
4. `logic.mjs` ka `updateJob` function alag rakha hai taki bina server ke test kar sakein.
5. Unknown route 404 deta hai; invalid request error middleware se 400 deta hai.

## Sample input/output
Request: `POST /jobs`
```json
{"company":"Demo"}
```
Expected fresh-server response:
```json
{"id":1,"company":"Demo","status":"applied"}
```

## Common errors
- Cannot find package express: npm install chalao.
- EADDRINUSE: purana server Ctrl+C se band karo.
- 400: JSON format aur required fields check karo.
- Connection refused: server start hai ya nahi dekho.

## Tests
`npm test` logic ki 3 assertions chalata hai. `npm run test:http` actual Express server ko temporary port par start karke response status, JSON aur missing route check karta hai. HTTP tests ke liye Express install hona chahiye.

## Upgrades
Beginner: sample input badlo aur curl se check karo. Intermediate: SQLite mein records save karo (logger ke liye log file). Advanced: authentication, request limits, structured error classes aur deployment tests add karo.

## Interview questions
- Express kya hai? Node.js par HTTP routes aur middleware banane ka framework.
- `updateJob` ko alag kyun rakha? Logic ko independently test karne ke liye.
- 404 aur 400 mein farak? Resource nahi mila vs request invalid hai.

## Independent rebuild
README ka problem padho, code band karo. Pehle `updateJob` function likho, phir route aur sample request banao. Tests run karo aur apni learning note likho.

## Limits
Local educational demo; Map data restart par reset hota hai. Authentication, production security aur deployment included nahi hain. URL redirect demo public internet par deploy na karo; abuse prevention chahiye. Logger local-only hai.

