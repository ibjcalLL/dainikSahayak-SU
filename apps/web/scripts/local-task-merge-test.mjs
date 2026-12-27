import assert from "node:assert/strict";
import { mergeImportedTasks } from "../src/localTaskMerge.ts";

const existing = [{ id: 7, title: "Keep this task", completed: true }];
const incoming = [
  { id: 7, title: "Imported conflict", completed: false },
  { id: 8, title: "New task", completed: false },
];
const merged = mergeImportedTasks(existing, incoming, (reserved) => {
  assert.deepEqual([...reserved].sort((a, b) => a - b), [7, 8]);
  return 9;
});
assert.deepEqual(merged, [
  { id: 7, title: "Keep this task", completed: true },
  { id: 9, title: "Imported conflict", completed: false },
  { id: 8, title: "New task", completed: false },
]);
assert.deepEqual(existing, [{ id: 7, title: "Keep this task", completed: true }], "existing input is not mutated");
assert.deepEqual(incoming[0], { id: 7, title: "Imported conflict", completed: false }, "import input is not mutated");
assert.deepEqual(mergeImportedTasks(existing, []), existing, "empty imports preserve existing tasks");
assert.throws(() => mergeImportedTasks(existing, [{ id: 7, title: "x", completed: false }], () => 7), /unique local task ID/);
assert.throws(() => mergeImportedTasks(existing, [{ id: 7, title: "x", completed: false }], () => -1), /unique local task ID/);
assert.throws(() => mergeImportedTasks(existing, [{ id: 7, title: "x", completed: false }, { id: 7, title: "y", completed: false }]), /duplicate IDs/);
assert.throws(() => mergeImportedTasks([{ id: 1, title: "x", completed: false }, { id: 1, title: "y", completed: false }], []), /duplicate IDs/);
assert.throws(() => mergeImportedTasks(existing, [{ id: 2, title: "bad\u202e", completed: false }]), /invalid or contain/);
assert.throws(() => mergeImportedTasks(existing, [{ id: 2, title: "x", completed: "yes" }]), /invalid or contain/);
assert.throws(() => mergeImportedTasks(existing, Array.from({ length: 500 }, (_, id) => ({ id: id + 100, title: "Task", completed: false }))), /500-task/);
const collisionSet = mergeImportedTasks([{ id: 1, title: "Existing", completed: false }], [
  { id: 1, title: "Conflicts", completed: false },
  { id: 42, title: "Reserved later", completed: false },
], (reserved) => reserved.includes(42) ? 43 : 42);
assert.deepEqual(collisionSet.map(task => task.id), [1, 43, 42], "reassigned IDs cannot collide with later imported IDs");
console.log("PASS: 10 local-task merge integrity, collision, preservation and limit checks");

const getterArray = [existing[0]];
let getterCalls = 0;
Object.defineProperty(getterArray, "0", { enumerable: true, get() { getterCalls += 1; return existing[0]; } });
assert.throws(() => mergeImportedTasks(getterArray, []), /Invalid local task import merge input/);
assert.equal(getterCalls, 0, "merge rejects accessor-backed array slots without invoking getters");
const sparseArray = [existing[0], ,];
assert.throws(() => mergeImportedTasks(sparseArray, []), /Invalid local task import merge input/);
const decoratedArray = [existing[0]];
decoratedArray.extra = true;
assert.throws(() => mergeImportedTasks(decoratedArray, []), /Invalid local task import merge input/);
