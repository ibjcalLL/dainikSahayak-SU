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


export type SensitiveDisclosureKind = "password" | "pin" | "otp" | "card-security-code" | "access-token" | "api-key";

/** Detect likely secrets before a query is sent; returns only a category, never extracts the value. */
export function detectSensitiveDisclosure(query: string): SensitiveDisclosureKind | null {
  if (typeof query !== "string") return null;
  const text = query.normalize("NFC").replace(/\s+/gu, " ").trim();
  if (/\bbearer\s+[A-Za-z0-9._~+\/-]{20,}/iu.test(text)) return "access-token";
  // Detect common API-key, cloud credential, private-key and credentialed-URL
  // formats locally; never extract, retain or log the credential value.
  if (/(?:\\bsk-[A-Za-z0-9_-]{20,}|\\bgh[pousr]_[A-Za-z0-9]{20,}|\\bgithub_pat_[A-Za-z0-9_]{20,}|\\bAKIA[0-9A-Z]{16}\\b|\\bAIza[0-9A-Za-z_-]{35}\\b|\\bxox[baprs]-[A-Za-z0-9-]{10,}\\b)/u.test(text)) return "api-key";
  if (/-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/iu.test(text)) return "api-key";
  if (/\\b(?:postgres(?:ql)?|mysql|mongodb(?:\\+srv)?):\\/\\/[^:\\s/]+:[^@\\s/]+@/iu.test(text)) return "api-key";
  // Accept conversational forms ("my password abc", "PIN 1234") without
  // flagging help-seeking phrases such as "reset password".
  if (/(?:password|passcode|পাসওয়ার্ড|पासवर्ड)\s*(?:(?:is|:|=|হলো|है)\s*)?(?!reset\b|change\b|forgot\b|manager\b|policy\b|help\b)[^\s,;]{4,}/iu.test(text)) return "password";
  if (/(?:\b(?:upi\s*)?pin\b|পিন|पिन)\s*(?:(?:is|:|=|হলো|है)\s*)?[0-9০-৯०-९]{4,6}/iu.test(text)) return "pin";
  if (/(?:\botp\b|one[ -]?time\s+(?:password|code)|ওটিপি|ओटीपी)\s*(?:(?:is|:|=|হলো|है)\s*)?[0-9০-৯०-९]{4,8}/iu.test(text)) return "otp";
  if (/(?:\bcvv\b|\bcvc\b|security\s+code)\s*(?:(?:is|:|=)\s*)?[0-9]{3,4}\b/iu.test(text)) return "card-security-code";
  return null;
}
