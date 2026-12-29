import test from 'node:test';
import assert from 'node:assert/strict';
import {validate} from './logic.mjs';
const sample={"category": "Food", "amount": 120};
test('valid record',()=>assert.deepEqual(validate(sample),sample));
test('empty name rejected',()=>assert.throws(()=>validate({...sample,category:''})));
test('wrong type rejected',()=>assert.throws(()=>validate({...sample,amount:null})));
