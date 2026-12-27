import { createUniqueTaskId } from "./taskStore.ts";
import type { LocalTaskExportInput } from "./localTaskExport";
import { isValidLocalTaskRecord, MAX_LOCAL_TASKS } from "./localTaskContract.ts";

/** Add imported tasks without replacing existing tasks or creating ID collisions. */
export function mergeImportedTasks(
  existing: readonly LocalTaskExportInput[],
  incoming: readonly LocalTaskExportInput[],
  createId: (reservedIds: readonly number[]) => number = createUniqueTaskId,
): LocalTaskExportInput[] {
  if (!Array.isArray(existing) || !Array.isArray(incoming) || typeof createId !== "function") {
    throw new Error("Invalid local task import merge input.");
  }
  if (existing.length + incoming.length > MAX_LOCAL_TASKS) {
    throw new Error("Import would exceed the 500-task local storage limit. No tasks were added.");
  }
  const existingIds = new Set<number>();
  for (const task of existing) {
    if (!isValidLocalTaskRecord(task) || existingIds.has(task.id)) {
      throw new Error("Existing local tasks are invalid or contain duplicate IDs.");
    }
    existingIds.add(task.id);
  }
  const incomingIds = new Set<number>();
  for (const task of incoming) {
    if (!isValidLocalTaskRecord(task) || incomingIds.has(task.id)) {
      throw new Error("Imported tasks are invalid or contain duplicate IDs.");
    }
    incomingIds.add(task.id);
  }
  const reservedIds = new Set([...existingIds, ...incomingIds]);
  const imported = incoming.map((task) => {
    let id = task.id;
    if (existingIds.has(id)) {
      id = createId([...reservedIds]);
      if (!Number.isSafeInteger(id) || id < 0 || reservedIds.has(id)) {
        throw new Error("A unique local task ID could not be allocated. No tasks were added.");
      }
      reservedIds.add(id);
    }
    return { id, title: task.title.trim(), completed: task.completed };
  });
  return [
    ...existing.map(task => ({ id: task.id, title: task.title, completed: task.completed })),
    ...imported,
  ];
}
