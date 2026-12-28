export type LocalTask = { id: number; title: string; completed: boolean };

const DATABASE_NAME = "dainik-sahayak-local";
const STORE_NAME = "tasks";
const RECORD_KEY = "dashboard-tasks";
const MAX_TASKS = 500;
const MAX_TITLE_LENGTH = 240;
const OUTBOX_KEY = "sync-outbox";
const MAX_OUTBOX_ITEMS = 1000;

/** Generate a safe numeric local ID without overwriting tasks created in the same millisecond. */
export function createUniqueTaskId(existingIds: readonly number[], now = Date.now()): number {
  if (!Number.isSafeInteger(now) || now < 0 || now > Number.MAX_SAFE_INTEGER
    || !Array.isArray(existingIds) || existingIds.some(id => !Number.isSafeInteger(id) || id < 0)) {
    throw new Error("Invalid local task ID inputs.");
  }
  const used = new Set(existingIds);
  let candidate = now;
  while (used.has(candidate)) {
    if (candidate >= Number.MAX_SAFE_INTEGER) throw new Error("No safe local task ID is available.");
    candidate += 1;
  }
  return candidate;
}


export type SyncOperation = {
  idempotencyKey: string;
  kind: "task-upsert" | "task-delete";
  taskId: number;
  payload: LocalTask | null;
  createdAt: number;
  attempts: number;
  nextAttemptAt: number;
  lastError: string | null;
  leaseId?: string | null;
  leaseExpiresAt?: number | null;
  deadLetteredAt?: number | null;
};

/** Return the earliest future retry timestamp without exposing queued payloads. */
export function getNextSyncRetryAt(operations: unknown, now = Date.now()): number | null {
  if (!Number.isSafeInteger(now) || now < 0 || now > 8640000000000000 || !isValidSyncQueue(operations)) {
    throw new Error("Invalid offline sync retry schedule input.");
  }
  const scheduled = operations
    .map(item => item.nextAttemptAt)
    .filter((timestamp, index) => timestamp > now && operations[index].deadLetteredAt == null);
  return scheduled.length ? Math.min(...scheduled) : null;
}

/** Select due, currently unleased operations without mutating the persisted queue. */
export function selectDueSyncOperations(operations: unknown, now = Date.now(), limit = 100): SyncOperation[] {
  if (!isValidSyncQueue(operations) || !Number.isSafeInteger(now) || now < 0 || now > 8640000000000000
    || !Number.isSafeInteger(limit) || limit < 1 || limit > 1000) throw new Error("Invalid offline sync selection request.");
  const activeTasks = new Set(operations.filter(operation => operation.leaseId != null
    && operation.leaseExpiresAt != null && operation.leaseExpiresAt > now).map(operation => operation.taskId));
  const selectedTasks = new Set(activeTasks);
  const due = operations.filter(operation => operation.deadLetteredAt == null && operation.nextAttemptAt <= now
    && !activeTasks.has(operation.taskId)
    && (operation.leaseExpiresAt === undefined || operation.leaseExpiresAt === null || operation.leaseExpiresAt <= now))
    .slice().sort((left, right) => left.createdAt - right.createdAt || left.idempotencyKey.localeCompare(right.idempotencyKey))
    .filter(operation => {
      if (selectedTasks.has(operation.taskId)) return false;
      selectedTasks.add(operation.taskId);
      return true;
    });
  return due.slice(0, limit).map(operation => ({
      ...operation,
      payload: operation.payload ? { ...operation.payload } : null,
    }));
}

export function isValidSyncQueue(value: unknown): value is SyncOperation[] {
  try {
    if (!Array.isArray(value) || value.length > MAX_OUTBOX_ITEMS) return false;
    // Inspect the array's own keys and slot descriptors: never invoke an untrusted
    // accessor while validating persisted queue structure.
    const ownKeys = Reflect.ownKeys(value);
    if (ownKeys.length !== value.length + 1
      || ownKeys.some(key => key !== "length"
        && (typeof key !== "string" || !/^(0|[1-9]\d*)$/.test(key) || Number(key) >= value.length))) return false;
    const operations: SyncOperation[] = [];
    for (let index = 0; index < value.length; index += 1) {
      const descriptor = Object.getOwnPropertyDescriptor(value, String(index));
      if (!descriptor || !descriptor.enumerable || !("value" in descriptor)
        || !isSyncOperation(descriptor.value)) return false;
      operations.push(descriptor.value);
    }
    const keys = new Set(operations.map(item => item.idempotencyKey));
    const leaseIds = operations.flatMap(item => typeof item.leaseId === "string" ? [item.leaseId] : []);
    // Multiple generations may coexist while an older request is in flight.
    // Idempotency keys and active lease tokens remain globally unique.
    return keys.size === operations.length && leaseIds.length === new Set(leaseIds).size;
  
  } catch {
    // Persisted state must fail closed even when an unexpected Proxy trap throws.
    return false;
  }
}

