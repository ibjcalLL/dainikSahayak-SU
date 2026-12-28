import { buildPrintableTextDocument } from "./printableDocument.ts";
const PRINT_DOCUMENT_LABELS: Record<string, string> = {
  en: "Leave application draft", bn: "ছুটির আবেদনের খসড়া", "bn-Latn": "Chhutir abedoner khosra", hi: "अवकाश आवेदन का मसौदा", "hi-Latn": "Avakash aavedan ka masooda"
};
/** Create a localized, self-contained printable leave-application document. */
export function buildLeaveDraftPrintDocument(draft: string, language = "en"): Blob {
  const label = PRINT_DOCUMENT_LABELS[language];
  if (!label) throw new Error("A supported document language is required for printable export.");
  return buildPrintableTextDocument({ title: label, content: draft, language });
}
