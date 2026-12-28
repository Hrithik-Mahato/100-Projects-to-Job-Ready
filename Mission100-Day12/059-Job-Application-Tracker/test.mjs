import assert from 'node:assert/strict';
import { updateJob } from './logic.mjs';
const s=new Map([[1,{id:1,company:'Demo',status:'applied'}]]); assert.equal(updateJob(s,1,'interview').status,'interview'); assert.equal(updateJob(s,2,'offer'),null); assert.throws(()=>updateJob(s,1,'bad'));
console.log('3 assertions passed');

