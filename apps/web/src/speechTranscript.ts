import { segmentGraphemes } from "./indicSpeech.ts";

export type SpeechResultLike = {
  0?: { transcript?: string };
  isFinal: boolean;
};

export type SpeechTranscript = {
  preview: string;
  final: string | null;
};

const MAX_TRANSCRIPT_LENGTH = 100;

function limitTranscript(value: string): string {
  let result = "";
  for (const grapheme of segmentGraphemes(value.trim())) {
    if (result.length + grapheme.length > MAX_TRANSCRIPT_LENGTH) break;
    result += grapheme;
  }
  return result.trim();
}

/**
 * Collects the complete recognition result list so earlier finalized phrases
 * are not lost when the browser appends a newer interim result. Speech input
 * is bounded to the same 100 UTF-16 code-unit limit as the visible query field,
 * without cutting an Indic conjunct or emoji grapheme in half.
 */
export function collectSpeechTranscript(results: ArrayLike<SpeechResultLike>): SpeechTranscript {
  const entries = Array.from(results, result => {
    const transcript = result?.[0]?.transcript;
    return { text: typeof transcript === "string" ? transcript.trim() : "", isFinal: result?.isFinal === true };
  }).filter(result => result.text.length > 0);
  const preview = limitTranscript(entries.map(result => result.text).join(" "));
  const last = entries[entries.length - 1];
  const final = last?.isFinal
    ? limitTranscript(entries.filter(result => result.isFinal).map(result => result.text).join(" ")) || null
    : null;
  return { preview, final };
}
