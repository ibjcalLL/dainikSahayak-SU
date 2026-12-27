export type LeaveDraftHistory = {
  past: string[];
  present: string;
  future: string[];
};

export const LEAVE_DRAFT_HISTORY_LIMIT = 20;

export function createLeaveDraftHistory(initialDraft: string): LeaveDraftHistory {
  return { past: [], present: initialDraft, future: [] };
}

export function updateLeaveDraftHistory(
  history: LeaveDraftHistory,
  nextDraft: string
): LeaveDraftHistory {
  if (nextDraft === history.present) return history;
  return {
    past: [...history.past, history.present].slice(-LEAVE_DRAFT_HISTORY_LIMIT),
    present: nextDraft,
    future: []
  };
}

export function undoLeaveDraftHistory(history: LeaveDraftHistory): LeaveDraftHistory {
  if (history.past.length === 0) return history;
  const previous = history.past[history.past.length - 1];
  return {
    past: history.past.slice(0, -1),
    present: previous,
    future: [history.present, ...history.future]
  };
}

export function redoLeaveDraftHistory(history: LeaveDraftHistory): LeaveDraftHistory {
  if (history.future.length === 0) return history;
  const [next, ...future] = history.future;
  return {
    past: [...history.past, history.present].slice(-LEAVE_DRAFT_HISTORY_LIMIT),
    present: next,
    future
  };
}
