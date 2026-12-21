import assert from 'node:assert/strict';
import { add, remove, decode } from './logic.mjs';
assert.deepEqual(add([],' hi '),['hi']);assert.throws(()=>add([],' '));assert.deepEqual(decode('bad',['fallback']),['fallback']);assert.deepEqual(remove(['a','b'],0),['b']);
console.log('4 assertions passed');
