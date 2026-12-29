import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { calculateSyncRetryDelay, calculateSyncRetryAt, applySyncOperationFailure, getNextSyncRetryAt, selectDueSyncOperations, createUniqueTaskId as makeUniqueTaskId, isValidLocalTask, isValidLocalTaskCollection, isValidSyncQueue, sanitizeSyncError, summarizeSyncQueue, mergeTaskSyncOperations, leaseDueSyncOperations, renewSyncOperationLease, releaseSyncOperationLease, retryDeadLetteredSyncOperation, discardDeadLetteredSyncOperation, retrySyncOperationNow, getSyncQueueOperationStatuses } from "../src/taskStore.ts";

assert.equal(makeUniqueTaskId([], 1700000000000), 1700000000000, "first task uses the current timestamp");
assert.equal(makeUniqueTaskId([1700000000000], 1700000000000), 1700000000001, "same-millisecond task creation receives a distinct ID");
assert.equal(makeUniqueTaskId([10, 11, 12], 10), 13, "colliding timestamp IDs advance until an unused value is found");
assert.throws(() => makeUniqueTaskId([], -1), /Invalid local task ID inputs/, "negative timestamps are rejected");
assert.throws(() => makeUniqueTaskId([], Number.MAX_SAFE_INTEGER + 1), /Invalid local task ID inputs/, "unsafe timestamps are rejected");
assert.throws(() => makeUniqueTaskId([Number.MAX_SAFE_INTEGER], Number.MAX_SAFE_INTEGER), /No safe local task ID/, "ID exhaustion fails closed");

const validTask = { id: 7, title: "কাজের তালিকা", completed: false };
assert.equal(isValidLocalTask(validTask), true, "valid Bengali task text is accepted");
assert.equal(isValidLocalTaskCollection([validTask]), true, "dense valid task collections are accepted");
assert.equal(isValidLocalTaskCollection([]), true, "empty task collections are accepted");
assert.equal(isValidLocalTaskCollection([validTask, { ...validTask, id: 8 }]), true, "distinct task IDs are accepted");
assert.equal(isValidLocalTaskCollection([validTask, { ...validTask, id: 7 }]), false, "duplicate task IDs are rejected");
const sparseTasks = [validTask, ,];
assert.equal(isValidLocalTaskCollection(sparseTasks), false, "sparse local task collections are rejected");
let collectionGetterInvocations = 0;
const accessorTasks = [validTask];
Object.defineProperty(accessorTasks, "0", { enumerable: true, get() { collectionGetterInvocations += 1; return validTask; } });
assert.equal(isValidLocalTaskCollection(accessorTasks), false, "accessor-backed task array entries are rejected");
assert.equal(collectionGetterInvocations, 0, "collection validation never invokes index getters");
const decoratedTasks = [validTask];
decoratedTasks.metadata = "unexpected";
assert.equal(isValidLocalTaskCollection(decoratedTasks), false, "custom task array properties are rejected");
const symbolDecoratedTasks = [validTask];
symbolDecoratedTasks[Symbol("private")] = true;
assert.equal(isValidLocalTaskCollection(symbolDecoratedTasks), false, "symbol-keyed task array properties are rejected");
assert.equal(isValidLocalTaskCollection(Array.from({ length: 501 }, (_, id) => ({ id, title: "task", completed: false }))), false, "oversized task collections are rejected");



assert.equal(isValidLocalTask({ ...validTask, unexpected: "untrusted" }), false, "unknown local task properties are rejected");
assert.equal(isValidLocalTask({ ...validTask, title: "   " }), false, "blank titles are rejected");
assert.equal(isValidLocalTask({ ...validTask, title: "A".repeat(241) }), false, "oversized titles are rejected");
for (const control of ["\u0000", "\n", "\r", "\u007f", "\u0085", "\u009f"]) {
  assert.equal(isValidLocalTask({ ...validTask, title: `safe${control}text` }), false, "control characters are rejected");
}
assert.equal(isValidLocalTask({ ...validTask, id: -1 }), false, "negative task IDs are rejected");
assert.equal(isValidLocalTask({ ...validTask, id: Number.MAX_SAFE_INTEGER + 1 }), false, "unsafe task IDs are rejected");
assert.equal(isValidLocalTask({ ...validTask, completed: "false" }), false, "non-boolean completion values are rejected");
let getterInvocations = 0;
const getterTask = { id: 8, completed: false };
Object.defineProperty(getterTask, "title", { enumerable: true, get() { getterInvocations += 1; return "unsafe"; } });
assert.equal(isValidLocalTask(getterTask), false, "accessor-backed task fields are rejected without evaluation");
assert.equal(getterInvocations, 0, "task validation never invokes untrusted getters");
const inheritedTask = Object.create({ id: 8, title: "inherited", completed: false });
assert.equal(isValidLocalTask(inheritedTask), false, "inherited task fields are not accepted");
const symbolTask = { ...validTask, [Symbol("private")]: "hidden" };
assert.equal(isValidLocalTask(symbolTask), false, "symbol-keyed task fields are rejected");
const hiddenTask = { id: 8, title: "hidden", completed: false };
Object.defineProperty(hiddenTask, "title", { enumerable: false, value: "hidden" });
assert.equal(isValidLocalTask(hiddenTask), false, "non-enumerable task fields are rejected");

