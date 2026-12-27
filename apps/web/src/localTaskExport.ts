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

/**
 * Build a deliberately narrow export. Explicit field projection prevents
 * accidental disclosure if task records later acquire private/internal fields.
 */
export function buildLocalTaskExport(
  tasks: readonly LocalTaskExportInput[],
  exportedAt = new Date().toISOString(),
): LocalTaskExport {
  if (!Array.isArray(tasks) || tasks.length > 500) {
    throw new Error("Local task export exceeds the supported task limit.");
  }
  if (typeof exportedAt !== "string" || !Number.isFinite(Date.parse(exportedAt))
    || new Date(exportedAt).toISOString() !== exportedAt) {
    throw new Error("Local task export timestamp is invalid.");
  }

  const seenIds = new Set<number>();
  const safeTasks = tasks.map((task) => {
    if (
      !task || typeof task !== "object"
      || !Number.isSafeInteger(task.id) || task.id < 0
      || typeof task.title !== "string" || task.title.trim().length === 0
      || task.title.length > 240
      || typeof task.completed !== "boolean"
      || /[\\p{Cc}\\p{Cs}]/u.test(task.title)
      || /[\\p{Cf}]/u.test(task.title.replace(/[\\u200c\\u200d]/gu, ""))
      || seenIds.has(task.id)
    ) {
      throw new Error("Local task export contains an invalid task.");
    }
    seenIds.add(task.id);
    return { id: task.id, title: task.title.trim(), completed: task.completed };
  });

  return {
    format: "dainik-sahayak-local-task-export",
    version: 1,
    exportedAt,
    scope: "This browser's local dashboard tasks only; not a full account export.",
    taskCount: safeTasks.length,
    tasks: safeTasks,
  };
}
