import assert from "node:assert/strict";
import { buildLocalTaskExport } from "../src/localTaskExport.ts";

const exported = buildLocalTaskExport([
  { id: 1, title: "Pay bill", completed: false, internalToken: "must-not-leak" },
  { id: 2, title: "Call office", completed: true },
], "2026-12-27T05:30:00.000Z");
assert.equal(exported.format, "dainik-sahayak-local-task-export");
assert.equal(exported.version, 1);
assert.equal(exported.taskCount, 2);
assert.deepEqual(exported.tasks, [
  { id: 1, title: "Pay bill", completed: false },
  { id: 2, title: "Call office", completed: true },
]);
assert.equal(JSON.stringify(exported).includes("must-not-leak"), false, "unapproved task fields are not exported");
assert.throws(() => buildLocalTaskExport([], "not-a-date"), /timestamp/);
assert.throws(() => buildLocalTaskExport([], "2026-01-01"), /timestamp/, "timestamps must use canonical ISO format");
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "same", completed: false }, { id: 1, title: "duplicate", completed: true }]), /invalid task/, "duplicate task IDs are rejected");
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "unsafe" + String.fromCharCode(0x202e), completed: false }]), /invalid task/, "bidi override controls are rejected");
assert.throws(() => buildLocalTaskExport([{ id: -1, title: "Bad ID", completed: false }]), /invalid task/);
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "x".repeat(241), completed: false }]), /invalid task/);
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "Bad state", completed: "yes" }]), /invalid task/);
assert.throws(() => buildLocalTaskExport(Array.from({ length: 501 }, (_, id) => ({ id, title: "Task", completed: false }))), /limit/);
console.log("PASS: 11 scoped local-task export checks");
