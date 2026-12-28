const MAX_PRINT_DOCUMENT_BYTES = 100_000;
const SUPPORTED_DOCUMENT_LANGUAGES = new Set(["en", "bn", "bn-Latn", "hi", "hi-Latn"]);
function escapeHtml(value: string): string {
  return value.replace(/[&<>"']/g, character => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[character]!);
}
function rejectUnsafeControls(value: string): void {
  for (const character of value) {
    const code = character.codePointAt(0)!;
    if ((code <= 0x1f && code !== 0x09 && code !== 0x0a && code !== 0x0d) || (code >= 0x7f && code <= 0x9f) || (code >= 0x202a && code <= 0x202e) || (code >= 0x2066 && code <= 0x2069)) {
      throw new Error("The document contains unsupported control or directional override characters.");
    }
  }
}
export type PrintableTextDocumentOptions = { title: string; content: string; language?: string };
/** Build a self-contained, script-free, bounded HTML document suitable for browser printing. */
export function buildPrintableTextDocument({ title, content, language = "en" }: PrintableTextDocumentOptions): Blob {
  if (typeof title !== "string" || title.trim().length === 0 || Array.from(title).length > 160) throw new Error("A non-empty document title of at most 160 characters is required.");
  if (typeof content !== "string" || content.trim().length === 0 || new TextEncoder().encode(content).byteLength > MAX_PRINT_DOCUMENT_BYTES) throw new Error("A non-empty document within 100 KB is required for printable export.");
  if (typeof language !== "string" || !SUPPORTED_DOCUMENT_LANGUAGES.has(language)) throw new Error("A supported document language is required for printable export.");
  rejectUnsafeControls(title); rejectUnsafeControls(content);
  const html = `<!doctype html><html lang="${language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"><meta name="color-scheme" content="light"><title>${escapeHtml(title)}</title><style>
    @page{size:auto;margin:18mm}
    html{background:#fff;color:#17233d}
    body{font:16px/1.65 system-ui,sans-serif;max-width:760px;margin:40px auto;padding:0 20px}
    h1{font-size:1.35rem;line-height:1.3;margin:0 0 1.5rem}
    pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;margin:0}
    @media print{html,body{background:#fff;color:#000}body{margin:0;max-width:none;padding:0}main{break-inside:auto}pre{orphans:3;widows:3}}
    @media screen{body{padding-bottom:3rem}}
    </style></head><body><main><h1>${escapeHtml(title)}</h1><pre>${escapeHtml(content)}</pre></main></body></html>`;
  return new Blob([html], { type: "text/html;charset=utf-8" });
}
