export type LocalTask = { id: number; title: string; completed: boolean };

const DATABASE_NAME = "dainik-sahayak-local";
const STORE_NAME = "tasks";
const RECORD_KEY = "dashboard-tasks";
const MAX_TASKS = 500;
const MAX_TITLE_LENGTH = 240;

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
    const request = indexedDB.open(DATABASE_NAME, 1);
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
