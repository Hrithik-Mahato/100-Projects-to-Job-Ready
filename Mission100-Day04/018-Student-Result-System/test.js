const assert = require("node:assert/strict");
const { result } = require("./main");
assert.deepEqual(result([80,70,90]),{average:80,passed:true,grade:'A'});
assert.equal(result([100,39]).grade,'F');
assert.throws(()=>result([]));
console.log("3 assertions passed");
