export const LEAVE_DRAFT_MAX_CODE_POINTS = 20_000;

/** Count Unicode code points so Indic combining sequences and supplementary characters are not split. */
export function countLeaveDraftCodePoints(value: string): number {
  if (typeof value !== "string") throw new Error("Leave draft text must be a string.");
  return Array.from(value).length;
}

export function isLeaveDraftWithinLimit(value: string): boolean {
  return countLeaveDraftCodePoints(value) <= LEAVE_DRAFT_MAX_CODE_POINTS;
}
