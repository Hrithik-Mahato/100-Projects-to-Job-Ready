import {test} from "node:test";
import assert from "node:assert/strict";
import { progress, advance } from "./logic.mjs";
test("case 1",()=>assert.deepEqual(progress([{done:3,total:10}]),30));
test("case 2",()=>assert.deepEqual(progress([]),0));
test("case 3",()=>assert.deepEqual(advance([{id:1,done:2,total:2}],1)[0].done,2));