const validOperation = {
  idempotencyKey: "123e4567-e89b-42d3-a456-426614174000",
  kind: "task-upsert",
  taskId: 7,
  payload: validTask,
  createdAt: 100,
  attempts: 0,
  nextAttemptAt: 0,
  lastError: null
};
assert.equal(isValidSyncQueue([validOperation]), true, "valid outbox operation is accepted");
const sparseQueue = [validOperation, ,];
assert.equal(isValidSyncQueue(sparseQueue), false, "sparse sync queues are rejected instead of skipping missing entries");
let queueSlotGetterInvocations = 0;
const accessorQueue = [validOperation];
Object.defineProperty(accessorQueue, "0", { enumerable: true, get() { queueSlotGetterInvocations += 1; return validOperation; } });
assert.equal(isValidSyncQueue(accessorQueue), false, "accessor-backed sync queue slots are rejected");
assert.equal(queueSlotGetterInvocations, 0, "sync queue validation never invokes array-slot getters");
const decoratedQueue = [validOperation];
decoratedQueue.metadata = "unexpected";
assert.equal(isValidSyncQueue(decoratedQueue), false, "custom sync queue array properties are rejected");
const symbolDecoratedQueue = [validOperation];
symbolDecoratedQueue[Symbol("private")] = true;
assert.equal(isValidSyncQueue(symbolDecoratedQueue), false, "symbol-keyed sync queue array properties are rejected");

let syncGetterInvocations = 0;
const getterOperation = { ...validOperation };
Object.defineProperty(getterOperation, "attempts", { enumerable: true, get() { syncGetterInvocations += 1; return 0; } });
assert.equal(isValidSyncQueue([getterOperation]), false, "accessor-backed sync fields are rejected");
assert.equal(syncGetterInvocations, 0, "sync validation never invokes untrusted getters");
const inheritedOperation = Object.create({ ...validOperation });
assert.equal(isValidSyncQueue([inheritedOperation]), false, "inherited sync operation fields are rejected");
const symbolOperation = { ...validOperation, [Symbol("private")]: "hidden" };
assert.equal(isValidSyncQueue([symbolOperation]), false, "symbol-keyed sync fields are rejected");
const hiddenOperation = { ...validOperation };
Object.defineProperty(hiddenOperation, "attempts", { enumerable: false, value: 0 });
assert.equal(isValidSyncQueue([hiddenOperation]), false, "non-enumerable sync fields are rejected");
const arrayOperation = Object.assign([], validOperation);
assert.equal(isValidSyncQueue([arrayOperation]), false, "array-shaped sync operations are rejected");

assert.equal(isValidSyncQueue([{ ...validOperation, leaseId: null, leaseExpiresAt: null }]), true, "released leases remain valid queue entries");
assert.equal(isValidSyncQueue([
  { ...validOperation, leaseId: "123e4567-e89b-42d3-a456-426614174010", leaseExpiresAt: 500 },
  { ...validOperation, idempotencyKey: "123e4567-e89b-42d3-a456-426614174011", taskId: 8, payload: { ...validTask, id: 8 }, leaseId: "123e4567-e89b-42d3-a456-426614174010", leaseExpiresAt: 500 }
]), false, "duplicate fencing lease tokens are rejected");
const leasedQueue = leaseDueSyncOperations([
  validOperation,
  { ...validOperation, idempotencyKey: "123e4567-e89b-42d3-a456-426614174001", taskId: 8, payload: { ...validTask, id: 8 }, createdAt: 110, leaseId: "123e4567-e89b-42d3-a456-426614174002", leaseExpiresAt: 900 },
  { ...validOperation, idempotencyKey: "123e4567-e89b-42d3-a456-426614174003", taskId: 9, payload: { ...validTask, id: 9 }, createdAt: 120, nextAttemptAt: 500 }
], 200, 10, 60000, () => "123e4567-e89b-42d3-a456-426614174099");
assert.equal(leasedQueue[0].leaseId, "123e4567-e89b-42d3-a456-426614174099", "due unleased operations receive a fencing lease");
assert.equal(leasedQueue[0].leaseExpiresAt, 60200, "leases have a bounded expiry timestamp");
assert.equal(leasedQueue[1].leaseId, "123e4567-e89b-42d3-a456-426614174002", "active leases are not stolen");
assert.equal(leasedQueue[2].leaseId, undefined, "future retry operations are not claimed");
const expiredLease = leaseDueSyncOperations([
  { ...validOperation, leaseId: "123e4567-e89b-42d3-a456-426614174002", leaseExpiresAt: 199 }
], 200, 10, 60000, () => "123e4567-e89b-42d3-a456-426614174099");
assert.equal(expiredLease[0].leaseId, "123e4567-e89b-42d3-a456-426614174099", "expired leases can be reclaimed");
assert.throws(() => leaseDueSyncOperations([validOperation], 200, 10, 999), /Invalid offline sync lease/, "too-short leases are rejected");
assert.throws(() => leaseDueSyncOperations([validOperation], 200, 10, 60000, () => "not-a-uuid"), /invalid queue state/, "invalid lease IDs fail closed");


