import { calculateInclusiveLeaveDays } from "./leaveDraftDates.ts";

export type LeaveDateSnapshot = { startDate: string; endDate: string };
export type LeaveDateReview = "unchanged" | "changed" | "mismatch" | "invalid";

/** Compare current form dates with the exact dates used to request a generated draft. */
export function reviewLeaveDraftDates(
  generated: LeaveDateSnapshot,
  current: LeaveDateSnapshot,
  reportedInclusiveDays: number
): LeaveDateReview {
  if (current.startDate !== generated.startDate || current.endDate !== generated.endDate) return "changed";
  try {
    return calculateInclusiveLeaveDays(current.startDate, current.endDate) === reportedInclusiveDays
      ? "unchanged"
      : "mismatch";
  } catch {
    return "invalid";
  }
}
