import assert from 'node:assert/strict';
import { add, toggle, remove } from './logic.mjs';
assert.equal(add([], ' Read ')[0].text,'Read');assert.throws(()=>add([], ' '));assert.equal(toggle([{done:false}],0)[0].done,true);assert.deepEqual(remove([1,2],0),[2]);
console.log('4 assertions passed');