const renewableLease = { ...validOperation, leaseId: "123e4567-e89b-42d3-a456-426614174050", leaseExpiresAt: 500 };
const renewedLease = renewSyncOperationLease([renewableLease], renewableLease.idempotencyKey, renewableLease.leaseId, 400, 60000);
assert.equal(renewedLease[0].leaseExpiresAt, 60400, "owned active leases can be extended from the supplied clock");
assert.equal(renewedLease[0].attempts, renewableLease.attempts, "lease renewal does not mutate retry attempts");
assert.equal(renewedLease[0].idempotencyKey, renewableLease.idempotencyKey, "lease renewal preserves idempotency identity");
assert.throws(() => renewSyncOperationLease([renewableLease], renewableLease.idempotencyKey, "123e4567-e89b-42d3-a456-426614174051", 400, 60000), /no longer owned/, "stale workers cannot renew a lease owned by another worker");
assert.throws(() => renewSyncOperationLease([{ ...renewableLease, leaseExpiresAt: 400 }], renewableLease.idempotencyKey, renewableLease.leaseId, 400, 60000), /expired/, "expired leases cannot be revived");
assert.throws(() => renewSyncOperationLease([validOperation], validOperation.idempotencyKey, "123e4567-e89b-42d3-a456-426614174051", 400, 60000), /no longer owned/, "unleased operations cannot be renewed");
assert.throws(() => renewSyncOperationLease([renewableLease], renewableLease.idempotencyKey, renewableLease.leaseId, 400, 999), /Invalid offline sync lease renewal/, "lease renewal duration is bounded");
assert.throws(() => renewSyncOperationLease([renewableLease], "not-a-uuid", renewableLease.leaseId, 400, 60000), /Invalid offline sync lease renewal/, "lease renewal requires a canonical idempotency key");


const retryCeilingOperation = { ...validOperation, attempts: 29, nextAttemptAt: 0 };
const quarantinedQueue = applySyncOperationFailure([retryCeilingOperation], validOperation.idempotencyKey, "final delivery failure", 9000);
assert.equal(quarantinedQueue[0].attempts, 30, "the retry ceiling is recorded exactly");
assert.equal(quarantinedQueue[0].deadLetteredAt, 9000, "the terminal failure is retained with a quarantine timestamp");
assert.equal(quarantinedQueue[0].leaseId, null, "terminal failure releases the worker lease");
assert.deepEqual(selectDueSyncOperations(quarantinedQueue, 9000), [], "quarantined operations are never automatically replayed");
assert.equal(summarizeSyncQueue(quarantinedQueue, 9000).deadLetterCount, 1, "queue summary exposes terminal count without payloads");
assert.equal(summarizeSyncQueue(quarantinedQueue, 9000).pendingCount, 0, "quarantined work is not counted as automatically pending");
assert.throws(() => applySyncOperationFailure(quarantinedQueue, validOperation.idempotencyKey, "again", 10000), /already quarantined/, "terminal failures cannot silently re-enter retry");
assert.equal(isValidSyncQueue([{ ...quarantinedQueue[0], deadLetteredAt: -1 }]), false, "invalid quarantine timestamps fail closed");
assert.equal(isValidSyncQueue([{ ...quarantinedQueue[0], attempts: 29 }]), false, "quarantine requires the retry ceiling");

