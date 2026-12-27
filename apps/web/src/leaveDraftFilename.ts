const MAX_FILENAME_LENGTH = 80;

/** Build a portable download name from an optional user-facing institution label. */
export function buildLeaveDraftFilename(label = "leave-application-draft"): string {
  if (typeof label !== "string") throw new Error("A valid export filename label is required.");
  const safe = Array.from(label.normalize("NFC").trim(), character => {
    const code = character.codePointAt(0)!;
    if ("/\\:*?\"<>|".includes(character) || code < 32 || code === 127) return "-";
    return character.trim() === "" ? "-" : character;
  }).join("").replace(/-+/g, "-").replace(/^[.-]+|[.-]+$/g, "");
  const bounded = safe.slice(0, MAX_FILENAME_LENGTH).replace(/[.-]+$/g, "");
  return `${bounded || "leave-application-draft"}.txt`;
}
