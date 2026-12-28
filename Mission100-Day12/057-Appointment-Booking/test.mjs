import assert from 'node:assert/strict';
import { book } from './logic.mjs';
const s=new Map(); assert.equal(book(s,'10:00','Asha'),true); assert.equal(book(s,'10:00','Ravi'),false); assert.throws(()=>book(s,'99:00','Asha'));
console.log('3 assertions passed');

