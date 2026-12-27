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
assert.equal(unchanged, history, "no-op edits must not create history entries");
const branched = updateLeaveDraftHistory(undoLeaveDraftHistory(history), "New branch");
assert.deepEqual(branched.future, [], "new edits must discard the redo branch");
assert.equal(undoLeaveDraftHistory(createLeaveDraftHistory("only")).present, "only");

let bounded = createLeaveDraftHistory("start");
for (let index = 0; index < LEAVE_DRAFT_HISTORY_LIMIT + 5; index += 1) {
  bounded = updateLeaveDraftHistory(bounded, `revision-${index}`);
}
assert.equal(bounded.past.length, LEAVE_DRAFT_HISTORY_LIMIT);
assert.equal(bounded.present, "revision-24");
console.log("Leave draft version recovery tests passed.");
