import {
  isCanonicalIsoTimestamp,
  isValidLocalTaskRecord,
  LOCAL_TASK_EXPORT_FORMAT,
  LOCAL_TASK_EXPORT_SCOPE,
  LOCAL_TASK_EXPORT_VERSION,
  MAX_LOCAL_TASKS,
  MAX_LOCAL_TASK_EXPORT_BYTES,
} from "./localTaskContract.ts";

export type LocalTaskExportInput = {
  id: number;
  title: string;
  completed: boolean;
};

export type LocalTaskExport = {
  format: typeof LOCAL_TASK_EXPORT_FORMAT;
  version: typeof LOCAL_TASK_EXPORT_VERSION;
  exportedAt: string;
  scope: typeof LOCAL_TASK_EXPORT_SCOPE;
  taskCount: number;
  tasks: Array<{ id: number; title: string; completed: boolean }>;
};

/** Explicit field projection prevents accidental disclosure of future private task fields. */
export function buildLocalTaskExport(
  tasks: readonly LocalTaskExportInput[],
  exportedAt = new Date().toISOString(),
): LocalTaskExport {
  if (!Array.isArray(tasks) || tasks.length > MAX_LOCAL_TASKS) {
    throw new Error("Local task export exceeds the supported task limit.");
  }
  if (!isCanonicalIsoTimestamp(exportedAt)) {
    throw new Error("Local task export timestamp is invalid.");
  }
  const seenIds = new Set<number>();
  const safeTasks: LocalTaskExport["tasks"] = [];
  for (const task of tasks) {
    if (!isValidLocalTaskRecord(task) || seenIds.has(task.id)) {
      throw new Error("Local task export contains an invalid task.");
    }
    seenIds.add(task.id);
    safeTasks.push({ id: task.id, title: task.title.trim(), completed: task.completed });
  }
  const result: LocalTaskExport = {
    format: LOCAL_TASK_EXPORT_FORMAT,
    version: LOCAL_TASK_EXPORT_VERSION,
    exportedAt,
    scope: LOCAL_TASK_EXPORT_SCOPE,
    taskCount: safeTasks.length,
    tasks: safeTasks,
  };
  if (new TextEncoder().encode(JSON.stringify(result)).byteLength > MAX_LOCAL_TASK_EXPORT_BYTES) {
    throw new Error("Local task export exceeds the supported file size.");
  }
  return result;
}