function isSyncOperation(value: unknown): value is SyncOperation {
  if (!value || typeof value !== "object" || Array.isArray(value)) return false;
  // Inspect own enumerable data descriptors so validation cannot invoke accessors
  // or accept fields supplied only through an untrusted prototype.
  const keys = Reflect.ownKeys(value);
  const allowedKeys = new Set(["idempotencyKey", "kind", "taskId", "payload", "createdAt", "attempts", "nextAttemptAt", "lastError", "leaseId", "leaseExpiresAt", "deadLetteredAt"]);
  if (keys.some(key => typeof key !== "string" || !allowedKeys.has(key))) return false;
  const descriptors = Object.getOwnPropertyDescriptors(value);
  if (keys.some(key => {
    const descriptor = descriptors[key as string];
    return !descriptor || !("value" in descriptor) || !descriptor.enumerable;
  })) return false;
  const item = Object.fromEntries(keys.map(key => [key, descriptors[key as string].value])) as Record<string, unknown>;
  const requiredKeys = ["idempotencyKey", "kind", "taskId", "payload", "createdAt", "attempts", "nextAttemptAt", "lastError"];
  if (requiredKeys.some(key => !Object.hasOwn(item, key))) return false;
  const validKey = typeof item.idempotencyKey === "string"
    && /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(item.idempotencyKey);
  const validKind = item.kind === "task-upsert" || item.kind === "task-delete";
  const validPayload = item.kind === "task-upsert"
    ? isValidLocalTask(item.payload) && item.payload.id === item.taskId
    : item.kind === "task-delete" && item.payload === null;
  return validKey && validKind
    && Number.isSafeInteger(item.taskId) && Number(item.taskId) >= 0
    && Number.isSafeInteger(item.createdAt) && Number(item.createdAt) >= 0 && Number(item.createdAt) <= 8640000000000000
    && Number.isSafeInteger(item.attempts) && Number(item.attempts) >= 0 && Number(item.attempts) <= 30
    && Number.isSafeInteger(item.nextAttemptAt) && Number(item.nextAttemptAt) >= 0 && Number(item.nextAttemptAt) <= 8640000000000000
    && validPayload
    && (item.lastError === null || (typeof item.lastError === "string" && item.lastError.length <= 240 && !/[\p{Cc}\p{Cf}]/u.test(item.lastError)))
    && ((item.leaseId === undefined && item.leaseExpiresAt === undefined)
      || (item.leaseId === null && item.leaseExpiresAt === null)
      || (typeof item.leaseId === "string"
        && /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(item.leaseId)
        && Number.isSafeInteger(item.leaseExpiresAt)
        && Number(item.leaseExpiresAt) >= 0
        && Number(item.leaseExpiresAt) <= 8640000000000000))
    && (item.deadLetteredAt === undefined || item.deadLetteredAt === null
      || (Number.isSafeInteger(item.deadLetteredAt) && Number(item.deadLetteredAt) >= 0
        && Number(item.deadLetteredAt) <= 8640000000000000
        && item.attempts === 30 && item.leaseId == null && item.leaseExpiresAt == null));
}

export async function enqueueTaskSync(kind: SyncOperation["kind"], taskId: number, payload: LocalTask | null): Promise<SyncOperation> {
  if (!Number.isSafeInteger(taskId) || taskId < 0 || (kind !== "task-upsert" && kind !== "task-delete") || (kind === "task-upsert" && (!payload || payload.id !== taskId || !isValidLocalTask(payload))) || (kind === "task-delete" && payload !== null)) {
    throw new Error("Invalid task sync operation.");
  }
  if (!globalThis.crypto?.randomUUID) throw new Error("Secure idempotency key generation is unavailable in this browser.");
  const database = await openTaskDatabase();
  try {
    return await new Promise((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      let operation: SyncOperation;
      request.onsuccess = () => {
        const existing: unknown = request.result ?? [];
        if (!isValidSyncQueue(existing)) {
          transaction.abort();
          reject(new Error("Offline sync queue is damaged or exceeds its safety limit."));
          return;
        }
        const now = Date.now();
        const retained = existing.filter(item => item.taskId !== taskId
          || (item.leaseId != null && item.leaseExpiresAt != null && item.leaseExpiresAt > now));
        if (retained.length >= MAX_OUTBOX_ITEMS) {
          transaction.abort();
          reject(new Error("Offline sync queue is full. Reconnect before adding more pending changes."));
          return;
        }
        const safePayload = payload === null ? null : { ...payload, title: payload.title.trim() };
        operation = { idempotencyKey: globalThis.crypto.randomUUID(), kind, taskId, payload: safePayload, createdAt: Date.now(), attempts: 0, nextAttemptAt: 0, lastError: null };
        // Preserve an in-flight generation until its worker acknowledges/fails.
        // Replace only unleased or expired generations; the new desired state waits.
        store.put([...retained, operation], OUTBOX_KEY);
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read offline sync queue."));
      transaction.oncomplete = () => resolve(operation);
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to enqueue offline sync operation."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Offline sync queue transaction was aborted."));
    });
  } finally { database.close(); }
}


export type TaskSyncChange = {
  kind: SyncOperation["kind"];
  taskId: number;
  payload: LocalTask | null;
};

