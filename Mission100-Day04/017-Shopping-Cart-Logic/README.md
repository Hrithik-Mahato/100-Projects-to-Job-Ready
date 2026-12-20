# 017 — Shopping Cart Logic

AI-assisted learning example — independently completed work nahi.

## What / Why
Cart ka total nikalna. Dukaan ki tokri mein har item ka price aur quantity hai. Is logic ko function mein rakhne se baar baar use aur test kar sakte hain.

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
function cartTotal(items) {
  if (!Array.isArray(items)) throw new Error('Expected array');
  return items.reduce((total, item) => {
    if (!Number.isSafeInteger(item.pricePaise) || item.pricePaise < 0 || !Number.isSafeInteger(item.qty) || item.qty < 1) throw new Error('Invalid item');
    const next = total + item.pricePaise * item.qty;
    if (!Number.isSafeInteger(next)) throw new Error('Total too large');
    return next;
  }, 0);
}
```

## How — code ko padho
`items` array hai. Har item object hai. `reduce` total ko 0 se shuru karke har item ka price times quantity jodta hai. Paise integer mein rakhne se decimal rounding ki problem kam hoti hai. `return` result caller ko deta hai. `throw new Error` galat input par execution rokta hai. `module.exports` function ko test file mein import karne deta hai. `require.main === module` ka matlab demo sirf direct run par chalega. JSON file se arguments read hote hain; `...args` unko alag function arguments banata hai.

## Sample input
```json
[
  [
    {
      "name": "Pen",
      "pricePaise": 1500,
      "qty": 2
    },
    {
      "name": "Book",
      "pricePaise": 6000,
      "qty": 1
    }
  ]
]
```
`node main.js sample.json` run karo.

## Expected output
```json
9000
```

## Common errors
`node` not found: Node install karke terminal restart karo. `Cannot find module`: correct folder mein jao. JSON syntax error: double quotes aur commas check karo. Invalid input: sample ke types aur ranges check karo.

## Tests
`node test.js` run karo. `assert` expected aur actual result compare karta hai. Normal, edge aur invalid cases:
```js
assert.equal(cartTotal([{pricePaise:1500,qty:2}]),3000);
assert.equal(cartTotal([]),0);
assert.throws(()=>cartTotal([{pricePaise:10,qty:0}]));
```

## Beginner to advanced
Pehle sample change karo, phir function khud likho, phir Discount, tax aur stock validation add karo. Ye upgrades exercises hain, implemented nahi.

## Interview Q&A
reduce ka initial value kyun? Empty cart ka total zero rakhne ke liye.

## Independent rebuild
Teen items ka cart aur remove operation banao. Apne teen tests likho aur output explain karo.
