const MAX_FILENAME_LENGTH = 80;

/** Build a portable download name from an optional user-facing institution label. */
export function buildLeaveDraftFilename(label = "leave-application-draft"): string {
  if (typeof label !== "string") throw new Error("A valid export filename label is required.");
  const normalized = label.normalize("NFC").trim()
    .replace(/[\\/:*?"<>|\\u0000-\\u001f\\u007f]/g, "-")
    .replace(/\\s+/g, "-")
    .replace(/-+/g, "-")
    .replace(/^[.-]+|[.-]+$/g, "")
    .slice(0, MAX_FILENAME_LENGTH)
    .replace(/[.-]+$/g, "");
  return `${normalized || "leave-application-draft"}.txt`;
}