/** Normalize an untrusted sync-change batch using descriptors only; never invoke caller getters. */
function normalizeTaskSyncChanges(value: unknown): TaskSyncChange[] {
  try {
    if (!Array.isArray(value) || value.length > MAX_OUTBOX_ITEMS) {
      throw new Error("Invalid offline task sync batch.");
    }
    const arrayKeys = Reflect.ownKeys(value);
    if (arrayKeys.length !== value.length + 1
      || arrayKeys.some(key => key !== "length"
        && (typeof key !== "string" || !/^(0|[1-9]\d*)$/.test(key) || Number(key) >= value.length))) {
      throw new Error("Invalid offline task sync batch.");
    }

    const normalized: TaskSyncChange[] = [];
    const seen = new Set<number>();
    for (let index = 0; index < value.length; index += 1) {
      const slot = Object.getOwnPropertyDescriptor(value, String(index));
      if (!slot || !slot.enumerable || !("value" in slot)) {
        throw new Error("Invalid offline task sync batch.");
      }
      const record: unknown = slot.value;
      if (!record || typeof record !== "object" || Array.isArray(record)) {
        throw new Error("Invalid offline task sync batch.");
      }
      const prototype = Object.getPrototypeOf(record);
      if (prototype !== Object.prototype && prototype !== null) {
        throw new Error("Invalid offline task sync batch.");
      }
      const keys = Reflect.ownKeys(record);
      if (keys.length !== 3 || keys.some(key => typeof key !== "string"
        || !["kind", "taskId", "payload"].includes(key))) {
        throw new Error("Invalid offline task sync batch.");
      }
      const descriptors = Object.getOwnPropertyDescriptors(record);
      if (keys.some(key => {
        const descriptor = descriptors[key as string];
        return !descriptor || !descriptor.enumerable || !("value" in descriptor);
      })) {
        throw new Error("Invalid offline task sync batch.");
      }

      const kind = descriptors.kind.value;
      const taskId = descriptors.taskId.value;
      const payload = descriptors.payload.value;
      if ((kind !== "task-upsert" && kind !== "task-delete")
        || !Number.isSafeInteger(taskId) || Number(taskId) < 0
        || seen.has(Number(taskId))
        || (kind === "task-upsert"
          ? !isValidLocalTask(payload) || payload.id !== taskId
          : payload !== null)) {
        throw new Error("Offline task sync batch contains an invalid or duplicate change.");
      }

      seen.add(Number(taskId));
      const safePayload = payload === null ? null : {
        id: Object.getOwnPropertyDescriptor(payload, "id")!.value as number,
        title: (Object.getOwnPropertyDescriptor(payload, "title")!.value as string).trim(),
        completed: Object.getOwnPropertyDescriptor(payload, "completed")!.value as boolean,
      };
      normalized.push({ kind, taskId: Number(taskId), payload: safePayload });
    }
    return normalized;
  } catch (error) {
    if (error instanceof Error && /Invalid offline task sync batch|invalid or duplicate change/.test(error.message)) {
      throw error;
    }
    throw new Error("Invalid offline task sync batch.");
  }
}

/** Merge one batch of desired task states into the bounded outbox. Newest state wins per task. */
export function mergeTaskSyncOperations(
  existing: unknown,
  changes: readonly TaskSyncChange[],
  now = Date.now(),
  createKey: () => string = () => globalThis.crypto.randomUUID(),
): SyncOperation[] {
  if (!isValidSyncQueue(existing)
    || !Number.isSafeInteger(now) || now < 0 || now > 8640000000000000
    || typeof createKey !== "function") {
    throw new Error("Invalid offline task sync batch.");
  }
  const normalizedChanges = normalizeTaskSyncChanges(changes);
  const merged = existing.slice();
  for (const change of normalizedChanges) {
    const idempotencyKey = createKey();
    if (!/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(idempotencyKey)) {
      throw new Error("Secure idempotency key generation is invalid.");
    }
    const active = merged.filter(operation => operation.taskId === change.taskId
      && operation.leaseId != null && operation.leaseExpiresAt != null && operation.leaseExpiresAt > now);
    for (let index = merged.length - 1; index >= 0; index -= 1) {
      const operation = merged[index];
      if (operation.taskId === change.taskId && !active.includes(operation)) merged.splice(index, 1);
    }
    merged.push({
      idempotencyKey,
      kind: change.kind,
      taskId: change.taskId,
      payload: change.payload === null ? null : { ...change.payload, title: change.payload.title.trim() },
      createdAt: now,
      attempts: 0,
      nextAttemptAt: 0,
      lastError: null,
    });
  }
  if (merged.length > MAX_OUTBOX_ITEMS) {
    throw new Error("Offline sync queue is full. Reconnect before adding more pending changes.");
  }
  if (!isValidSyncQueue(merged)) {
    throw new Error("Offline task sync batch produced duplicate or invalid queue entries.");
  }
  return merged;
}

/** Persist dashboard tasks and their corresponding outbox changes in one IndexedDB transaction. */
export async function commitLocalTasksWithSync(
  tasks: LocalTask[],
  changes: readonly TaskSyncChange[],
): Promise<number> {
  validateTasks(tasks);
  const normalizedChanges = normalizeTaskSyncChanges(changes);
  if (normalizedChanges.length === 0) {
    await writeLocalTasks(tasks);
    return 0;
  }
  if (!globalThis.crypto?.randomUUID) throw new Error("Secure idempotency key generation is unavailable in this browser.");
  const database = await openTaskDatabase();
  try {
    return await new Promise((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      let queuedCount = 0;
      request.onsuccess = () => {
        try {
          const existing: unknown = request.result ?? [];
          const merged = mergeTaskSyncOperations(existing, normalizedChanges);
          queuedCount = normalizedChanges.length;
          store.put(tasks, RECORD_KEY);
          store.put(merged, OUTBOX_KEY);
        } catch (error) {
          transaction.abort();
          reject(error instanceof Error ? error : new Error("Unable to commit offline task changes."));
        }
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read offline sync queue."));
      transaction.oncomplete = () => resolve(queuedCount);
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to commit offline task changes."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Offline task transaction was aborted."));
    });
  } finally {
    database.close();
  }
}

