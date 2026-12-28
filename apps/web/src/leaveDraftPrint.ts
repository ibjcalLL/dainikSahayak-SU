const PRINT_DOCUMENT_LABELS: Record<string, string> = {
  en: "Leave application draft",
  bn: "ছুটির আবেদনের খসড়া",
  "bn-Latn": "Chhutir abedoner khosra",
  hi: "अवकाश आवेदन का मसौदा",
  "hi-Latn": "Avakash aavedan ka masooda"
};
const SUPPORTED_PRINT_LANGUAGES = new Set(Object.keys(PRINT_DOCUMENT_LABELS));

function escapeHtml(value: string): string {
  return value.replace(/[&<>"']/g, character => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  })[character]!);
}

/** Create a self-contained, script-free document for browser print / Save as PDF. */
export function buildLeaveDraftPrintDocument(draft: string, language = "en"): Blob {
  if (typeof draft !== "string" || draft.trim().length === 0 || new TextEncoder().encode(draft).byteLength > 100_000) {
    throw new Error("A non-empty leave draft within 100 KB is required for printable export.");
  }
  if (typeof language !== "string" || !SUPPORTED_PRINT_LANGUAGES.has(language)) {
    throw new Error("A supported document language is required for printable export.");
  }
  for (const character of draft) {
    const code = character.codePointAt(0)!;
    if ((code <= 0x1f && code !== 0x09 && code !== 0x0a && code !== 0x0d)
      || (code >= 0x7f && code <= 0x9f)
      || (code >= 0x202a && code <= 0x202e)
      || (code >= 0x2066 && code <= 0x2069)) {
      throw new Error("The leave draft contains unsupported control or directional override characters.");
    }
  }
  const label = PRINT_DOCUMENT_LABELS[language];
  const safeText = escapeHtml(draft);
  const html = `<!doctype html><html lang="${language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"><meta name="color-scheme" content="light"><title>${label}</title><style>
    @page{size:auto;margin:18mm}
    html{background:#fff;color:#17233d}
    body{font:16px/1.65 system-ui,sans-serif;max-width:760px;margin:40px auto;padding:0 20px}
    h1{font-size:1.35rem;line-height:1.3;margin:0 0 1.5rem}
    pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;margin:0}
    @media print{html,body{background:#fff;color:#000}body{margin:0;max-width:none;padding:0}main{break-inside:auto}pre{orphans:3;widows:3}}
    @media screen{body{padding-bottom:3rem}}
    </style></head><body><main><h1>${label}</h1><pre>${safeText}</pre></main></body></html>`;
  return new Blob([html], { type: "text/html;charset=utf-8" });
}
