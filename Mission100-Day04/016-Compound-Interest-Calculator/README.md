# 016 — Compound Interest Calculator

AI-assisted learning example — independently completed work nahi.

## What / Why
Bank mein paisa badhne ka hisaab. Piggy bank mein har saal interest bhi paisa ban jata hai. Is logic ko function mein rakhne se baar baar use aur test kar sakte hain.

## Setup (Windows 11 PowerShell / Ubuntu WSL)
Node.js 18+ install hona chahiye. `node --version` se check karo. VS Code mein ye folder kholo. Dono terminals mein `node main.js` aur `node test.js` same hain. External packages nahi chahiye.

## File tree
```text
main.js
test.js
sample.json
expected_output.txt
package.json
.gitignore
README.md
```

## Basic se working code
Function ko machine samjho: input do, result lo. Pehle `function double(x) { return x * 2; }` aur `double(5)` try karo. Ab actual logic:
```js
function compound(p, rate, years, n = 1) {
  if (![p, rate, years, n].every(Number.isFinite) || p < 0 || rate < 0 || years < 0 || !Number.isInteger(n) || n < 1) throw new Error('Invalid values');
  const amount = p * (1 + rate / 100 / n) ** (n * years);
  if (!Number.isFinite(amount)) throw new Error('Amount too large');
  return { amount: Number(amount.toFixed(2)), interest: Number((amount - p).toFixed(2)) };
}
```

## How — code ko padho
`rate / 100` percent ko decimal banata hai. `**` power hai. `n * years` total compounding periods hain. `toFixed(2)` do decimal tak round karta hai. `return` result caller ko deta hai. `throw new Error` galat input par execution rokta hai. `module.exports` function ko test file mein import karne deta hai. `require.main === module` ka matlab demo sirf direct run par chalega. JSON file se arguments read hote hain; `...args` unko alag function arguments banata hai.

## Sample input
```json
[
  1000,
  10,
  2,
  1
]
```
`node main.js sample.json` run karo.

## Expected output
```json
{
  "amount": 1210,
  "interest": 210
}
```

## Common errors
`node` not found: Node install karke terminal restart karo. `Cannot find module`: correct folder mein jao. JSON syntax error: double quotes aur commas check karo. Invalid input: sample ke types aur ranges check karo.

## Tests
`node test.js` run karo. `assert` expected aur actual result compare karta hai. Normal, edge aur invalid cases:
```js
assert.deepEqual(compound(1000,10,2), {amount:1210,interest:210});
assert.deepEqual(compound(100,0,3), {amount:100,interest:0});
assert.throws(()=>compound(100,10,2,0));
```

## Beginner to advanced
Pehle sample change karo, phir function khud likho, phir Monthly compounding comparison aur chart banao. Ye upgrades exercises hain, implemented nahi.

## Interview Q&A
`**` aur `*` mein kya antar hai? Power aur multiplication.

## Independent rebuild
Simple interest calculator bina code dekhe banao. Apne teen tests likho aur output explain karo.