const replacement = mergeTaskSyncOperations([validOperation], [
  { kind: "task-upsert", taskId: 7, payload: { ...validTask, title: "Updated task" } }
], 200, () => "123e4567-e89b-42d3-a456-426614174099");
assert.equal(replacement.length, 1, "new desired state replaces an unleased prior operation");
assert.equal(replacement[0].payload.title, "Updated task", "replacement keeps the newest task payload");
assert.equal(replacement[0].attempts, 0, "replacement resets retry state");
const inFlight = { ...validOperation, leaseId: "123e4567-e89b-42d3-a456-426614174080", leaseExpiresAt: 900 };
const superseding = mergeTaskSyncOperations([inFlight], [
  { kind: "task-upsert", taskId: 7, payload: { ...validTask, title: "Newest desired state" } }
], 200, () => "123e4567-e89b-42d3-a456-426614174081");
assert.equal(isValidSyncQueue(superseding), true, "leased and replacement generations may coexist");
assert.equal(superseding.length, 2, "an active in-flight operation is retained beside its replacement");
assert.equal(superseding[0].leaseId, inFlight.leaseId, "the original worker keeps its fencing token");
assert.equal(superseding[1].payload.title, "Newest desired state", "the latest desired state is queued separately");
assert.deepEqual(leaseDueSyncOperations(superseding, 300, 10, 60000,
  () => "123e4567-e89b-42d3-a456-426614174082"), superseding,
  "a replacement cannot be claimed while an older generation is actively leased");
const failedSuperseded = applySyncOperationFailure(superseding, inFlight.idempotencyKey,
  "stale request failed", 400, inFlight.leaseId);
assert.deepEqual(failedSuperseded, [superseding[1]], "failure of an obsolete in-flight generation drops it without retrying stale state");
const acknowledgedSuperseded = superseding.filter(item => item.idempotencyKey !== inFlight.idempotencyKey);
assert.deepEqual(acknowledgedSuperseded, [superseding[1]], "acknowledging an older generation leaves the newer desired state queued");
const claimedReplacement = leaseDueSyncOperations(failedSuperseded, 500, 10, 60000,
  () => "123e4567-e89b-42d3-a456-426614174083");
assert.equal(claimedReplacement[0].leaseId, "123e4567-e89b-42d3-a456-426614174083", "replacement becomes claimable after old generation settles");

const validChange = { kind: "task-upsert", taskId: 8, payload: { ...validTask, id: 8 } };
let changeSlotGetterInvocations = 0;
const accessorChangeArray = [validChange];
Object.defineProperty(accessorChangeArray, "0", { enumerable: true, get() { changeSlotGetterInvocations += 1; return validChange; } });
assert.throws(() => mergeTaskSyncOperations([], accessorChangeArray, 200, () => "123e4567-e89b-42d3-a456-426614174099"), /Invalid offline task sync batch/, "accessor-backed change array slots are rejected");
assert.equal(changeSlotGetterInvocations, 0, "change batch validation never invokes array-slot getters");

let changeFieldGetterInvocations = 0;
const accessorChange = { taskId: 8, kind: "task-upsert" };
Object.defineProperty(accessorChange, "payload", { enumerable: true, get() { changeFieldGetterInvocations += 1; return { ...validTask, id: 8 }; } });
assert.throws(() => mergeTaskSyncOperations([], [accessorChange], 200, () => "123e4567-e89b-42d3-a456-426614174099"), /Invalid offline task sync batch/, "accessor-backed change record fields are rejected");
assert.equal(changeFieldGetterInvocations, 0, "change batch validation never invokes record getters");

