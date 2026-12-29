import assert from "node:assert/strict";
import { DEFAULT_CENTRAL_COMMAND_MODE, validateCentralCommandMode } from "../src/centralCommandMode.ts";
assert.equal(DEFAULT_CENTRAL_COMMAND_MODE, "voice");
for (const mode of ["voice", "text", "manual"]) assert.equal(validateCentralCommandMode(mode), mode);
for (const invalid of ["", "Voice", "speech", null, {}, 1]) assert.equal(validateCentralCommandMode(invalid), "voice");
console.log("central command mode contract: passed");
