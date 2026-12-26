import {test} from "node:test";
import assert from "node:assert/strict";
import { search } from "./logic.mjs";
test("case 1",()=>assert.deepEqual(search([{name:"Pen",price:20}]," PEN ",20).length,1));
test("case 2",()=>assert.deepEqual(search([{name:"Pen",price:20}],"pen",19).length,0));
test("case 3",()=>assert.deepEqual(search([],"",100).length,0));

