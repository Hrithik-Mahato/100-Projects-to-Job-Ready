# 020 — Data Validation System

AI-assisted learning example — independently completed work nahi.

## What / Why
Form data ki galti pakadna. School admission clerk check karta hai ki form poora hai. Is logic ko function mein rakhne se baar baar use aur test kar sakte hain.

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
function validate(data) {
  if (!data || typeof data !== 'object') throw new Error('Expected object');
  const errors = [];
  if (typeof data.name !== 'string' || data.name.trim().length < 2) errors.push('Name too short');
  if (typeof data.email !== 'string' || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) errors.push('Invalid email');
  if (!Number.isInteger(data.age) || data.age < 18 || data.age > 120) errors.push('Invalid age');
  return {valid: errors.length === 0, errors};
}
```

## How — code ko padho
`errors` khaali array se start hota hai. `typeof` data type check karta hai. Regex email ka basic format check karta hai, ownership nahi. `push` error add karta hai. `return` result caller ko deta hai. `throw new Error` galat input par execution rokta hai. `module.exports` function ko test file mein import karne deta hai. `require.main === module` ka matlab demo sirf direct run par chalega. JSON file se arguments read hote hain; `...args` unko alag function arguments banata hai.

## Sample input
```json
[
  {
    "name": "Ravi",
    "email": "ravi@example.com",
    "age": 21
  }
]
```
`node main.js sample.json` run karo.

## Expected output
```json
{
  "valid": true,
  "errors": []
}
```

## Common errors
`node` not found: Node install karke terminal restart karo. `Cannot find module`: correct folder mein jao. JSON syntax error: double quotes aur commas check karo. Invalid input: sample ke types aur ranges check karo.

## Tests
`node test.js` run karo. `assert` expected aur actual result compare karta hai. Normal, edge aur invalid cases:
```js
assert.equal(validate({name:'Ravi',email:'ravi@example.com',age:21}).valid,true);
assert.equal(validate({name:'A',email:'bad',age:17}).errors.length,3);
assert.throws(()=>validate(null));
```

## Beginner to advanced
Pehle sample change karo, phir function khud likho, phir Field-wise errors aur server-side validation add karo. Ye upgrades exercises hain, implemented nahi.

## Interview Q&A
=== kyun? Type conversion ke bina equality check.

## Independent rebuild
Phone number aur optional city validate karo. Apne teen tests likho aur output explain karo.
