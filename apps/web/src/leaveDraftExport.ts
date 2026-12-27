/** Build a plain-text export without changing or enriching user-edited content. */
export function buildLeaveDraftExport(draft: string): Blob {
  if (typeof draft !== "string" || draft.trim().length === 0) {
    throw new Error("A non-empty leave draft is required for export.");
  }
  return new Blob([draft], { type: "text/plain;charset=utf-8" });
}
