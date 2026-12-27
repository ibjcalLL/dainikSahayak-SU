import assert from "node:assert/strict";
import {
  LEAVE_DRAFT_HISTORY_LIMIT,
  createLeaveDraftHistory,
  redoLeaveDraftHistory,
  undoLeaveDraftHistory,
  updateLeaveDraftHistory
} from "../src/leaveDraftHistory.ts";

let history = createLeaveDraftHistory("প্রথম খসড়া");
history = updateLeaveDraftHistory(history, "Edited draft");
history = updateLeaveDraftHistory(history, "Revised draft");
assert.equal(history.present, "Revised draft");
assert.equal(undoLeaveDraftHistory(history).present, "Edited draft");
history = undoLeaveDraftHistory(history);
assert.equal(redoLeaveDraftHistory(history).present, "Revised draft");
history = redoLeaveDraftHistory(history);
assert.equal(history.present, "Revised draft");

const unchanged = updateLeaveDraftHistory(history, "Revised draft");
assert.equal(unchanged.present, history.present, "no-op edits must not change the present revision");
const branched = updateLeaveDraftHistory(undoLeaveDraftHistory(history), "New branch");
assert.deepEqual(branched.future, [], "new edits must discard the redo branch");
assert.equal(undoLeaveDraftHistory(createLeaveDraftHistory("only")).present, "only");

let bounded = createLeaveDraftHistory("start");
for (let index = 0; index < LEAVE_DRAFT_HISTORY_LIMIT + 5; index += 1) {
  bounded = updateLeaveDraftHistory(bounded, `revision-${index}`);
}
assert.equal(bounded.past.length, LEAVE_DRAFT_HISTORY_LIMIT);
assert.equal(bounded.present, "revision-24");

const oversized = { past: Array.from({ length: 50 }, (_, i) => `p${i}`), present: "current", future: Array.from({ length: 50 }, (_, i) => `f${i}`) };
const undone = undoLeaveDraftHistory(oversized);
assert.equal(undone.past.length, LEAVE_DRAFT_HISTORY_LIMIT - 1);
assert.equal(undone.future.length, LEAVE_DRAFT_HISTORY_LIMIT);
assert.equal(undone.present, "p49");
assert.equal(redoLeaveDraftHistory(undone).present, "current");
assert.throws(() => updateLeaveDraftHistory({ past: [], present: "x", future: [] }, null), /must be a string/);
assert.throws(() => undoLeaveDraftHistory({ past: ["ok", , "bad"], present: "x", future: [] }), /invalid revision/);
let getterCalled = false;
const accessorHistory = { past: [], future: [] };
Object.defineProperty(accessorHistory, "present", { enumerable: true, get() { getterCalled = true; return "unsafe"; } });
assert.throws(() => undoLeaveDraftHistory(accessorHistory), /invalid/);
assert.equal(getterCalled, false);
console.log("Leave draft version recovery tests passed.");
