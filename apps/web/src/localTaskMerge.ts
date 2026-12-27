import { createUniqueTaskId } from "./taskStore.ts";
import type { LocalTaskExportInput } from "./localTaskExport";
import { isValidLocalTaskRecord, MAX_LOCAL_TASKS } from "./localTaskContract.ts";

function readDenseTaskArray(value: unknown): LocalTaskExportInput[] {
  try {
    if (!Array.isArray(value) || Object.getPrototypeOf(value) !== Array.prototype) throw new Error();
    const keys = Reflect.ownKeys(value);
    if (keys.length !== value.length + 1 || keys.some(key => key !== "length"
      && (typeof key !== "string" || !/^(0|[1-9]\\d*)$/.test(key) || Number(key) >= value.length))) throw new Error();
    const result: LocalTaskExportInput[] = [];
    for (let index = 0; index < value.length; index += 1) {
      const descriptor = Object.getOwnPropertyDescriptor(value, String(index));
      if (!descriptor || !descriptor.enumerable || !("value" in descriptor)) throw new Error();
      result.push(descriptor.value as LocalTaskExportInput);
    }
    return result;
  } catch {
    throw new Error("Invalid local task import merge input.");
  }
}

/** Add imported tasks without replacing existing tasks or creating ID collisions. */
export function mergeImportedTasks(
  existing: readonly LocalTaskExportInput[],
  incoming: readonly LocalTaskExportInput[],
  createId: (reservedIds: readonly number[]) => number = createUniqueTaskId,
): LocalTaskExportInput[] {
  if (typeof createId !== "function") throw new Error("Invalid local task import merge input.");
  const safeExisting = readDenseTaskArray(existing);
  const safeIncoming = readDenseTaskArray(incoming);
  if (safeExisting.length + safeIncoming.length > MAX_LOCAL_TASKS) {
    throw new Error("Import would exceed the 500-task local storage limit. No tasks were added.");
  }
  const existingIds = new Set<number>();
  for (const task of safeExisting) {
    if (!isValidLocalTaskRecord(task) || existingIds.has(task.id)) {
      throw new Error("Existing local tasks are invalid or contain duplicate IDs.");
    }
    existingIds.add(task.id);
  }
  const incomingIds = new Set<number>();
  for (const task of safeIncoming) {
    if (!isValidLocalTaskRecord(task) || incomingIds.has(task.id)) {
      throw new Error("Imported tasks are invalid or contain duplicate IDs.");
    }
    incomingIds.add(task.id);
  }
  const reservedIds = new Set([...existingIds, ...incomingIds]);
  const imported = safeIncoming.map((task) => {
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
    ...safeExisting.map(task => ({ id: task.id, title: task.title, completed: task.completed })),
    ...imported,
  ];
}
