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


export type SensitiveDisclosureKind = "password" | "pin" | "otp" | "card-security-code";

/** Detect likely secrets before a query is sent; returns only a category, never extracts the value. */
export function detectSensitiveDisclosure(query: string): SensitiveDisclosureKind | null {
  const text = query.normalize("NFC");
  if (/(?:password|passcode|পাসওয়ার্ড|पासवर्ड)\s*(?:is|:|=|হলো|है)\s*\S+/iu.test(text)) return "password";
  if (/(?:\b(?:upi\s*)?pin\b|পিন|पिन)\s*(?:is|:|=|হলো|है)\s*[0-9০-৯०-९]{4,6}/iu.test(text)) return "pin";
  if (/(?:\botp\b|one[ -]?time\s+(?:password|code)|ওটিপি|ओटीपी)\s*(?:is|:|=|হলো|है)\s*[0-9০-৯०-९]{4,8}/iu.test(text)) return "otp";
  if (/(?:\bcvv\b|\bcvc\b|security\s+code)\s*(?:(?:is|:|=)\s*)?\d{3,4}/iu.test(text)) return "card-security-code";
  return null;
}