export async function readPendingSyncOperations(): Promise<SyncOperation[]> {
  const database = await openTaskDatabase();
  try {
    return await new Promise((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readonly");
      const request = transaction.objectStore(STORE_NAME).get(OUTBOX_KEY);
      request.onsuccess = () => {
        const saved: unknown = request.result ?? [];
        if (!isValidSyncQueue(saved)) {
          reject(new Error("Offline sync queue is invalid; automatic replay has been stopped."));
          return;
        }
        resolve(saved);
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read offline sync queue."));
    });
  } finally { database.close(); }
}

/** Select due operations and attach per-operation fencing leases; safe to repeat after expiry. */
export function leaseDueSyncOperations(
  operations: unknown,
  now = Date.now(),
  limit = 100,
  leaseMs = 60000,
  createKey: () => string = () => globalThis.crypto.randomUUID(),
): SyncOperation[] {
  if (!isValidSyncQueue(operations)
    || !Number.isSafeInteger(now) || now < 0 || now > 8640000000000000
    || !Number.isSafeInteger(limit) || limit < 1 || limit > 1000
    || !Number.isSafeInteger(leaseMs) || leaseMs < 1000 || leaseMs > 300000
    || now + leaseMs > 8640000000000000
    || typeof createKey !== "function") throw new Error("Invalid offline sync lease request.");
  const activeTasks = new Set(operations.filter(operation => operation.leaseId != null
    && operation.leaseExpiresAt != null && operation.leaseExpiresAt > now).map(operation => operation.taskId));
  const selectedTasks = new Set(activeTasks);
  const claimable = operations.filter(operation => operation.deadLetteredAt == null && operation.nextAttemptAt <= now
    && !activeTasks.has(operation.taskId)
    && (operation.leaseExpiresAt === undefined || operation.leaseExpiresAt === null || operation.leaseExpiresAt <= now))
    .sort((left, right) => left.createdAt - right.createdAt || left.idempotencyKey.localeCompare(right.idempotencyKey))
    .filter(operation => {
      if (selectedTasks.has(operation.taskId)) return false;
      selectedTasks.add(operation.taskId);
      return true;
    }).slice(0, limit);
  const claimed = new Map(claimable.map(operation => [operation.idempotencyKey, {
    ...operation, leaseId: createKey(), leaseExpiresAt: now + leaseMs,
  }]));
  const result = operations.map(operation => claimed.get(operation.idempotencyKey) ?? operation);
  if (!isValidSyncQueue(result)) throw new Error("Offline sync lease generation produced invalid queue state.");
  return result;
}

/** Claim due work inside one IndexedDB readwrite transaction to coordinate app tabs. */
export async function claimDueSyncOperations(now = Date.now(), limit = 100, leaseMs = 60000): Promise<SyncOperation[]> {
  if (!globalThis.crypto?.randomUUID) throw new Error("Secure sync lease generation is unavailable in this browser.");
  if (!Number.isSafeInteger(now) || now < 0 || now > 8640000000000000
    || !Number.isSafeInteger(limit) || limit < 1 || limit > 1000
    || !Number.isSafeInteger(leaseMs) || leaseMs < 1000 || leaseMs > 300000
    || now + leaseMs > 8640000000000000) throw new Error("Invalid offline sync lease request.");
  const database = await openTaskDatabase();
  try {
    return await new Promise((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      let claimed: SyncOperation[] = [];
      request.onsuccess = () => {
        try {
          const saved: unknown = request.result ?? [];
          if (!isValidSyncQueue(saved)) throw new Error("Offline sync queue is invalid.");
          const updated = leaseDueSyncOperations(saved, now, limit, leaseMs);
          const priorKeys = new Set(saved.map(item => item.idempotencyKey + ":" + (item.leaseId ?? "")));
          claimed = updated.filter(item => item.leaseId
            && item.leaseExpiresAt === now + leaseMs
            && !priorKeys.has(item.idempotencyKey + ":" + item.leaseId));
          store.put(updated, OUTBOX_KEY);
        } catch (error) {
          transaction.abort();
          reject(error instanceof Error ? error : new Error("Unable to claim offline sync operations."));
        }
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read offline sync queue for claiming."));
      transaction.oncomplete = () => resolve(claimed);
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to claim offline sync operations."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Offline sync claim transaction was aborted."));
    });
  } finally { database.close(); }
  }

/** Release only the lease token currently owned by this worker. */
export function releaseSyncOperationLease(
  operations: unknown,
  idempotencyKey: string,
  leaseId: string,
): SyncOperation[] {
  const uuid = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
  if (!isValidSyncQueue(operations) || !uuid.test(idempotencyKey) || !uuid.test(leaseId)) {
    throw new Error("Invalid offline sync lease release request.");
  }
  const matching = operations.find(item => item.idempotencyKey === idempotencyKey);
  if (!matching || matching.leaseId !== leaseId) {
    throw new Error("Sync operation lease is missing or no longer owned.");
  }
  const released = operations.map(item => item.idempotencyKey === idempotencyKey
    ? { ...item, leaseId: null, leaseExpiresAt: null }
    : item);
  if (!isValidSyncQueue(released)) throw new Error("Sync lease release produced invalid queue state.");
  return released;
}