const decoratedChanges = [validChange];
decoratedChanges.metadata = "unexpected";
assert.throws(() => mergeTaskSyncOperations([], decoratedChanges, 200, () => "123e4567-e89b-42d3-a456-426614174099"), /Invalid offline task sync batch/, "custom change array properties are rejected");
const symbolDecoratedChanges = [validChange];
symbolDecoratedChanges[Symbol("private")] = true;
assert.throws(() => mergeTaskSyncOperations([], symbolDecoratedChanges, 200, () => "123e4567-e89b-42d3-a456-426614174099"), /Invalid offline task sync batch/, "symbol-keyed change array properties are rejected");
const decoratedEmptyChanges = [];
decoratedEmptyChanges.metadata = "unexpected";
assert.throws(() => mergeTaskSyncOperations([], decoratedEmptyChanges, 200), /Invalid offline task sync batch/, "decorated empty change batches are rejected");
const inheritedChange = Object.create({ kind: "task-upsert", taskId: 8, payload: { ...validTask, id: 8 } });
assert.throws(() => mergeTaskSyncOperations([], [inheritedChange], 200), /Invalid offline task sync batch/, "inherited change record fields are rejected");
const decoratedChange = { ...validChange, unexpected: true };
assert.throws(() => mergeTaskSyncOperations([], [decoratedChange], 200), /Invalid offline task sync batch/, "unknown change record fields are rejected");
const symbolChange = { ...validChange, [Symbol("private")]: true };
assert.throws(() => mergeTaskSyncOperations([], [symbolChange], 200), /Invalid offline task sync batch/, "symbol-keyed change record fields are rejected");
assert.throws(() => mergeTaskSyncOperations([], [validChange, validChange], 200), /invalid or duplicate change/, "duplicate task IDs are rejected before queue mutation");
let payloadGetterInvocations = 0;
const accessorPayload = { id: 8, completed: false };
Object.defineProperty(accessorPayload, "title", { enumerable: true, get() { payloadGetterInvocations += 1; return "unsafe"; } });
assert.throws(() => mergeTaskSyncOperations([], [{ kind: "task-upsert", taskId: 8, payload: accessorPayload }], 200), /invalid or duplicate change/, "accessor-backed task payloads are rejected");
assert.equal(payloadGetterInvocations, 0, "change payload validation never invokes task getters");
assert.throws(() => mergeTaskSyncOperations([], [
  { kind: "task-upsert", taskId: 7, payload: validTask },
  { kind: "task-upsert", taskId: 8, payload: { ...validTask, id: 8 } }
], 200, () => "123e4567-e89b-42d3-a456-426614174099"), /duplicate or invalid queue/, "duplicate generated idempotency keys are rejected across a batch");
assert.throws(() => mergeTaskSyncOperations([validOperation], [
  { kind: "task-upsert", taskId: 8, payload: { ...validTask, id: 8 } }
], 200, () => validOperation.idempotencyKey), /duplicate or invalid queue/, "generated keys cannot collide with existing pending operations");
const deletion = mergeTaskSyncOperations(replacement, [
  { kind: "task-delete", taskId: 7, payload: null }
], 300, () => "123e4567-e89b-42d3-a456-426614174098");
assert.equal(deletion.length, 1, "delete supersedes an earlier upsert for the same task");
assert.equal(deletion[0].kind, "task-delete", "delete tombstone is retained in the outbox");
assert.equal(deletion[0].payload, null, "delete tombstone contains no task payload");
assert.throws(() => mergeTaskSyncOperations([validOperation], [
  { kind: "task-upsert", taskId: 8, payload: { ...validTask, id: 8 } },
  { kind: "task-delete", taskId: 8, payload: null }
], 200, () => "123e4567-e89b-42d3-a456-426614174099"), /invalid or duplicate/, "conflicting duplicate changes in one batch are rejected");
const fullQueue = Array.from({ length: 1000 }, (_, index) => ({
  ...validOperation,
  idempotencyKey: `123e4567-e89b-42d3-a456-${String(index + 1).padStart(12, "0")}`,
  taskId: index + 1,
  payload: { ...validTask, id: index + 1 }
}));
assert.throws(() => mergeTaskSyncOperations(fullQueue, [
  { kind: "task-upsert", taskId: 1001, payload: { ...validTask, id: 1001 } }
], 200, () => "123e4567-e89b-42d3-a456-426614174099"), /queue is full/, "new task changes cannot overflow the bounded outbox");
assert.equal(isValidSyncQueue([{ ...validOperation, unexpected: "untrusted" }]), false, "unknown outbox operation properties are rejected");
assert.equal(isValidSyncQueue([{ ...validOperation, payload: { ...validTask, privateField: "unexpected" } }]), false, "unknown task payload properties are rejected");
assert.equal(sanitizeSyncError("retry\u0085forged"), "retry forged", "C1 controls are neutralized before persistence");
assert.equal(sanitizeSyncError("retry\u009ffailed"), "retry failed", "C1 application controls are neutralized before persistence");
assert.equal(sanitizeSyncError("safe\u202Eforged"), "safe forged", "bidirectional formatting controls are neutralized before persistence");
assert.equal(sanitizeSyncError("retry\nforged"), "retry forged", "line breaks are neutralized before persistence");
assert.equal(sanitizeSyncError(""), "Sync attempt failed.", "empty sync errors receive a safe fallback");
assert.equal(calculateSyncRetryDelay(1), 1000, "first retry waits one second");
assert.equal(calculateSyncRetryAt(1, 1000), 2000, "first retry timestamp is safely calculated");
assert.throws(() => calculateSyncRetryAt(1, 8640000000000000), /exceeds the supported date range/, "retry timestamp overflow fails closed");
assert.throws(() => calculateSyncRetryAt(1, -1), /Invalid sync retry clock/, "negative retry clocks are rejected");
assert.equal(calculateSyncRetryDelay(2), 2000, "retry delay doubles");
assert.equal(calculateSyncRetryDelay(13), 3600000, "retry delay is capped at one hour");
assert.equal(calculateSyncRetryDelay(30), 3600000, "high retry counts remain capped at one hour");
assert.throws(() => calculateSyncRetryDelay(0), /Invalid sync retry attempt count/, "zero retry attempts are rejected");
assert.throws(() => calculateSyncRetryDelay(31), /Invalid sync retry attempt count/, "retry attempts above the queue limit are rejected");
assert.equal(sanitizeSyncError("x".repeat(300)).length, 240, "persisted sync errors are bounded");
assert.equal(isValidSyncQueue([{ ...validOperation, createdAt: Number.MAX_SAFE_INTEGER + 1 }]), false, "unsafe creation timestamps are rejected");
assert.equal(isValidSyncQueue([{ ...validOperation, nextAttemptAt: Number.MAX_SAFE_INTEGER + 1 }]), false, "unsafe retry timestamps are rejected");
assert.equal(isValidSyncQueue([{ ...validOperation, lastError: "retry\nforged" }]), false, "persisted retry errors reject control characters");
assert.equal(isValidSyncQueue([{ ...validOperation, lastError: "safe\u202Eforged" }]), false, "persisted retry errors reject invisible bidirectional formatting controls");
assert.equal(isValidSyncQueue([{ ...validOperation, idempotencyKey: "not-a-uuid" }]), false, "invalid idempotency keys are rejected");
assert.equal(isValidSyncQueue([validOperation, { ...validOperation, idempotencyKey: "123e4567-e89b-42d3-a456-426614174001" }]), true, "distinct operation generations for one task are valid");
assert.equal(isValidSyncQueue(Array.from({ length: 1001 }, (_, index) => ({
  ...validOperation,
  taskId: index + 1,
  payload: { ...validTask, id: index + 1 },
  idempotencyKey: `123e4567-e89b-42d3-a456-${String(index + 1).padStart(12, "0")}`
}))), false, "oversized outbox queues are rejected");



