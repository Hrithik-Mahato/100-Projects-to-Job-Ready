import {test} from "node:test";
import assert from "node:assert/strict";
import { change } from "./logic.mjs";
test("case 1",()=>assert.deepEqual(change(0,1),1));
test("case 2",()=>assert.deepEqual(change(0,-1),0));
test("case 3",()=>assert.deepEqual(change(4,-1),3));

