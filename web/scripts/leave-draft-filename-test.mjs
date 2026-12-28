import assert from "node:assert/strict";
import { buildLeaveDraftFilename } from "../src/leaveDraftFilename.ts";

assert.equal(buildLeaveDraftFilename(), "leave-application-draft.txt");
assert.equal(buildLeaveDraftFilename(" School / Office: Leave "), "School-Office-Leave.txt");
assert.equal(buildLeaveDraftFilename("বাংলা আবেদন"), "বাংলা-আবেদন.txt");
assert.equal(buildLeaveDraftFilename("../../private\\draft"), "private-draft.txt");
assert.equal(buildLeaveDraftFilename("x".repeat(120)), `${"x".repeat(80)}.txt`);
assert.equal(buildLeaveDraftFilename("..."), "leave-application-draft.txt");
assert.equal(buildLeaveDraftFilename("draft" + String.fromCharCode(0) + "safe"), "draft-safe.txt");
assert.throws(() => buildLeaveDraftFilename(42), /valid export filename/);
console.log("Leave draft filename tests passed.");
