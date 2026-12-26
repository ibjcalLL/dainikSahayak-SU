export type LocalTask = { id: number; title: string; completed: boolean };

const DATABASE_NAME = "dainik-sahayak-local";
const STORE_NAME = "tasks";
const RECORD_KEY = "dashboard-tasks";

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
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error ?? new Error("Unable to open local task storage."));
  });
}

export async function readLocalTasks(): Promise<LocalTask[] | null> {
  const database = await openTaskDatabase();
  try {
    return await new Promise((resolve, reject) => {
      const request = database.transaction(STORE_NAME, "readonly").objectStore(STORE_NAME).get(RECORD_KEY);
      request.onsuccess = () => resolve(Array.isArray(request.result) ? request.result as LocalTask[] : null);
      request.onerror = () => reject(request.error ?? new Error("Unable to read local tasks."));
    });
  } finally { database.close(); }
}

export async function writeLocalTasks(tasks: LocalTask[]): Promise<void> {
  const database = await openTaskDatabase();
  try {
    await new Promise<void>((resolve, reject) => {
      const transaction = database.transaction(STORE_NAME, "readwrite");
      transaction.objectStore(STORE_NAME).put(tasks, RECORD_KEY);
      transaction.oncomplete = () => resolve();
      transaction.onerror = () => reject(transaction.error ?? new Error("Unable to save local tasks."));
      transaction.onabort = () => reject(transaction.error ?? new Error("Local task save was aborted."));
    });
  } finally { database.close(); }
}
