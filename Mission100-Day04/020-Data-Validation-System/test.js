const assert = require("node:assert/strict");
const { validate } = require("./main");
assert.equal(validate({name:'Ravi',email:'ravi@example.com',age:21}).valid,true);
assert.equal(validate({name:'A',email:'bad',age:17}).errors.length,3);
assert.throws(()=>validate(null));
console.log("3 assertions passed");
