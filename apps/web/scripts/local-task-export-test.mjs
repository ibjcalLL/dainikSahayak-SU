import assert from "node:assert/strict";
import { buildLocalTaskExport } from "../src/localTaskExport.ts";
import { parseLocalTaskImport } from "../src/localTaskImport.ts";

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
assert.deepEqual(parseLocalTaskImport(JSON.stringify(exported)), exported.tasks, "compact export round-trips through the importer");
assert.throws(() => buildLocalTaskExport([], "not-a-date"), /timestamp/);
assert.throws(() => buildLocalTaskExport([], "2026-01-01"), /timestamp/, "timestamps must use canonical ISO format");
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "same", completed: false }, { id: 1, title: "duplicate", completed: true }]), /invalid task/, "duplicate task IDs are rejected");
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "unsafe" + String.fromCharCode(0x202e), completed: false }]), /invalid task/, "bidi override controls are rejected");
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "line one\nline two", completed: false }]), /invalid task/, "line controls are rejected");
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "bad" + String.fromCharCode(0), completed: false }]), /invalid task/, "NUL is rejected");
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "bad" + String.fromCharCode(0xd800), completed: false }]), /invalid task/, "lone UTF-16 surrogates are rejected");
const indic = buildLocalTaskExport([{ id: 1, title: "আ\u200dশা ক্\u200cষ", completed: false }]);
assert.equal(indic.tasks[0].title, "আ\u200dশা ক্\u200cষ", "Indic ZWJ and ZWNJ are preserved");
assert.throws(() => buildLocalTaskExport([{ id: -1, title: "Bad ID", completed: false }]), /invalid task/);
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "x".repeat(241), completed: false }]), /invalid task/);
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "Bad state", completed: "yes" }]), /invalid task/);
assert.throws(() => buildLocalTaskExport([{ id: 1, title: "   ", completed: false }]), /invalid task/);
assert.throws(() => buildLocalTaskExport([["not", "a", "task"]]), /invalid task/);
const sparse = [];
sparse.length = 1;
assert.throws(() => buildLocalTaskExport(sparse), /invalid task/, "sparse task arrays are rejected");
const inherited = Object.create({ id: 1, title: "inherited", completed: false });
assert.throws(() => buildLocalTaskExport([inherited]), /invalid task/, "required fields must be own data properties");
assert.throws(() => buildLocalTaskExport(Array.from({ length: 501 }, (_, id) => ({ id, title: "Task", completed: false }))), /limit/);
const oversized = Array.from({ length: 500 }, (_, id) => ({ id, title: "😀".repeat(120), completed: false }));
assert.throws(() => buildLocalTaskExport(oversized), /file size/, "UTF-8 byte size is bounded independently of task count");
console.log("PASS: local-task export projection, structure, Unicode, timestamp, count and UTF-8 size integrity checks");

const hostileTask = new Proxy({ id: 99, title: "Safe", completed: false }, {
  getOwnPropertyDescriptor() { throw new Error("hostile descriptor trap"); }
});
assert.throws(() => buildLocalTaskExport([hostileTask]), /invalid task/);
