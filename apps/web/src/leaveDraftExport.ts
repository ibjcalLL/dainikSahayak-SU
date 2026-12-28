const MAX_LEAVE_DRAFT_EXPORT_BYTES = 100_000;

/** Build a bounded plain-text export without changing user-edited content. */
export function buildLeaveDraftExport(draft: string): Blob {
  if (typeof draft !== "string" || draft.trim().length === 0) {
    throw new Error("A non-empty leave draft is required for export.");
  }
  const bytes = new TextEncoder().encode(draft).byteLength;
  if (bytes > MAX_LEAVE_DRAFT_EXPORT_BYTES) {
    throw new Error("The leave draft export must not exceed 100 KB.");
  }
  return new Blob([draft], { type: "text/plain;charset=utf-8" });
}
