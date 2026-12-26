import {test} from "node:test";
import assert from "node:assert/strict";
import { initials } from "./logic.mjs";
test("case 1",()=>assert.deepEqual(initials("Asha Rao"),"AR"));
test("case 2",()=>assert.deepEqual(initials(" Ravi "),"R"));
test("case 3",()=>assert.deepEqual(initials(""),""));

