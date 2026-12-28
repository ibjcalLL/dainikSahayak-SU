export type AutomationTask = {
  id: number;
  title: string;
  completed: boolean;
  dueAt: number;
};

export type TaskAutomationRule = {
  id: string;
  enabled: boolean;
  trigger: "due-within";
  windowMinutes: number;
  action: "suggest-reminder";
};

export type TaskAutomationProposal = {
  ruleId: string;
  taskId: number;
  taskTitle: string;
  dueAt: number;
  suggestedAt: number;
  action: "suggest-reminder";
};

const MAX_DATE = 8_640_000_000_000_000;
const MAX_TASKS = 500;
const MAX_RULES = 100;
const MAX_WINDOW_MINUTES = 10_080;
const TASK_KEYS = new Set(["id", "title", "completed", "dueAt"]);
const RULE_KEYS = new Set(["id", "enabled", "trigger", "windowMinutes", "action"]);

function readOwnDataRecord(value: unknown, allowed: Set<string>): Record<string, unknown> | null {
  if (!value || typeof value !== "object" || Array.isArray(value)) return null;
  try {
    const prototype = Object.getPrototypeOf(value);
    if (prototype !== Object.prototype && prototype !== null) return null;
    const keys = Reflect.ownKeys(value);
    if (keys.some((key) => typeof key !== "string" || !allowed.has(key))) return null;
    const record: Record<string, unknown> = Object.create(null);
    for (const key of keys as string[]) {
      const descriptor = Object.getOwnPropertyDescriptor(value, key);
      if (!descriptor || !descriptor.enumerable || !("value" in descriptor)) return null;
      record[key] = descriptor.value;
    }
    return record;
  } catch {
    return null;
  }
}

function normalizeTasks(value: unknown): AutomationTask[] {
  if (!Array.isArray(value) || value.length > MAX_TASKS) throw new Error("Invalid automation task collection.");
  try {
    const keys = Reflect.ownKeys(value);
    if (keys.length !== value.length + 1 || keys.some((key) => key !== "length"
      && (typeof key !== "string" || !/^(0|[1-9]\d*)$/.test(key) || Number(key) >= value.length))) {
      throw new Error("Invalid automation task collection.");
    }
    const tasks: AutomationTask[] = [];
    for (let index = 0; index < value.length; index += 1) {
      const slot = Object.getOwnPropertyDescriptor(value, String(index));
      if (!slot || !slot.enumerable || !("value" in slot)) throw new Error("Invalid automation task collection.");
      const item = readOwnDataRecord(slot.value, TASK_KEYS);
      if (!item || !["id", "title", "completed", "dueAt"].every((key) => Object.hasOwn(item, key))
        || !Number.isSafeInteger(item.id) || Number(item.id) < 0
        || typeof item.title !== "string" || !item.title.trim() || item.title.length > 240
        || typeof item.completed !== "boolean"
        || !Number.isSafeInteger(item.dueAt) || Number(item.dueAt) < 0 || Number(item.dueAt) > MAX_DATE) {
        throw new Error("Invalid automation task record.");
      }
      tasks.push({ id: Number(item.id), title: item.title, completed: item.completed, dueAt: Number(item.dueAt) });
    }
    if (new Set(tasks.map((task) => task.id)).size !== tasks.length) throw new Error("Duplicate automation task ID.");
    return tasks;
  } catch (error) {
    if (error instanceof Error && (error.message.startsWith("Invalid automation") || error.message.startsWith("Duplicate automation"))) throw error;
    throw new Error("Invalid automation task collection.");
  }
}

function normalizeRules(value: unknown): TaskAutomationRule[] {
  if (!Array.isArray(value) || value.length > MAX_RULES) throw new Error("Invalid automation rule collection.");
  try {
    const keys = Reflect.ownKeys(value);
    if (keys.length !== value.length + 1 || keys.some((key) => key !== "length"
      && (typeof key !== "string" || !/^(0|[1-9]\d*)$/.test(key) || Number(key) >= value.length))) {
      throw new Error("Invalid automation rule collection.");
    }
    const rules: TaskAutomationRule[] = [];
    for (let index = 0; index < value.length; index += 1) {
      const slot = Object.getOwnPropertyDescriptor(value, String(index));
      if (!slot || !slot.enumerable || !("value" in slot)) throw new Error("Invalid automation rule collection.");
      const item = readOwnDataRecord(slot.value, RULE_KEYS);
      if (!item || !["id", "enabled", "trigger", "windowMinutes", "action"].every((key) => Object.hasOwn(item, key))
        || typeof item.id !== "string" || !/^[a-z0-9][a-z0-9_-]{0,63}$/i.test(item.id)
        || typeof item.enabled !== "boolean" || item.trigger !== "due-within"
        || !Number.isSafeInteger(item.windowMinutes) || Number(item.windowMinutes) < 1
        || Number(item.windowMinutes) > MAX_WINDOW_MINUTES || item.action !== "suggest-reminder") {
        throw new Error("Invalid automation rule record.");
      }
      rules.push({ id: item.id, enabled: item.enabled, trigger: "due-within",
        windowMinutes: Number(item.windowMinutes), action: "suggest-reminder" });
    }
    if (new Set(rules.map((rule) => rule.id)).size !== rules.length) throw new Error("Duplicate automation rule ID.");
    return rules;
  } catch (error) {
    if (error instanceof Error && (error.message.startsWith("Invalid automation") || error.message.startsWith("Duplicate automation"))) throw error;
    throw new Error("Invalid automation rule collection.");
  }
}

/**
 * Evaluate explicitly enabled rules and return proposals only. This function never
 * schedules notifications, changes tasks, accesses storage, or performs network calls.
 */
export function evaluateTaskAutomation(
  tasksInput: unknown,
  rulesInput: unknown,
  now = Date.now()
): TaskAutomationProposal[] {
  if (!Number.isSafeInteger(now) || now < 0 || now > MAX_DATE) throw new Error("Invalid automation evaluation time.");
  const tasks = normalizeTasks(tasksInput);
  const rules = normalizeRules(rulesInput).filter((rule) => rule.enabled);
  const proposals: TaskAutomationProposal[] = [];
  for (const rule of rules) {
    const windowEnd = Math.min(MAX_DATE, now + rule.windowMinutes * 60_000);
    for (const task of tasks) {
      if (task.completed || task.dueAt < now || task.dueAt > windowEnd) continue;
      proposals.push({ ruleId: rule.id, taskId: task.id, taskTitle: task.title,
        dueAt: task.dueAt, suggestedAt: now, action: rule.action });
    }
  }
  return proposals.sort((left, right) => left.dueAt - right.dueAt
    || left.ruleId.localeCompare(right.ruleId) || left.taskId - right.taskId);
}
