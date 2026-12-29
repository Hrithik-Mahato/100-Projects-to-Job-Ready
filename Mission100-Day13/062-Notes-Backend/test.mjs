import test from 'node:test';
import assert from 'node:assert/strict';
import {validate} from './logic.mjs';
const sample={"title": "Linux", "body": "Practice grep"};
test('valid record',()=>assert.deepEqual(validate(sample),sample));
test('empty name rejected',()=>assert.throws(()=>validate({...sample,title:''})));
test('wrong type rejected',()=>assert.throws(()=>validate({...sample,body:null})));
