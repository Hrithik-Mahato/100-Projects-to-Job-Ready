import assert from 'node:assert/strict';
import { logEntry } from './logic.mjs';
assert.deepEqual(logEntry('GET','/ping',200,10,15),{method:'GET',path:'/ping',status:200,durationMs:5}); assert.equal(logEntry('GET','/',404,10,8).durationMs,0); assert.equal(logEntry('POST','/',201,0,1).status,201);
console.log('3 assertions passed');

