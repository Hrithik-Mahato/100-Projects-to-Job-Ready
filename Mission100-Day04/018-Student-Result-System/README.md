# 018 — Student Result System

AI-assisted learning example — independently completed work nahi.

## What / Why
Subjects ka result banana. Teacher report card mein average aur pass/fail likhta hai. Is logic ko function mein rakhne se baar baar use aur test kar sakte hain.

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
function result(marks) {
  if (!Array.isArray(marks) || !marks.length || !marks.every(m => Number.isFinite(m) && m >= 0 && m <= 100)) throw new Error('Invalid marks');
  const average = marks.reduce((a,b) => a+b,0) / marks.length;
  const passed = marks.every(m => m >= 40);
  return {average: Number(average.toFixed(2)), passed, grade: !passed ? 'F' : average >= 80 ? 'A' : average >= 60 ? 'B' : 'C'};
}
```

## How — code ko padho
`every` check karta hai ki sab marks valid hain. `reduce` sum nikalta hai. `length` subjects count hai. `? :` condition ke hisaab se value chunta hai. `return` result caller ko deta hai. `throw new Error` galat input par execution rokta hai. `module.exports` function ko test file mein import karne deta hai. `require.main === module` ka matlab demo sirf direct run par chalega. JSON file se arguments read hote hain; `...args` unko alag function arguments banata hai.

## Sample input
```json
[
  [
    80,
    70,
    90
  ]
]
```
`node main.js sample.json` run karo.

## Expected output
```json
{
  "average": 80,
  "passed": true,
  "grade": "A"
}
```

## Common errors
`node` not found: Node install karke terminal restart karo. `Cannot find module`: correct folder mein jao. JSON syntax error: double quotes aur commas check karo. Invalid input: sample ke types aur ranges check karo.

## Tests
`node test.js` run karo. `assert` expected aur actual result compare karta hai. Normal, edge aur invalid cases:
```js
assert.deepEqual(result([80,70,90]),{average:80,passed:true,grade:'A'});
assert.equal(result([100,39]).grade,'F');
assert.throws(()=>result([]));
```

## Beginner to advanced
Pehle sample change karo, phir function khud likho, phir Subject names aur weighted average add karo. Ye upgrades exercises hain, implemented nahi.

## Interview Q&A
every aur some ka difference? Sab vs kam se kam ek.

## Independent rebuild
If-else se grade logic dobara likho. Apne teen tests likho aur output explain karo.