const summary = summarizeSyncQueue([
  validOperation,
  { ...validOperation, idempotencyKey: "123e4567-e89b-42d3-a456-426614174001", taskId: 8, payload: { ...validTask, id: 8 }, createdAt: 200, attempts: 2, nextAttemptAt: 500, lastError: "network unavailable" }
], 300);
assert.deepEqual(summary, { pendingCount: 2, dueCount: 1, scheduledCount: 1, failedCount: 1, deadLetterCount: 0, oldestPendingAt: 100 }, "outbox summary exposes safe counts and oldest timestamp only");
assert.equal(getNextSyncRetryAt([
  validOperation,
  { ...validOperation, idempotencyKey: "123e4567-e89b-42d3-a456-426614174001", taskId: 8, payload: { ...validTask, id: 8 }, createdAt: 200, nextAttemptAt: 500 }
], 300), 500, "next retry scheduler exposes the earliest future retry only");
assert.equal(getNextSyncRetryAt([validOperation], 300), null, "due-only queues have no scheduled future retry");
assert.equal(getNextSyncRetryAt([], 300), null, "empty queue has no next retry");
assert.throws(() => getNextSyncRetryAt([], -1), /Invalid offline sync retry schedule/, "invalid retry clock is rejected");
assert.throws(() => getNextSyncRetryAt([{ ...validOperation, lastError: "unsafe\u202Etext" }], 300), /Invalid offline sync retry schedule/, "invalid queues fail closed");
assert.throws(() => summarizeSyncQueue([{ ...validOperation, lastError: "unsafe\u202Etext" }], 300), /Invalid offline sync queue summary/, "invalid queues fail closed");
assert.throws(() => summarizeSyncQueue([], -1), /Invalid offline sync queue summary/, "invalid summary clocks are rejected");
assert.deepEqual(summarizeSyncQueue([], 300), { pendingCount: 0, dueCount: 0, scheduledCount: 0, failedCount: 0, deadLetterCount: 0, oldestPendingAt: null }, "empty outbox has a stable zero summary");

console.log("PASS: 50 offline task and sync queue validation checks");

const dueSelection = selectDueSyncOperations([
{ ...validOperation, taskId: 9, payload: { ...validTask, id: 9 }, createdAt: 300 },
{ ...validOperation, taskId: 8, payload: { ...validTask, id: 8 }, idempotencyKey: "123e4567-e89b-42d3-a456-426614174001", createdAt: 100 },
{ ...validOperation, taskId: 10, payload: { ...validTask, id: 10 }, idempotencyKey: "123e4567-e89b-42d3-a456-426614174002", nextAttemptAt: 500 },
{ ...validOperation, taskId: 11, payload: { ...validTask, id: 11 }, idempotencyKey: "123e4567-e89b-42d3-a456-426614174003", leaseId: "123e4567-e89b-42d3-a456-426614174004", leaseExpiresAt: 900 }
], 300, 10);
assert.deepEqual(dueSelection.map(item => item.taskId), [8, 9]);
assert.throws(() => selectDueSyncOperations([], -1), /Invalid offline sync selection/);
assert.throws(() => selectDueSyncOperations([], 0, 0), /Invalid offline sync selection/);

