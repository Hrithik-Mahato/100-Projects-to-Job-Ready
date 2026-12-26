import {test} from "node:test";
import assert from "node:assert/strict";
import { toggle } from "./logic.mjs";
test("case 1",()=>assert.deepEqual(toggle([{id:1,done:false}],1)[0].done,true));
test("case 2",()=>assert.deepEqual(toggle([{id:1,done:true}],1)[0].done,false));
test("case 3",()=>assert.deepEqual(toggle([{id:1,done:false}],2)[0].done,false));

