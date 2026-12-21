import assert from 'node:assert/strict';
import { remaining, duration, format } from './logic.mjs';
assert.equal(remaining(2000,500),2);assert.equal(remaining(1000,2000),0);assert.throws(()=>duration(0));assert.equal(format(65),'01:05');
console.log('4 assertions passed');
