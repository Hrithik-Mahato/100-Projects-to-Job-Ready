const assert = require("node:assert/strict");
const { cartTotal } = require("./main");
assert.equal(cartTotal([{pricePaise:1500,qty:2}]),3000);
assert.equal(cartTotal([]),0);
assert.throws(()=>cartTotal([{pricePaise:10,qty:0}]));
console.log("3 assertions passed");
