export type LeaveDraftResponse = {
  module_code: "mod_01";
  module_name: string;
  draft_language: "en" | "bn" | "bn-Latn" | "hi" | "hi-Latn";
  context: "school" | "office";
  reason_category: "personal" | "family" | "health" | "academic" | "other";
  inclusive_days: number;
  date_counting: "inclusive";
  draft: string;
  persistence: "not_saved";
  notice: string;
};

/** Validate untrusted API JSON before it enters the editable draft state. */
export function parseLeaveDraftResponse(value: unknown): LeaveDraftResponse {
  if (!value || typeof value !== "object" || Array.isArray(value)) {
    throw new Error("The server returned an invalid leave draft response.");
  }
  const record = value as Record<string, unknown>;
  const valid = record.module_code === "mod_01"
    && typeof record.module_name === "string" && record.module_name.length > 0
    && ["en", "bn", "bn-Latn", "hi", "hi-Latn"].includes(String(record.draft_language))
    && (record.context === "school" || record.context === "office")
    && ["personal", "family", "health", "academic", "other"].includes(String(record.reason_category))
    && Number.isSafeInteger(record.inclusive_days) && Number(record.inclusive_days) >= 1 && Number(record.inclusive_days) <= 366
    && record.date_counting === "inclusive"
    && typeof record.draft === "string" && record.draft.trim().length > 0 && record.draft.length <= 100_000
    && record.persistence === "not_saved"
    && typeof record.notice === "string" && record.notice.length <= 1000;
  if (!valid) throw new Error("The server returned an invalid leave draft response.");
  return record as LeaveDraftResponse;
}