/** Persist a lease release atomically after a worker aborts or abandons an operation. */
export async function releaseClaimedSyncOperation(idempotencyKey: string, leaseId: string): Promise<void> {
  const database = await openTaskDatabase();
  try {
    await new Promise<void>((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      request.onsuccess = () => {
        try {
          store.put(releaseSyncOperationLease(request.result ?? [], idempotencyKey, leaseId), OUTBOX_KEY);
        } catch (error) {
          transaction.abort();
          reject(error instanceof Error ? error : new Error("Unable to release offline sync lease."));
        }
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read offline sync queue for lease release."));
      transaction.oncomplete = () => resolve();
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to release offline sync lease."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Offline sync lease release was aborted."));
    });
  } finally {
    database.close();
  }
}

/** Requeue a quarantined operation only after an explicit recovery request. */
export function retryDeadLetteredSyncOperation(
  operations: unknown,
  idempotencyKey: string,
  now = Date.now(),
): SyncOperation[] {
  const uuid = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
  if (!isValidSyncQueue(operations) || !uuid.test(idempotencyKey)
    || !Number.isSafeInteger(now) || now < 0 || now > 8640000000000000) {
    throw new Error("Invalid dead-letter recovery request.");
  }
  const matching = operations.find(item => item.idempotencyKey === idempotencyKey);
  if (!matching || matching.deadLetteredAt == null) {
    throw new Error("Quarantined sync operation was not found.");
  }
  const recovered = operations.map(item => {
    if (item.idempotencyKey !== idempotencyKey) return item;
    const { deadLetteredAt: _deadLetteredAt, ...retained } = item;
    return { ...retained, attempts: 0, nextAttemptAt: now, lastError: null,
      leaseId: null, leaseExpiresAt: null };
  });
  if (!isValidSyncQueue(recovered)) throw new Error("Dead-letter recovery produced invalid queue state.");
  return recovered;
}

/** Persist manual dead-letter recovery atomically without changing the operation identity. */
export async function retryQuarantinedSyncOperation(idempotencyKey: string, now = Date.now()): Promise<void> {
  const database = await openTaskDatabase();
  try {
    await new Promise<void>((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      request.onsuccess = () => {
        try {
          store.put(retryDeadLetteredSyncOperation(request.result ?? [], idempotencyKey, now), OUTBOX_KEY);
        } catch (error) {
          transaction.abort();
          reject(error instanceof Error ? error : new Error("Unable to recover quarantined sync operation."));
        }
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read offline sync queue for recovery."));
      transaction.oncomplete = () => resolve();
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to recover quarantined sync operation."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Dead-letter recovery was aborted."));
    });
  } finally {
    database.close();
  }
}

/** Remove only a quarantined operation after an explicit discard decision. */
export function discardDeadLetteredSyncOperation(
  operations: unknown,
  idempotencyKey: string,
): SyncOperation[] {
  const uuid = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
  if (!isValidSyncQueue(operations) || !uuid.test(idempotencyKey)) {
    throw new Error("Invalid dead-letter discard request.");
  }
  const matching = operations.find(item => item.idempotencyKey === idempotencyKey);
  if (!matching || matching.deadLetteredAt == null) {
    throw new Error("Quarantined sync operation was not found.");
  }
  const discarded = operations.filter(item => item.idempotencyKey !== idempotencyKey);
  if (!isValidSyncQueue(discarded)) throw new Error("Dead-letter discard produced invalid queue state.");
  return discarded;
}

/** Persist an explicit dead-letter discard atomically; live work cannot be discarded here. */
export async function discardQuarantinedSyncOperation(idempotencyKey: string): Promise<void> {
  const database = await openTaskDatabase();
  try {
    await new Promise<void>((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      request.onsuccess = () => {
        try {
          store.put(discardDeadLetteredSyncOperation(request.result ?? [], idempotencyKey), OUTBOX_KEY);
        } catch (error) {
          transaction.abort();
          reject(error instanceof Error ? error : new Error("Unable to discard quarantined sync operation."));
        }
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read offline sync queue for discard."));
      transaction.oncomplete = () => resolve();
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to discard quarantined sync operation."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Dead-letter discard was aborted."));
    });
  } finally {
    database.close();
  }
}

/** Make one retryable, unleased operation immediately eligible without resetting its retry budget. */
export function retrySyncOperationNow(
  operations: unknown,
  idempotencyKey: string,
  now = Date.now(),
): SyncOperation[] {
  const uuid = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
  if (!isValidSyncQueue(operations) || !uuid.test(idempotencyKey)
    || !Number.isSafeInteger(now) || now < 0 || now > 8640000000000000) {
    throw new Error("Invalid manual sync retry request.");
  }
  const matching = operations.find(item => item.idempotencyKey === idempotencyKey);
  if (!matching || matching.deadLetteredAt != null) {
    throw new Error("Retryable sync operation was not found.");
  }
  if (matching.leaseId != null && matching.leaseExpiresAt != null && matching.leaseExpiresAt > now) {
    throw new Error("A leased sync operation cannot be manually rescheduled.");
  }
  const updated = operations.map(item => item.idempotencyKey === idempotencyKey
    ? { ...item, nextAttemptAt: now, lastError: null, leaseId: null, leaseExpiresAt: null }
    : item);
  if (!isValidSyncQueue(updated)) throw new Error("Manual sync retry produced invalid queue state.");
  return updated;
}

