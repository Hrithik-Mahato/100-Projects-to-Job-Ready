import assert from 'node:assert/strict';
import { add, total, money } from './logic.mjs';
assert.equal(total([{amount:100},{amount:200}]),300);assert.equal(add([],'Tea',12.5)[0].amount,1250);assert.throws(()=>add([],'Tea',-1));assert.equal(money(1250),'₹12.50');
console.log('4 assertions passed');
