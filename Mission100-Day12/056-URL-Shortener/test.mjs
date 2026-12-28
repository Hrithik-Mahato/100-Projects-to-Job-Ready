import assert from 'node:assert/strict';
import { shorten } from './logic.mjs';
const s=new Map(); assert.equal(shorten(s,'https://example.com'),'1'); assert.equal(s.get('1'),'https://example.com/'); assert.throws(()=>shorten(s,'file:///tmp/a'));
console.log('3 assertions passed');

