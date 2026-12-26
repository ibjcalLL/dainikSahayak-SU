export type LocalTask = { id: number; title: string; completed: boolean };

const DATABASE_NAME = "dainik-sahayak-local";
const STORE_NAME = "tasks";
const RECORD_KEY = "dashboard-tasks";
const MAX_TASKS = 500;
const MAX_TITLE_LENGTH = 240;
const OUTBOX_KEY = "sync-outbox";
const MAX_OUTBOX_ITEMS = 1000;

export type SyncOperation = {
  idempotencyKey: string;
  kind: "task-upsert" | "task-delete";
  taskId: number;
  payload: LocalTask | null;
  createdAt: number;
  attempts: number;
  nextAttemptAt: number;
  lastError: string | null;
};

function isSyncOperation(value: unknown): value is SyncOperation {
  if (!value || typeof value !== "object") return false;
  const item = value as Record<string, unknown>;
  return typeof item.idempotencyKey === "string" && item.idempotencyKey.length >= 16
    && (item.kind === "task-upsert" || item.kind === "task-delete")
    && Number.isSafeInteger(item.taskId) && Number.isFinite(item.createdAt)
    && Number.isSafeInteger(item.attempts) && Number.isFinite(item.nextAttemptAt)
    && (item.payload === null || isLocalTask(item.payload))
    && (item.lastError === null || typeof item.lastError === "string");
}

export async function enqueueTaskSync(kind: SyncOperation["kind"], taskId: number, payload: LocalTask | null): Promise<SyncOperation> {
  if (!Number.isSafeInteger(taskId) || (kind === "task-upsert" && (!payload || payload.id !== taskId || !isLocalTask(payload))) || (kind === "task-delete" && payload !== null)) {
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
        if (!Array.isArray(existing) || existing.length > MAX_OUTBOX_ITEMS || !existing.every(isSyncOperation)) {
          transaction.abort();
          reject(new Error("Offline sync queue is damaged or exceeds its safety limit."));
          return;
        }
        if (existing.length >= MAX_OUTBOX_ITEMS) {
          transaction.abort();
          reject(new Error("Offline sync queue is full. Reconnect before adding more pending changes."));
          return;
        }
        operation = { idempotencyKey: crypto.randomUUID(), kind, taskId, payload, createdAt: Date.now(), attempts: 0, nextAttemptAt: 0, lastError: null };
        store.put([...existing, operation], OUTBOX_KEY);
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read offline sync queue."));
      transaction.oncomplete = () => resolve(operation);
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to enqueue offline sync operation."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Offline sync queue transaction was aborted."));
    });
  } finally { database.close(); }
}

export async function readPendingSyncOperations(): Promise<SyncOperation[]> {
  const database = await openTaskDatabase();
  try {
    return await new Promise((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readonly");
      const request = transaction.objectStore(STORE_NAME).get(OUTBOX_KEY);
      request.onsuccess = () => {
        const saved: unknown = request.result ?? [];
        if (!Array.isArray(saved) || saved.length > MAX_OUTBOX_ITEMS || !saved.every(isSyncOperation)) {
          reject(new Error("Offline sync queue is invalid; automatic replay has been stopped."));
          return;
        }
        resolve(saved);
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read offline sync queue."));
    });
  } finally { database.close(); }
}

export async function readDueSyncOperations(now = Date.now(), limit = 100): Promise<SyncOperation[]> {
  if (!Number.isFinite(now) || !Number.isSafeInteger(limit) || limit < 1 || limit > 1000) {
    throw new Error("Invalid offline sync replay window.");
  }
  const pending = await readPendingSyncOperations();
  return pending
    .filter(operation => operation.nextAttemptAt <= now)
    .sort((left, right) => left.createdAt - right.createdAt)
    .slice(0, limit);
}

export async function recordSyncFailure(idempotencyKey: string, message: string): Promise<void> {
  const database = await openTaskDatabase();
  try {
    await new Promise<void>((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      request.onsuccess = () => {
        const saved: unknown = request.result ?? [];
        if (!Array.isArray(saved) || !saved.every(isSyncOperation)) { transaction.abort(); reject(new Error("Offline sync queue is invalid.")); return; }
        const updated = saved.map(item => item.idempotencyKey === idempotencyKey ? { ...item, attempts: item.attempts + 1, nextAttemptAt: Date.now() + Math.min(3600000, 1000 * (2 ** Math.min(item.attempts, 12))), lastError: message.slice(0, 240) } : item);
        store.put(updated, OUTBOX_KEY);
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to update sync retry state."));
      transaction.oncomplete = () => resolve();
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to record sync retry state."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Sync retry update aborted."));
    });
  } finally { database.close(); }
}

export async function acknowledgeSyncOperation(idempotencyKey: string): Promise<void> {
  const database = await openTaskDatabase();
  try {
    await new Promise<void>((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      const store = transaction.objectStore(STORE_NAME);
      const request = store.get(OUTBOX_KEY);
      request.onsuccess = () => {
        const saved: unknown = request.result ?? [];
        if (!Array.isArray(saved) || !saved.every(isSyncOperation)) { transaction.abort(); reject(new Error("Offline sync queue is invalid.")); return; }
        store.put(saved.filter(item => item.idempotencyKey !== idempotencyKey), OUTBOX_KEY);
      };
      request.onerror = () => reject(request.error ?? new Error("Unable to read sync acknowledgement state."));
      transaction.oncomplete = () => resolve();
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to acknowledge sync operation."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Sync acknowledgement aborted."));
    });
  } finally { database.close(); }
}


function isLocalTask(value: unknown): value is LocalTask {
  if (!value || typeof value !== "object") return false;
  const task = value as Record<string, unknown>;
  return Number.isSafeInteger(task.id)
    && typeof task.title === "string"
    && task.title.trim().length > 0
    && task.title.length <= MAX_TITLE_LENGTH
    && typeof task.completed === "boolean";
}

function validateTasks(tasks: LocalTask[]): void {
  if (!Array.isArray(tasks) || tasks.length > MAX_TASKS || !tasks.every(isLocalTask)) {
    throw new Error("Task data is invalid or exceeds the local storage limit.");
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
        if (!Array.isArray(saved)) {
          reject(new Error("Saved local tasks are damaged and could not be read safely."));
          return;
        }
        const valid = saved.filter(isLocalTask);
        if (valid.length !== saved.length || valid.length > MAX_TASKS) {
          reject(new Error("Some saved local tasks are invalid. Export or clear local data before continuing."));
          return;
        }
        resolve(valid);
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
