const assert = require("node:assert/strict");
const { search } = require("./main");
const data=[{name:'Blue Pen',price:15},{name:'Book',price:60}];
assert.deepEqual(search(data,' PEN ',20),[data[0]]);
assert.deepEqual(search(data,'xyz',100),[]);
assert.throws(()=>search(data,'pen',-1));
console.log("3 assertions passed");
