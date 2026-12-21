import assert from 'node:assert/strict';
import { lookup, describe } from './logic.mjs';
assert.equal(lookup([{city:'Chennai'}],' chennai ').city,'Chennai');assert.equal(lookup([],'x'),null);assert.equal(describe(null),'City not found');assert.equal(describe({city:'Delhi',temperature:18,condition:'Clear'}),'Delhi: 18 °C, Clear');
console.log('4 assertions passed');
