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

const INVALID_RESPONSE = "The server returned an invalid leave draft response.";

/** Validate untrusted API JSON without invoking accessors on caller-supplied objects. */
export function parseLeaveDraftResponse(value: unknown): LeaveDraftResponse {
  try {
    if (!value || typeof value !== "object" || Array.isArray(value)) throw new Error(INVALID_RESPONSE);
    const prototype = Object.getPrototypeOf(value);
    if (prototype !== Object.prototype && prototype !== null) throw new Error(INVALID_RESPONSE);
    const descriptors = Object.getOwnPropertyDescriptors(value);
    const fields: Record<string, unknown> = Object.create(null);
    for (const [key, descriptor] of Object.entries(descriptors)) {
      if (!descriptor.enumerable || !("value" in descriptor)) throw new Error(INVALID_RESPONSE);
      fields[key] = descriptor.value;
    }
    const ownKeys = Reflect.ownKeys(value);
    const expectedKeys = new Set(["module_code", "module_name", "draft_language", "context", "reason_category", "inclusive_days", "date_counting", "draft", "persistence", "notice"]);
    if (ownKeys.length !== expectedKeys.size || ownKeys.some(key => typeof key !== "string" || !expectedKeys.has(key))) {
      throw new Error(INVALID_RESPONSE);
    }

    const valid = fields.module_code === "mod_01"
      && typeof fields.module_name === "string" && fields.module_name.trim().length > 0 && fields.module_name.length <= 120
      && ["en", "bn", "bn-Latn", "hi", "hi-Latn"].includes(String(fields.draft_language))
      && (fields.context === "school" || fields.context === "office")
      && ["personal", "family", "health", "academic", "other"].includes(String(fields.reason_category))
      && Number.isSafeInteger(fields.inclusive_days) && Number(fields.inclusive_days) >= 1 && Number(fields.inclusive_days) <= 366
      && fields.date_counting === "inclusive"
      && typeof fields.draft === "string" && fields.draft.trim().length > 0 && fields.draft.length <= 100_000
      && fields.persistence === "not_saved"
      && typeof fields.notice === "string" && fields.notice.trim().length > 0 && fields.notice.length <= 1000;
    if (!valid) throw new Error(INVALID_RESPONSE);
    return {
      module_code: "mod_01",
      module_name: fields.module_name as string,
      draft_language: fields.draft_language as LeaveDraftResponse["draft_language"],
      context: fields.context as LeaveDraftResponse["context"],
      reason_category: fields.reason_category as LeaveDraftResponse["reason_category"],
      inclusive_days: fields.inclusive_days as number,
      date_counting: "inclusive",
      draft: fields.draft as string,
      persistence: "not_saved",
      notice: fields.notice as string
    };
  } catch {
    throw new Error(INVALID_RESPONSE);
  }
}
