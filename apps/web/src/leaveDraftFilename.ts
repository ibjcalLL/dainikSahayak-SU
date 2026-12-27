const MAX_FILENAME_CODE_POINTS = 80;

/** Build a portable download name from an optional user-facing institution label. */
export function buildLeaveDraftFilename(label = "leave-application-draft"): string {
  if (typeof label !== "string") throw new Error("A valid export filename label is required.");
  let safe = "";
  for (const character of label.normalize("NFC").trim()) {
    const code = character.codePointAt(0)!;
    if ("/\\:*?\"<>|".includes(character) || code < 0x20 || (code >= 0x7f && code <= 0x9f)) {
      safe += "-";
    } else if (/\s/u.test(character)) {
      safe += "-";
    } else {
      safe += character;
    }
  }
  safe = safe.replace(/-+/g, "-").replace(/^[.-]+|[.-]+$/g, "");
  const bounded = Array.from(safe).slice(0, MAX_FILENAME_CODE_POINTS).join("").replace(/[.-]+$/g, "");
  return `${bounded || "leave-application-draft"}.txt`;
}
