import assert from "node:assert/strict";
import { countLeaveDraftCodePoints, isLeaveDraftWithinLimit, LEAVE_DRAFT_MAX_CODE_POINTS } from "../src/leaveDraftLength.ts";

assert.equal(countLeaveDraftCodePoints("বাংলা"), 5);
assert.equal(countLeaveDraftCodePoints("A😀B"), 3);
assert.equal(countLeaveDraftCodePoints("ক\u09be"), 2, "combining marks are counted as code points");
assert.equal(isLeaveDraftWithinLimit("x".repeat(LEAVE_DRAFT_MAX_CODE_POINTS)), true);
assert.equal(isLeaveDraftWithinLimit("x".repeat(LEAVE_DRAFT_MAX_CODE_POINTS + 1)), false);
assert.throws(() => countLeaveDraftCodePoints(null), /must be a string/);
console.log("Leave draft length tests passed.");
