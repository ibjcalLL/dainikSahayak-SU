import assert from "node:assert/strict";
import { evaluateTaskAutomation } from "../src/taskAutomation.ts";

const now = 1_800_000_000_000;
const tasks = [
  { id: 2, title: "Submit school form", completed: false, dueAt: now + 30 * 60_000 },
  { id: 1, title: "Pay electricity bill", completed: false, dueAt: now + 5 * 60_000 },
  { id: 3, title: "Already done", completed: true, dueAt: now + 2 * 60_000 },
  { id: 4, title: "Next week", completed: false, dueAt: now + 8 * 24 * 60 * 60_000 }
];
const rules = [
  { id: "soon", enabled: true, trigger: "due-within", windowMinutes: 60, action: "suggest-reminder" },
  { id: "disabled", enabled: false, trigger: "due-within", windowMinutes: 60, action: "suggest-reminder" }
];
const proposals = evaluateTaskAutomation(tasks, rules, now);
assert.deepEqual(proposals.map((item) => [item.taskId, item.ruleId]), [[1, "soon"], [2, "soon"]]);
assert.equal(proposals[0].suggestedAt, now);
assert.equal(proposals[0].action, "suggest-reminder");
assert.deepEqual(evaluateTaskAutomation([], [], now), []);
assert.deepEqual(evaluateTaskAutomation([{ id: 5, title: "Past due", completed: false, dueAt: now - 1 }], rules, now), []);

let getterCalls = 0;
const accessorTask = Object.defineProperty({ completed: false, dueAt: now }, "title", {
  enumerable: true, get() { getterCalls += 1; return "unsafe"; }
});
Object.defineProperty(accessorTask, "id", { enumerable: true, value: 7 });
assert.throws(() => evaluateTaskAutomation([accessorTask], rules, now), /Invalid automation task record/);
assert.equal(getterCalls, 0);
const inheritedRule = Object.assign(Object.create({ enabled: true }), {
  id: "inherited", trigger: "due-within", windowMinutes: 5, action: "suggest-reminder"
});
assert.throws(() => evaluateTaskAutomation([], [inheritedRule], now), /Invalid automation rule record/);
const sparse = new Array(1);
assert.throws(() => evaluateTaskAutomation(sparse, rules, now), /Invalid automation task collection/);
const decorated = [tasks[0]];
decorated.extra = true;
assert.throws(() => evaluateTaskAutomation(decorated, rules, now), /Invalid automation task collection/);
const hostile = new Proxy({}, { ownKeys() { throw new Error("trap"); } });
assert.throws(() => evaluateTaskAutomation([hostile], rules, now), /Invalid automation task record/);
assert.throws(() => evaluateTaskAutomation(tasks, [{ ...rules[0], windowMinutes: 10081 }], now), /Invalid automation rule record/);
assert.throws(() => evaluateTaskAutomation(tasks, [rules[0], rules[0]], now), /Duplicate automation rule ID/);
assert.throws(() => evaluateTaskAutomation([tasks[0], tasks[0]], [], now), /Duplicate automation task ID/);
assert.throws(() => evaluateTaskAutomation(tasks, rules, -1), /Invalid automation evaluation time/);
console.log("Task automation: deterministic proposals, bounds and hostile-input assertions passed.");
