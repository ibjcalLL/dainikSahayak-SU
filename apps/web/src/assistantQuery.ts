import { segmentGraphemes } from "./indicSpeech.ts";

export const MAX_ASSISTANT_QUERY_LENGTH = 100;

export function normalizeAssistantQuery(value: string): string {
  if (typeof value !== "string") throw new Error("Assistant query must be text.");
  const normalized = value.normalize("NFC").replace(/\s+/gu, " ").trim();
  if (/[\p{Cc}\p{Cf}\p{Cs}]/u.test(normalized)) {
    throw new Error("Assistant query contains unsupported control characters.");
  }
  if (normalized.length < 2) throw new Error("Enter at least two characters.");
  if (segmentGraphemes(normalized).length > MAX_ASSISTANT_QUERY_LENGTH) {
    throw new Error("Assistant query is too long. Use 100 characters or fewer.");
  }
  return normalized;
}
