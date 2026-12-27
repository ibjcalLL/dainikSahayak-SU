import assert from "node:assert/strict";
import { parseLocalTaskImport } from "../src/localTaskImport.ts";

const valid = JSON.stringify({
  format: "dainik-sahayak-local-task-export", version: 1,
  exportedAt: "2026-12-27T05:30:00.000Z", scope: "This browser's local dashboard tasks only; not a full account export.", taskCount: 2,
  tasks: [{ id: 1, title: "Pay bill", completed: false }, { id: 2, title: "বাংলা কাজ ক্‌ষ", completed: true }]
});
assert.deepEqual(parseLocalTaskImport(valid), [
  { id: 1, title: "Pay bill", completed: false },
  { id: 2, title: "বাংলা কাজ ক্‌ষ", completed: true }
]);
assert.throws(() => parseLocalTaskImport("{"), /valid JSON/);
assert.throws(() => parseLocalTaskImport("[]"), /structure/);
assert.throws(() => parseLocalTaskImport(JSON.stringify({ format: "other", version: 1, tasks: [], taskCount: 0, exportedAt: "2026-01-01" })), /supported/);
assert.throws(() => parseLocalTaskImport(JSON.stringify({ format: "dainik-sahayak-local-task-export", version: 1, tasks: [{ id: 1, title: "x", completed: false }, { id: 1, title: "y", completed: false }], taskCount: 2, exportedAt: "2026-01-01" })), /invalid or duplicate/);
assert.throws(() => parseLocalTaskImport(JSON.stringify({ format: "dainik-sahayak-local-task-export", version: 1, tasks: [{ id: 1, title: "x\u202e", completed: false }], taskCount: 1, exportedAt: "2026-01-01" })), /invalid or duplicate/);
assert.throws(() => parseLocalTaskImport(JSON.stringify({ format: "dainik-sahayak-local-task-export", version: 1, tasks: [{ id: 1, title: "x", completed: false, secret: "no" }], taskCount: 1, exportedAt: "2026-01-01" })), /invalid or duplicate/);
assert.throws(() => parseLocalTaskImport(JSON.stringify({ format: "dainik-sahayak-local-task-export", version: 1, tasks: [{ id: 1, title: "x", completed: false }], taskCount: 2, exportedAt: "2026-01-01" })), /supported/);

assert.throws(() => parseLocalTaskImport(JSON.stringify({ format: "dainik-sahayak-local-task-export", version: 1, scope: "full account", tasks: [], taskCount: 0, exportedAt: "2026-01-01T00:00:00.000Z" })), /supported/);
assert.throws(() => parseLocalTaskImport(JSON.stringify({ format: "dainik-sahayak-local-task-export", version: 1, scope: "This browser's local dashboard tasks only; not a full account export.", tasks: [], taskCount: 0, exportedAt: "2026-01-01" })), /supported/);
assert.throws(() => parseLocalTaskImport("x".repeat(256_001)), /size/);
console.log("PASS: 11 local task import validation checks");
