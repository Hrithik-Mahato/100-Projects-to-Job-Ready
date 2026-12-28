import assert from 'node:assert/strict';
import { queue } from './logic.mjs';
const items=[{id:1,priority:'low'},{id:3,priority:'high'},{id:2,priority:'high'}]; assert.deepEqual(queue(items).map(x=>x.id),[2,3,1]); assert.equal(items[0].id,1); assert.deepEqual(queue([]),[]);
console.log('3 assertions passed');

