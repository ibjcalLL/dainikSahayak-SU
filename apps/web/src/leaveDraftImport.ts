const MAX_IMPORT_BYTES = 100_000;

/** Read only user-selected plain-text exports; never fetch a path or URL. */
export async function readLeaveDraftImport(file: Pick<File, "size" | "type" | "text">): Promise<string> {
  if (!file || typeof file.text !== "function" || !Number.isSafeInteger(file.size)
    || file.size < 1 || file.size > MAX_IMPORT_BYTES
    || (file.type !== "" && file.type !== "text/plain")) {
    throw new Error("Choose a non-empty plain-text leave draft smaller than 100 KB.");
  }
  const text = await file.text();
  if (typeof text !== "string" || text.trim().length === 0
    || new TextEncoder().encode(text).byteLength > MAX_IMPORT_BYTES
    || /[\\u0000-\\u0008\\u000b\\u000c\\u000e-\\u001f\\u007f-\\u009f\\u202a-\\u202e\\u2066-\\u2069]/u.test(text)) {
    throw new Error("The selected file is empty, too large, or contains unsupported control characters.");
  }
  return text;
}