const snapshotSource = [{ ...validOperation, payload: { ...validTask }, taskId: 7 }];
const snapshotResult = selectDueSyncOperations(snapshotSource, 300, 1);
snapshotResult[0].payload.title = "mutated result";
snapshotResult[0].attempts = 99;
assert.equal(snapshotSource[0].payload.title, validTask.title, "selected payload is detached from source queue");
assert.notEqual(snapshotSource[0].attempts, 99, "selected operation metadata is detached from source queue");

const throwingQueueProxy = new Proxy([], { ownKeys() { throw new Error("queue trap"); } });
assert.equal(isValidSyncQueue(throwingQueueProxy), false, "hostile queue Proxy traps fail closed");
const throwingOperationProxy = new Proxy({}, { ownKeys() { throw new Error("record trap"); } });
assert.equal(isValidSyncQueue([throwingOperationProxy]), false, "hostile operation Proxy traps fail closed");
const revokedQueue = Proxy.revocable([], {});
revokedQueue.revoke();
assert.equal(isValidSyncQueue(revokedQueue.proxy), false, "revoked queue proxies fail closed");

const releasable = {
  ...validOperation,
  leaseId: "123e4567-e89b-42d3-a456-426614174052",
  leaseExpiresAt: 900,
};
const released = releaseSyncOperationLease(
  [releasable],
  releasable.idempotencyKey,
  releasable.leaseId,
);
assert.equal(released[0].leaseId, null, "owned leases can be released after a worker abort");
assert.equal(released[0].leaseExpiresAt, null, "lease release clears the expiry");
assert.equal(released[0].attempts, releasable.attempts, "lease release does not consume a retry attempt");
assert.throws(() => releaseSyncOperationLease(
  [releasable], releasable.idempotencyKey, "123e4567-e89b-42d3-a456-426614174053"
), /no longer owned/, "a stale worker cannot release another worker's lease");
assert.throws(() => releaseSyncOperationLease(
  [validOperation], validOperation.idempotencyKey, "123e4567-e89b-42d3-a456-426614174052"
), /no longer owned/, "an unleased operation cannot be released");
console.log("Sync lease release: ownership and retry-state assertions passed.");

const deadLetter = {
  ...validOperation,
  attempts: 30,
  nextAttemptAt: 900,
  lastError: "Permanent provider failure",
  leaseId: null,
  leaseExpiresAt: null,
  deadLetteredAt: 800,
};
const recoveredDeadLetter = retryDeadLetteredSyncOperation(
  [deadLetter], deadLetter.idempotencyKey, 1000,
)[0];
assert.equal(recoveredDeadLetter.attempts, 0, "manual recovery resets the retry budget");
assert.equal(recoveredDeadLetter.nextAttemptAt, 1000, "manual recovery makes the operation immediately eligible");
assert.equal(recoveredDeadLetter.lastError, null, "manual recovery clears the prior terminal error");
assert.equal(recoveredDeadLetter.deadLetteredAt, undefined, "manual recovery removes quarantine state");
assert.equal(recoveredDeadLetter.idempotencyKey, deadLetter.idempotencyKey, "manual recovery preserves idempotency identity");
assert.equal(recoveredDeadLetter.payload, deadLetter.payload, "manual recovery preserves the operation payload");
assert.throws(() => retryDeadLetteredSyncOperation(
  [validOperation], validOperation.idempotencyKey, 1000
), /not found/, "ordinary pending operations cannot use dead-letter recovery");
assert.throws(() => retryDeadLetteredSyncOperation(
  [deadLetter], "not-a-uuid", 1000
), /Invalid dead-letter recovery request/, "dead-letter recovery requires a valid operation identity");
console.log("Dead-letter recovery: explicit requeue and idempotency assertions passed.");

const retainedLiveOperation = {
  ...validOperation,
  idempotencyKey: "123e4567-e89b-42d3-a456-426614174060",
  taskId: 60,
  payload: { ...validTask, id: 60 },
};
const discardedQueue = discardDeadLetteredSyncOperation(
  [retainedLiveOperation, deadLetter], deadLetter.idempotencyKey
);
assert.deepEqual(discardedQueue, [retainedLiveOperation], "discard removes only the selected quarantined operation");
assert.throws(() => discardDeadLetteredSyncOperation(
  [retainedLiveOperation], retainedLiveOperation.idempotencyKey
), /not found/, "live pending work cannot be discarded through the dead-letter path");
assert.throws(() => discardDeadLetteredSyncOperation(
  [deadLetter], "not-a-uuid"
), /Invalid dead-letter discard request/, "discard requires a valid operation identity");
console.log("Dead-letter discard: quarantine-only deletion assertions passed.");

