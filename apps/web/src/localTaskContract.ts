export const LOCAL_TASK_EXPORT_FORMAT = "dainik-sahayak-local-task-export" as const;
export const LOCAL_TASK_EXPORT_VERSION = 1 as const;
export const LOCAL_TASK_EXPORT_SCOPE = "This browser's local dashboard tasks only; not a full account export." as const;
export const MAX_LOCAL_TASKS = 500;
export const MAX_LOCAL_TASK_TITLE_LENGTH = 240;
export const MAX_LOCAL_TASK_EXPORT_BYTES = 256_000;

export type LocalTaskRecord = { id: number; title: string; completed: boolean };

export function isValidLocalTaskId(value: unknown): value is number {
  return Number.isSafeInteger(value) && Number(value) >= 0;
}

export function isSafeLocalTaskTitle(value: unknown): value is string {
  return typeof value === "string" && value.trim().length > 0
    && value.length <= MAX_LOCAL_TASK_TITLE_LENGTH
    && !/[\p{Cc}\p{Cs}]/u.test(value)
    && !/[\p{Cf}]/u.test(value.replace(/[\u200c\u200d]/gu, ""));
}

export function isCanonicalIsoTimestamp(value: unknown): value is string {
  return typeof value === "string" && Number.isFinite(Date.parse(value))
    && new Date(value).toISOString() === value;
}

export function isValidLocalTaskRecord(value: unknown): value is LocalTaskRecord {
  if (!value || typeof value !== "object" || Array.isArray(value)) return false;
  try {
    const prototype = Object.getPrototypeOf(value);
    if (prototype !== Object.prototype && prototype !== null) return false;
    const descriptors = Object.getOwnPropertyDescriptors(value);
    const id = descriptors.id;
    const title = descriptors.title;
    const completed = descriptors.completed;
    return Boolean(id && "value" in id && id.enumerable && isValidLocalTaskId(id.value)
      && title && "value" in title && title.enumerable && isSafeLocalTaskTitle(title.value)
      && completed && "value" in completed && completed.enumerable && typeof completed.value === "boolean");
  } catch { return false; }
}
