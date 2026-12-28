export type LeaveDraftHistory = {
  past: string[];
  present: string;
  future: string[];
};

export const LEAVE_DRAFT_HISTORY_LIMIT = 20;

function boundedRevisions(value: unknown): string[] {
  if (!Array.isArray(value)) throw new Error("Leave draft history must contain revision arrays.");
  const revisions: string[] = [];
  for (let index = 0; index < value.length; index += 1) {
    const descriptor = Object.getOwnPropertyDescriptor(value, String(index));
    if (!descriptor || !("value" in descriptor) || typeof descriptor.value !== "string") {
      throw new Error("Leave draft history contains an invalid revision.");
    }
    revisions.push(descriptor.value);
  }
  return revisions.slice(-LEAVE_DRAFT_HISTORY_LIMIT);
}

function normalizeHistory(value: LeaveDraftHistory): LeaveDraftHistory {
  if (!value || typeof value !== "object") throw new Error("Leave draft history is invalid.");
  const descriptors = Object.getOwnPropertyDescriptors(value);
  for (const key of ["past", "present", "future"]) {
    const descriptor = descriptors[key];
    if (!descriptor || !("value" in descriptor)) throw new Error("Leave draft history is invalid.");
  }
  if (typeof descriptors.present.value !== "string") throw new Error("Leave draft history is invalid.");
  return {
    past: boundedRevisions(descriptors.past.value),
    present: descriptors.present.value,
    future: boundedRevisions(descriptors.future.value)
  };
}

export function createLeaveDraftHistory(initialDraft: string): LeaveDraftHistory {
  if (typeof initialDraft !== "string") throw new Error("Leave draft text must be a string.");
  return { past: [], present: initialDraft, future: [] };
}

export function updateLeaveDraftHistory(history: LeaveDraftHistory, nextDraft: string): LeaveDraftHistory {
  const current = normalizeHistory(history);
  if (typeof nextDraft !== "string") throw new Error("Leave draft text must be a string.");
  if (nextDraft === current.present) return current;
  return {
    past: [...current.past, current.present].slice(-LEAVE_DRAFT_HISTORY_LIMIT),
    present: nextDraft,
    future: []
  };
}

export function undoLeaveDraftHistory(history: LeaveDraftHistory): LeaveDraftHistory {
  const current = normalizeHistory(history);
  if (current.past.length === 0) return current;
  const previous = current.past[current.past.length - 1];
  return {
    past: current.past.slice(0, -1),
    present: previous,
    future: [current.present, ...current.future].slice(0, LEAVE_DRAFT_HISTORY_LIMIT)
  };
}

export function redoLeaveDraftHistory(history: LeaveDraftHistory): LeaveDraftHistory {
  const current = normalizeHistory(history);
  if (current.future.length === 0) return current;
  const [next, ...future] = current.future;
  return {
    past: [...current.past, current.present].slice(-LEAVE_DRAFT_HISTORY_LIMIT),
    present: next,
    future
  };
}