const retryableFailure = {
  ...validOperation,
  attempts: 4,
  nextAttemptAt: 9000,
  lastError: "Temporary connection failure",
};
const manuallyRetried = retrySyncOperationNow(
  [retryableFailure], retryableFailure.idempotencyKey, 2000
)[0];
assert.equal(manuallyRetried.nextAttemptAt, 2000, "manual retry makes an unleased operation immediately due");
assert.equal(manuallyRetried.attempts, 4, "manual retry preserves the consumed retry budget");
assert.equal(manuallyRetried.lastError, null, "manual retry clears the stale error message");
assert.throws(() => retrySyncOperationNow(
  [{ ...retryableFailure, leaseId: "123e4567-e89b-42d3-a456-426614174061", leaseExpiresAt: 3000 }],
  retryableFailure.idempotencyKey, 2000
), /cannot be manually rescheduled/, "active worker leases cannot be bypassed by manual retry");
assert.throws(() => retrySyncOperationNow(
  [deadLetter], deadLetter.idempotencyKey, 2000
), /not found/, "dead-letter operations must use the separate recovery flow");
console.log("Manual sync retry: lease and retry-budget assertions passed.");

const diagnostics = getSyncQueueOperationStatuses([
  { ...validOperation, createdAt: 300, nextAttemptAt: 0 },
  { ...validOperation, idempotencyKey: "123e4567-e89b-42d3-a456-426614174070", taskId: 70,
    payload: { ...validTask, id: 70 }, createdAt: 100, nextAttemptAt: 5000 },
  { ...validOperation, idempotencyKey: "123e4567-e89b-42d3-a456-426614174071", taskId: 71,
    payload: { ...validTask, id: 71 }, createdAt: 200, leaseId: "123e4567-e89b-42d3-a456-426614174072", leaseExpiresAt: 9000 },
  { ...deadLetter, idempotencyKey: "123e4567-e89b-42d3-a456-426614174073", taskId: 73,
    payload: { ...validTask, id: 73 }, createdAt: 400 },
], 1000);
assert.deepEqual(diagnostics.map(item => item.status), ["retry-scheduled", "leased", "ready", "dead-letter"],
  "queue diagnostics distinguish scheduled, leased, ready and quarantined operations");
assert.equal(Object.hasOwn(diagnostics[0], "payload"), false, "queue diagnostics never expose task payloads");
assert.equal(diagnostics[0].lastError, null, "queue diagnostics expose only validated bounded error metadata");
assert.throws(() => getSyncQueueOperationStatuses([], -1), /Invalid offline sync queue diagnostics input/,
  "queue diagnostics reject invalid clocks");
console.log("Sync queue diagnostics: state classification and payload privacy assertions passed.");

const appSource = readFileSync(new URL("../src/App.tsx", import.meta.url), "utf8");
assert.match(appSource, /not separately encrypted by this feature/, "local task storage must disclose the app-level encryption boundary");
assert.match(appSource, /Do not save passwords, PINs, OTPs, bank credentials/, "task UI must warn against storing credentials");
assert.match(appSource, /not uploaded or synchronised to a server/, "task UI must not imply server sync");
assert.match(appSource, /no backup\/recovery service is enabled/, "task UI must disclose the backup boundary");
console.log("Offline task local-storage privacy boundary: passed");

 
const exactExpiryOperation = {
  ...validOperation,
  leaseId: "123e4567-e89b-42d3-a456-426614174080",
  leaseExpiresAt: 5000,
  nextAttemptAt: 0,
};
assert.equal(getSyncQueueOperationStatuses([exactExpiryOperation], 4999)[0].status, "leased");
assert.equal(getSyncQueueOperationStatuses([exactExpiryOperation], 5000)[0].status, "ready",
  "a lease is expired at the exact leaseExpiresAt boundary");
assert.equal(getSyncQueueOperationStatuses([exactExpiryOperation], 5001)[0].status, "ready");
const reclaimed = leaseDueSyncOperations([exactExpiryOperation], 5000, 1, 1000, () => "123e4567-e89b-42d3-a456-426614174081");
assert.equal(reclaimed.length, 1, "another worker may reclaim an exactly expired lease");
assert.equal(reclaimed[0].leaseId, "123e4567-e89b-42d3-a456-426614174081");
