const SUPPORTED_PRINT_LANGUAGES = new Set(["en", "bn", "bn-Latn", "hi", "hi-Latn"]);

function escapeHtml(value: string): string {
  return value.replace(/[&<>"']/g, character => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[character]!);
}

/** Create a self-contained, script-free HTML document for user-triggered printing. */
export function buildLeaveDraftPrintDocument(draft: string, language = "en"): Blob {
  if (typeof draft !== "string" || draft.trim().length === 0 || new TextEncoder().encode(draft).byteLength > 100_000) {
    throw new Error("A non-empty leave draft within 100 KB is required for printable export.");
  }
  if (typeof language !== "string" || !SUPPORTED_PRINT_LANGUAGES.has(language)) {
    throw new Error("A supported document language is required for printable export.");
  }
  const safeText = escapeHtml(draft);
  const html = `<!doctype html><html lang="${language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"><title>Leave application draft</title><style>body{font:16px/1.6 system-ui,sans-serif;max-width:760px;margin:40px auto;padding:0 20px;color:#17233d}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}@media print{body{margin:0;max-width:none}}</style></head><body><main><h1>Leave application draft</h1><pre>${safeText}</pre></main></body></html>`;
  return new Blob([html], { type: "text/html;charset=utf-8" });
}
