import type { LocalTaskExportInput } from "./localTaskExport";
import {
  isCanonicalIsoTimestamp,
  isSafeLocalTaskTitle,
  isValidLocalTaskId,
  LOCAL_TASK_EXPORT_FORMAT,
  LOCAL_TASK_EXPORT_SCOPE,
  LOCAL_TASK_EXPORT_VERSION,
  MAX_LOCAL_TASKS,
  MAX_LOCAL_TASK_TITLE_LENGTH,
  MAX_LOCAL_TASK_EXPORT_BYTES,
} from "./localTaskContract.ts";

export function parseLocalTaskImport(raw: string): LocalTaskExportInput[] {
  if (typeof raw !== "string" || new TextEncoder().encode(raw).byteLength > MAX_LOCAL_TASK_EXPORT_BYTES) {
    throw new Error("Import file exceeds the supported size.");
  }
  let value: unknown;
  try { value = JSON.parse(raw); } catch { throw new Error("Import file is not valid JSON."); }
  if (!value || typeof value !== "object" || Array.isArray(value)) {
    throw new Error("Import file has an invalid structure.");
  }
  const record = value as Record<string, unknown>;
  const allowedEnvelopeKeys = new Set(["format", "version", "exportedAt", "scope", "taskCount", "tasks"]);
  if (Object.keys(record).some(key => !allowedEnvelopeKeys.has(key))) {
    throw new Error("Import file contains unsupported envelope fields.");
  }
  if (record.format !== LOCAL_TASK_EXPORT_FORMAT || record.version !== LOCAL_TASK_EXPORT_VERSION
    || !Array.isArray(record.tasks) || record.tasks.length > MAX_LOCAL_TASKS
    || record.taskCount !== record.tasks.length || record.scope !== LOCAL_TASK_EXPORT_SCOPE
    || !isCanonicalIsoTimestamp(record.exportedAt)) {
    throw new Error("Import file is not a supported Dainik Sahayak task export.");
  }
  const seen = new Set<number>();
  return record.tasks.map((task) => {
    if (!task || typeof task !== "object" || Array.isArray(task)) {
      throw new Error("Import contains an invalid task.");
    }
    const item = task as Record<string, unknown>;
    if (Object.keys(item).some(key => !["id", "title", "completed"].includes(key))
      || !isValidLocalTaskId(item.id) || !isSafeLocalTaskTitle(item.title)
      || (item.title as string).length > MAX_LOCAL_TASK_TITLE_LENGTH
      || typeof item.completed !== "boolean" || seen.has(item.id)) {
      throw new Error("Import contains an invalid or duplicate task.");
    }
    seen.add(item.id);
    return { id: item.id, title: (item.title as string).trim(), completed: item.completed };
  });
}
