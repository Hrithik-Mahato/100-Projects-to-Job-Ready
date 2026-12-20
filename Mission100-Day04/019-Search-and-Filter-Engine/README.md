# 019 — Search and Filter Engine

AI-assisted learning example — independently completed work nahi.

## What / Why
Products ko naam aur budget se khojna. Library mein sirf matching books chunte ho. Is logic ko function mein rakhne se baar baar use aur test kar sakte hain.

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
function search(products, query, maxPrice) {
  if (!Array.isArray(products) || typeof query !== 'string' || !Number.isFinite(maxPrice) || maxPrice < 0) throw new Error('Invalid search');
  const q = query.trim().toLowerCase();
  return products.filter(p => p.name.toLowerCase().includes(q) && p.price <= maxPrice);
}
```

## How — code ko padho
`trim` extra spaces hatata hai. `toLowerCase` case difference hatata hai. `includes` substring check karta hai. `filter` sirf matching objects ka naya array banata hai. `return` result caller ko deta hai. `throw new Error` galat input par execution rokta hai. `module.exports` function ko test file mein import karne deta hai. `require.main === module` ka matlab demo sirf direct run par chalega. JSON file se arguments read hote hain; `...args` unko alag function arguments banata hai.

## Sample input
```json
[
  [
    {
      "name": "Blue Pen",
      "price": 15
    },
    {
      "name": "Red Pen",
      "price": 25
    },
    {
      "name": "Book",
      "price": 60
    }
  ],
  " PEN ",
  20
]
```
`node main.js sample.json` run karo.

## Expected output
```json
[
  {
    "name": "Blue Pen",
    "price": 15
  }
]
```

## Common errors
`node` not found: Node install karke terminal restart karo. `Cannot find module`: correct folder mein jao. JSON syntax error: double quotes aur commas check karo. Invalid input: sample ke types aur ranges check karo.

## Tests
`node test.js` run karo. `assert` expected aur actual result compare karta hai. Normal, edge aur invalid cases:
```js
const data=[{name:'Blue Pen',price:15},{name:'Book',price:60}];
assert.deepEqual(search(data,' PEN ',20),[data[0]]);
assert.deepEqual(search(data,'xyz',100),[]);
assert.throws(()=>search(data,'pen',-1));
```

## Beginner to advanced
Pehle sample change karo, phir function khud likho, phir Category, sorting aur pagination add karo. Ye upgrades exercises hain, implemented nahi.

## Interview Q&A
filter aur map ka difference? Filter chunta hai, map badalta hai.

## Independent rebuild
Students ko name aur marks se filter karo. Apne teen tests likho aur output explain karo.
