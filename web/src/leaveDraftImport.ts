const MAX_IMPORT_BYTES = 100_000;

function containsUnsafeControl(value: string): boolean {
  for (const character of value) {
    const code = character.codePointAt(0)!;
    if ((code <= 0x1f && code !== 0x09 && code !== 0x0a && code !== 0x0d)
      || (code >= 0x7f && code <= 0x9f)
      || (code >= 0x202a && code <= 0x202e)
      || (code >= 0x2066 && code <= 0x2069)) return true;
  }
  return false;
}

/** Read only user-selected plain-text exports; verify the declared and decoded UTF-8 sizes. */
export async function readLeaveDraftImport(file: Pick<File, "size" | "type" | "text">): Promise<string> {
  if (!file || typeof file.text !== "function" || !Number.isSafeInteger(file.size)
    || file.size < 1 || file.size > MAX_IMPORT_BYTES
    || (file.type !== "" && file.type !== "text/plain")) {
    throw new Error("Choose a non-empty plain-text leave draft smaller than 100 KB.");
  }
  const text = await file.text();
  if (typeof text !== "string" || text.trim().length === 0) {
    throw new Error("The selected file is empty, too large, or contains unsupported control characters.");
  }
  const actualBytes = new TextEncoder().encode(text).byteLength;
  if (actualBytes !== file.size || actualBytes > MAX_IMPORT_BYTES || containsUnsafeControl(text)) {
    throw new Error("The selected file is empty, too large, or contains unsupported control characters.");
  }
  return text;
}
