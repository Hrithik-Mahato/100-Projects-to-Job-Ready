const assert = require("node:assert/strict");
const { compound } = require("./main");
assert.deepEqual(compound(1000,10,2), {amount:1210,interest:210});
assert.deepEqual(compound(100,0,3), {amount:100,interest:0});
assert.throws(()=>compound(100,10,2,0));
console.log("3 assertions passed");