/** Persist a manual retry request atomically for one retryable queue entry. */
export async function rescheduleSyncOperationNow(idempotencyKey: string, now = Date.now()): Promise<void> {
  const database = await openTaskDatabase();
  try {
    await new Promise<void>((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      request.onsuccess = () => {
        try {
          store.put(retrySyncOperationNow(request.result ?? [], idempotencyKey, now), OUTBOX_KEY);
        } catch (error) {
          transaction.abort();
          reject(error instanceof Error ? error : new Error("Unable to reschedule offline sync operation."));
        }
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read offline sync queue for manual retry."));
      transaction.oncomplete = () => resolve();
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to reschedule offline sync operation."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Manual sync retry was aborted."));
    });
  } finally {
    database.close();
  }
}

/** Renew an owned sync lease without changing retry state or its idempotency key. */
export function renewSyncOperationLease(
  operations: unknown,
  idempotencyKey: string,
  leaseId: string,
  now = Date.now(),
  leaseMs = 60000,
): SyncOperation[] {
  const uuid = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
  if (!isValidSyncQueue(operations) || !uuid.test(idempotencyKey) || !uuid.test(leaseId)
    || !Number.isSafeInteger(now) || now < 0 || now > 8640000000000000
    || !Number.isSafeInteger(leaseMs) || leaseMs < 1000 || leaseMs > 300000
    || now + leaseMs > 8640000000000000) {
    throw new Error("Invalid offline sync lease renewal request.");
  }
  const matching = operations.find(item => item.idempotencyKey === idempotencyKey);
  if (!matching || matching.leaseId !== leaseId
    || matching.leaseExpiresAt === undefined || matching.leaseExpiresAt === null
    || matching.leaseExpiresAt <= now) {
    throw new Error("Sync operation lease is missing, expired or no longer owned.");
  }
  const renewed = operations.map(item => item.idempotencyKey === idempotencyKey
    ? { ...item, leaseExpiresAt: Math.max(item.leaseExpiresAt ?? 0, now + leaseMs) }
    : item);
  if (!isValidSyncQueue(renewed)) throw new Error("Sync lease renewal produced invalid queue state.");
  return renewed;
}

/** Persist a lease renewal atomically; stale workers cannot extend a replacement worker's lease. */
export async function renewClaimedSyncOperation(
  idempotencyKey: string,
  leaseId: string,
  now = Date.now(),
  leaseMs = 60000,
): Promise<number> {
  const database = await openTaskDatabase();
  try {
    return await new Promise((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      let expiry = 0;
      request.onsuccess = () => {
        try {
          const saved: unknown = request.result ?? [];
          const updated = renewSyncOperationLease(saved, idempotencyKey, leaseId, now, leaseMs);
          expiry = updated.find(item => item.idempotencyKey === idempotencyKey)!.leaseExpiresAt!;
          store.put(updated, OUTBOX_KEY);
        } catch (error) {
          transaction.abort();
          reject(error instanceof Error ? error : new Error("Unable to renew offline sync lease."));
        }
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read offline sync queue for lease renewal."));
      transaction.oncomplete = () => resolve(expiry);
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to renew offline sync lease."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Offline sync lease renewal was aborted."));
    });
  } finally {
    database.close();
  }
}

export async function readDueSyncOperations(now = Date.now(), limit = 100): Promise<SyncOperation[]> {
  if (!Number.isSafeInteger(now) || now < 0 || now > 8640000000000000 || !Number.isSafeInteger(limit) || limit < 1 || limit > 1000) {
    throw new Error("Invalid offline sync replay window.");
  }
  const pending = await readPendingSyncOperations();
  return pending
    .filter(operation => operation.deadLetteredAt == null && operation.nextAttemptAt <= now)
    .sort((left, right) => left.createdAt - right.createdAt
      || left.idempotencyKey.localeCompare(right.idempotencyKey))
    .slice(0, limit);
}

export function sanitizeSyncError(message: string): string {
  return message.replace(/[\p{Cc}\p{Cf}]/gu, " ").replace(/\s+/g, " ").trim().slice(0, 240)
    || "Sync attempt failed.";
}

export function calculateSyncRetryDelay(attempts: number): number {
  if (!Number.isSafeInteger(attempts) || attempts < 1 || attempts > 30) {
    throw new Error("Invalid sync retry attempt count.");
  }
  return Math.min(3600000, 1000 * (2 ** Math.min(attempts - 1, 12)));
}

/** Calculate a persisted retry timestamp without allowing Date-range overflow. */
export function calculateSyncRetryAt(attempts: number, now = Date.now()): number {
  if (!Number.isSafeInteger(now) || now < 0 || now > 8640000000000000) {
    throw new Error("Invalid sync retry clock.");
  }
  const retryAt = now + calculateSyncRetryDelay(attempts);
  if (!Number.isSafeInteger(retryAt) || retryAt > 8640000000000000) {
    throw new Error("Sync retry timestamp exceeds the supported date range.");
  }
  return retryAt;
}

