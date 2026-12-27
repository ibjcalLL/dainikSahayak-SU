import type { LocalTaskExportInput } from "./localTaskExport";

const MAX_IMPORT_BYTES = 256_000;
const MAX_TASKS = 500;

export function parseLocalTaskImport(raw: string): LocalTaskExportInput[] {
  if (typeof raw !== "string" || new TextEncoder().encode(raw).byteLength > MAX_IMPORT_BYTES) {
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
  if (record.format !== "dainik-sahayak-local-task-export" || record.version !== 1
    || !Array.isArray(record.tasks) || record.tasks.length > MAX_TASKS
    || record.taskCount !== record.tasks.length
    || record.scope !== "This browser's local dashboard tasks only; not a full account export."
    || typeof record.exportedAt !== "string" || !Number.isFinite(Date.parse(record.exportedAt))
    || new Date(record.exportedAt).toISOString() !== record.exportedAt) {
    throw new Error("Import file is not a supported Dainik Sahayak task export.");
  }
  const seen = new Set<number>();
  return record.tasks.map((task) => {
    if (!task || typeof task !== "object" || Array.isArray(task)) {
      throw new Error("Import contains an invalid task.");
    }
    const item = task as Record<string, unknown>;
    if (Object.keys(item).some(key => !["id", "title", "completed"].includes(key))
      || !Number.isSafeInteger(item.id) || Number(item.id) < 0
      || typeof item.title !== "string" || item.title.trim().length === 0
      || item.title.length > 240 || /[\p{Cc}\p{Cs}]/u.test(item.title)
      || /[\p{Cf}]/u.test(item.title.replace(/[\u200c\u200d]/gu, ""))
      || typeof item.completed !== "boolean" || seen.has(Number(item.id))) {
      throw new Error("Import contains an invalid or duplicate task.");
    }
    seen.add(Number(item.id));
    return { id: Number(item.id), title: item.title.trim(), completed: item.completed };
  });
}
