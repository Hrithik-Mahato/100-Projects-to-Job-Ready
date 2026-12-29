import test from 'node:test';
import assert from 'node:assert/strict';
import {validate} from './logic.mjs';
const sample={"name": "Asha", "phone": "9876543210"};
test('valid record',()=>assert.deepEqual(validate(sample),sample));
test('empty name rejected',()=>assert.throws(()=>validate({...sample,name:''})));
test('wrong type rejected',()=>assert.throws(()=>validate({...sample,phone:null})));
