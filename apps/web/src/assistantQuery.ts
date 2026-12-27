import { segmentGraphemes } from "./indicSpeech.ts";

export const MAX_ASSISTANT_QUERY_LENGTH = 100;

export function normalizeAssistantQuery(value: string): string {
  if (typeof value !== "string") throw new Error("Assistant query must be text.");
  const normalized = value.normalize("NFC").replace(/\s+/gu, " ").trim();
  const hasUnsafeControl = Array.from(normalized).some(character => {
    const category = /\p{Cc}/u.test(character) ? "Cc"
      : /\p{Cf}/u.test(character) ? "Cf"
      : /\p{Cs}/u.test(character) ? "Cs" : "";
    // ZWJ/ZWNJ are meaningful in Indic shaping and emoji sequences; reject
    // other format controls (including bidi overrides) and malformed surrogates.
    return category === "Cc" || category === "Cs"
      || (category === "Cf" && character !== "\u200c" && character !== "\u200d");
  });
  if (hasUnsafeControl) {
    throw new Error("Assistant query contains unsupported control characters.");
  }
  if (normalized.length < 2) throw new Error("Enter at least two characters.");
  if (segmentGraphemes(normalized).length > MAX_ASSISTANT_QUERY_LENGTH) {
    throw new Error("Assistant query is too long. Use 100 characters or fewer.");
  }
  return normalized;
}