export function applySyncOperationFailure(
  operations: unknown,
  idempotencyKey: string,
  message: string,
  now = Date.now(),
  leaseId?: string,
): SyncOperation[] {
  if (!isValidSyncQueue(operations)
    || !/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(idempotencyKey)
    || typeof message !== "string" || !Number.isSafeInteger(now) || now < 0 || now > 8640000000000000) {
    throw new Error("Invalid sync failure details.");
  }
  const matching = operations.find(item => item.idempotencyKey === idempotencyKey);
  if (!matching) throw new Error("Sync operation was not found in the pending queue.");
  if (matching.deadLetteredAt != null) throw new Error("Sync operation is already quarantined for manual recovery.");
  if ((matching.leaseId != null && matching.leaseId !== leaseId)
    || (leaseId !== undefined && matching.leaseId !== leaseId)
    || (matching.leaseId != null && (matching.leaseExpiresAt == null || matching.leaseExpiresAt <= now))) {
    throw new Error("Sync operation lease is missing, expired or no longer owned.");
  }
  // A failed older generation is obsolete when a newer desired state is queued.
  // Drop it instead of retrying stale data ahead of the replacement.
  if (operations.some(item => item.taskId === matching.taskId && item.idempotencyKey !== idempotencyKey)) {
    return operations.filter(item => item.idempotencyKey !== idempotencyKey);
  }
  const safeMessage = sanitizeSyncError(message);
  const updated = operations.map(item => {
    if (item.idempotencyKey !== idempotencyKey) return item;
    const attempts = Math.min(30, item.attempts + 1);
    const quarantined = attempts >= 30;
    return { ...item, attempts, nextAttemptAt: quarantined ? now : calculateSyncRetryAt(attempts, now),
      lastError: safeMessage, leaseId: null, leaseExpiresAt: null,
      ...(quarantined ? { deadLetteredAt: now } : {}) };
  });
  if (!isValidSyncQueue(updated)) throw new Error("Sync failure produced invalid queue state.");
  return updated;
}

export async function recordSyncFailure(idempotencyKey: string, message: string, leaseId?: string): Promise<void> {
  const database = await openTaskDatabase();
  try {
    await new Promise<void>((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      request.onsuccess = () => {
        try {
          const saved: unknown = request.result ?? [];
          store.put(applySyncOperationFailure(saved, idempotencyKey, message, Date.now(), leaseId), OUTBOX_KEY);
        } catch (error) {
          transaction.abort();
          reject(error instanceof Error ? error : new Error("Unable to record sync failure."));
        }
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read sync failure state."));
      transaction.oncomplete = () => resolve();
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to record sync retry state."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Sync retry update aborted."));
    });
  } finally { database.close(); }
}

export async function acknowledgeSyncOperation(idempotencyKey: string, leaseId?: string): Promise<void> {
  if (!/^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(idempotencyKey)) {
    throw new Error("Invalid sync acknowledgement key.");
  }
  const database = await openTaskDatabase();
  try {
    await new Promise<void>((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      request.onsuccess = () => {
        const saved: unknown = request.result ?? [];
        if (!isValidSyncQueue(saved)) { transaction.abort(); reject(new Error("Offline sync queue is invalid.")); return; }
        const matching = saved.find(item => item.idempotencyKey === idempotencyKey);
        if (!matching || (matching.leaseId !== undefined && matching.leaseId !== null && matching.leaseId !== leaseId)
          || (leaseId !== undefined && matching.leaseId !== leaseId)
          || (matching.leaseId !== undefined && matching.leaseId !== null
            && (matching.leaseExpiresAt === undefined || matching.leaseExpiresAt === null || matching.leaseExpiresAt <= Date.now()))) {
          transaction.abort(); reject(new Error("Sync operation lease is missing, expired or no longer owned.")); return;
        }
        const remaining = saved.filter(item => item.idempotencyKey !== idempotencyKey);
        if (remaining.length === saved.length) {
          transaction.abort();
          reject(new Error("Sync operation was not found in the pending queue."));
          return;
        }
        store.put(remaining, OUTBOX_KEY);
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read sync acknowledgement state."));
      transaction.oncomplete = () => resolve();
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to acknowledge sync operation."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Sync acknowledgement aborted."));
    });
  } finally { database.close(); }
}


export function isValidLocalTask(value: unknown): value is LocalTask {
  if (!value || typeof value !== "object" || Array.isArray(value)) return false;
  // Validate own data properties without invoking getters or trusting the prototype chain.
  const keys = Reflect.ownKeys(value);
  if (keys.some(key => typeof key !== "string" || !["id", "title", "completed"].includes(key))) return false;
  const descriptors = Object.getOwnPropertyDescriptors(value);
  const id = descriptors.id;
  const title = descriptors.title;
  const completed = descriptors.completed;
  return Boolean(id && "value" in id && id.enumerable
    && Number.isSafeInteger(id.value) && Number(id.value) >= 0
    && title && "value" in title && title.enumerable
    && typeof title.value === "string" && title.value.trim().length > 0
    && title.value.length <= MAX_TITLE_LENGTH && !/[\p{Cc}\p{Cf}]/u.test(title.value)
    && completed && "value" in completed && completed.enumerable
    && typeof completed.value === "boolean");
}

