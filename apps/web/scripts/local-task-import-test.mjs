import assert from "node:assert/strict";
import { parseLocalTaskImport } from "../src/localTaskImport.ts";

const makeEnvelope = (tasks = [], overrides = {}) => JSON.stringify({
  format: "dainik-sahayak-local-task-export",
  version: 1,
  exportedAt: "2026-12-27T05:30:00.000Z",
  scope: "This browser's local dashboard tasks only; not a full account export.",
  taskCount: tasks.length,
  tasks,
  ...overrides,
});
const valid = makeEnvelope([
  { id: 1, title: "Pay bill", completed: false },
  { id: 2, title: "বাংলা কাজ ক্‌ষ", completed: true },
]);
assert.deepEqual(parseLocalTaskImport(valid), [
  { id: 1, title: "Pay bill", completed: false },
  { id: 2, title: "বাংলা কাজ ক্‌ষ", completed: true },
]);
assert.throws(() => parseLocalTaskImport("{"), /valid JSON/);
assert.throws(() => parseLocalTaskImport("[]"), /structure/);
assert.throws(() => parseLocalTaskImport(makeEnvelope([], { format: "other" })), /supported/);
assert.throws(() => parseLocalTaskImport(makeEnvelope([], { unexpectedMetadata: "must-not-be-accepted" })), /unsupported envelope fields/, "unknown backup envelope fields are rejected rather than silently ignored");
assert.throws(() => parseLocalTaskImport(makeEnvelope([
  { id: 1, title: "x", completed: false },
  { id: 1, title: "y", completed: false },
])), /invalid or duplicate/);
assert.throws(() => parseLocalTaskImport(makeEnvelope([
  { id: 1, title: "x\u202e", completed: false },
])), /invalid or duplicate/);
assert.throws(() => parseLocalTaskImport(makeEnvelope([
  { id: 1, title: "x", completed: false, secret: "no" },
])), /invalid or duplicate/);
assert.throws(() => parseLocalTaskImport(makeEnvelope([
  { id: 1, title: "x", completed: false },
], { taskCount: 2 })), /supported/);
assert.throws(() => parseLocalTaskImport(makeEnvelope([], { scope: "full account" })), /supported/);
assert.throws(() => parseLocalTaskImport(makeEnvelope([], { exportedAt: "2026-01-01" })), /supported/);
assert.throws(() => parseLocalTaskImport("x".repeat(256_001)), /size/);
console.log("PASS: 12 local task import validation checks");
