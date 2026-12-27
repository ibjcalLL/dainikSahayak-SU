export type LocalTaskExportInput = {
  id: number;
  title: string;
  completed: boolean;
};

export type LocalTaskExport = {
  format: "dainik-sahayak-local-task-export";
  version: 1;
  exportedAt: string;
  scope: "This browser's local dashboard tasks only; not a full account export.";
  taskCount: number;
  tasks: Array<{ id: number; title: string; completed: boolean }>;
};

const MAX_TASKS = 500;
const MAX_TITLE_LENGTH = 240;
const MAX_EXPORT_BYTES = 256_000;

/**
 * Build a deliberately narrow export. Explicit field projection prevents
 * accidental disclosure if task records later acquire private/internal fields.
 * A byte ceiling also keeps exports interoperable with the matching importer.
 */
export function buildLocalTaskExport(
  tasks: readonly LocalTaskExportInput[],
  exportedAt = new Date().toISOString(),
): LocalTaskExport {
  if (!Array.isArray(tasks) || tasks.length > MAX_TASKS) {
    throw new Error("Local task export exceeds the supported task limit.");
  }
  if (typeof exportedAt !== "string" || !Number.isFinite(Date.parse(exportedAt))
    || new Date(exportedAt).toISOString() !== exportedAt) {
    throw new Error("Local task export timestamp is invalid.");
  }

  const seenIds = new Set<number>();
  const safeTasks: LocalTaskExport["tasks"] = [];
  // for...of visits sparse array slots as undefined; Array#map would skip them.
  for (const task of tasks) {
    if (!task || typeof task !== "object" || Array.isArray(task)) {
      throw new Error("Local task export contains an invalid task.");
    }
    const descriptors = Object.getOwnPropertyDescriptors(task);
    const idDescriptor = descriptors.id;
    const titleDescriptor = descriptors.title;
    const completedDescriptor = descriptors.completed;
    if (!idDescriptor || !("value" in idDescriptor)
      || !titleDescriptor || !("value" in titleDescriptor)
      || !completedDescriptor || !("value" in completedDescriptor)) {
      throw new Error("Local task export contains an invalid task.");
    }

    const id: unknown = idDescriptor.value;
    const title: unknown = titleDescriptor.value;
    const completed: unknown = completedDescriptor.value;
    if (
      !Number.isSafeInteger(id) || Number(id) < 0
      || typeof title !== "string" || title.trim().length === 0
      || title.length > MAX_TITLE_LENGTH
      || typeof completed !== "boolean"
      || /[\p{Cc}\p{Cs}]/u.test(title)
      || /[\p{Cf}]/u.test(title.replace(/[\u200c\u200d]/gu, ""))
      || seenIds.has(Number(id))
    ) {
      throw new Error("Local task export contains an invalid task.");
    }
    seenIds.add(Number(id));
    safeTasks.push({ id: Number(id), title: title.trim(), completed });
  }

  const result: LocalTaskExport = {
    format: "dainik-sahayak-local-task-export",
    version: 1,
    exportedAt,
    scope: "This browser's local dashboard tasks only; not a full account export.",
    taskCount: safeTasks.length,
    tasks: safeTasks,
  };
  const serialized = JSON.stringify(result);
  if (new TextEncoder().encode(serialized).byteLength > MAX_EXPORT_BYTES) {
    throw new Error("Local task export exceeds the supported file size.");
  }
  return result;
}