/** Validate a dense, plain task array without invoking untrusted index accessors. */
export function isValidLocalTaskCollection(value: unknown): value is LocalTask[] {
  if (!Array.isArray(value) || value.length > MAX_TASKS) return false;
  const keys = Reflect.ownKeys(value);
  if (keys.length !== value.length + 1
    || keys.some(key => key !== "length"
      && (typeof key !== "string" || !/^(0|[1-9]\d*)$/.test(key) || Number(key) >= value.length))) return false;
  const ids = new Set<number>();
  for (let index = 0; index < value.length; index += 1) {
    const descriptor = Object.getOwnPropertyDescriptor(value, String(index));
    if (!descriptor || !descriptor.enumerable || !("value" in descriptor)
      || !isValidLocalTask(descriptor.value) || ids.has(descriptor.value.id)) return false;
    ids.add(descriptor.value.id);
  }
  return true;
}

function validateTasks(tasks: LocalTask[]): void {
  if (!isValidLocalTaskCollection(tasks)) {
    throw new Error("Task data is invalid, duplicated or exceeds the local storage limit.");
  }
}

function openTaskDatabase(): Promise<IDBDatabase> {
  return new Promise((resolve, reject) => {
    if (typeof indexedDB === "undefined") {
      reject(new Error("This browser does not support local task storage."));
      return;
    }
    const request = indexedDB.open(DATABASE_NAME, 2);
    request.onupgradeneeded = () => {
      const database = request.result;
      if (!database.objectStoreNames.contains(STORE_NAME)) {
        database.createObjectStore(STORE_NAME);
      }
    };
    request.onsuccess = () => {
      const database = request.result;
      database.onversionchange = () => database.close();
      resolve(database);
    };
    request.onerror = () => reject(request.error ?? new Error("Unable to open local task storage."));
    request.onblocked = () => reject(new Error("Local task storage is busy in another tab. Close older app tabs and retry."));
  });
}

export async function readLocalTasks(): Promise<LocalTask[] | null> {
  const database = await openTaskDatabase();
  try {
    return await new Promise((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readonly");
      const request = transaction.objectStore(STORE_NAME).get(RECORD_KEY);
      request.onsuccess = () => {
        const saved: unknown = request.result;
        if (saved === undefined) {
          resolve(null);
          return;
        }
        if (!isValidLocalTaskCollection(saved)) {
          reject(new Error("Saved local tasks are invalid or damaged. Export or clear local data before continuing."));
          return;
        }
        resolve(saved);
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read local tasks."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Local task read was aborted."));
    });
  } finally {
    database.close();
  }
}

export async function writeLocalTasks(tasks: LocalTask[]): Promise<void> {
  validateTasks(tasks);
  const database = await openTaskDatabase();
  try {
    await new Promise<void>((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      transaction.objectStore(STORE_NAME).put(tasks, RECORD_KEY);
      transaction.oncomplete = () => resolve();
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to save local tasks."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Local task save was aborted."));
    });
  } finally {
    database.close();
  }
}


export type SyncQueueSummary = {
  pendingCount: number;
  dueCount: number;
  scheduledCount: number;
  failedCount: number;
  deadLetterCount: number;
  oldestPendingAt: number | null;
};

/** Return privacy-safe outbox metadata without exposing task text or idempotency keys. */
export type SyncQueueOperationStatus = {
  idempotencyKey: string;
  kind: SyncOperation["kind"];
  taskId: number;
  createdAt: number;
  attempts: number;
  nextAttemptAt: number;
  lastError: string | null;
  status: "ready" | "retry-scheduled" | "leased" | "dead-letter";
  leaseExpiresAt: number | null;
  deadLetteredAt: number | null;
};

/** Return bounded, payload-free queue diagnostics suitable for a recovery UI. */
export function getSyncQueueOperationStatuses(
  operations: unknown,
  now = Date.now(),
): SyncQueueOperationStatus[] {
  if (!Number.isSafeInteger(now) || now < 0 || now > 8640000000000000
    || !isValidSyncQueue(operations)) {
    throw new Error("Invalid offline sync queue diagnostics input.");
  }
  return operations
    .slice()
    .sort((left, right) => left.createdAt - right.createdAt
      || left.idempotencyKey.localeCompare(right.idempotencyKey))
    .map(operation => ({
      idempotencyKey: operation.idempotencyKey,
      kind: operation.kind,
      taskId: operation.taskId,
      createdAt: operation.createdAt,
      attempts: operation.attempts,
      nextAttemptAt: operation.nextAttemptAt,
      lastError: operation.lastError,
      status: operation.deadLetteredAt != null ? "dead-letter"
        : operation.leaseId != null && operation.leaseExpiresAt != null && operation.leaseExpiresAt > now ? "leased"
        : operation.nextAttemptAt > now ? "retry-scheduled" : "ready",
      leaseExpiresAt: operation.leaseExpiresAt ?? null,
      deadLetteredAt: operation.deadLetteredAt ?? null,
    }));
}

export function summarizeSyncQueue(operations: unknown, now = Date.now()): SyncQueueSummary {
  if (!Number.isSafeInteger(now) || now < 0 || now > 8640000000000000 || !isValidSyncQueue(operations)) {
    throw new Error("Invalid offline sync queue summary input.");
  }
  const ordered = [...operations].sort((left, right) => left.createdAt - right.createdAt);
  const active = ordered.filter(item => item.deadLetteredAt == null);
  const dueCount = active.filter(item => item.nextAttemptAt <= now).length;
  return {
    pendingCount: active.length,
    dueCount,
    scheduledCount: active.length - dueCount,
    failedCount: ordered.filter(item => item.attempts > 0 || item.lastError !== null).length,
    deadLetterCount: ordered.length - active.length,
    oldestPendingAt: active[0]?.createdAt ?? null,
  };
}
