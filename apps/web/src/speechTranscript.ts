export type SpeechResultLike = {
  0?: { transcript?: string };
  isFinal: boolean;
};

export type SpeechTranscript = {
  preview: string;
  final: string | null;
};

/**
 * Collects the complete recognition result list so earlier finalized phrases
 * are not lost when the browser appends a newer interim result.
 */
export function collectSpeechTranscript(results: ArrayLike<SpeechResultLike>): SpeechTranscript {
  const entries = Array.from(results, result => ({
    text: result[0]?.transcript?.trim() ?? "",
    isFinal: result.isFinal
  })).filter(result => result.text.length > 0);
  const preview = entries.map(result => result.text).join(" ").trim();
  const last = entries[entries.length - 1];
  const final = last?.isFinal
    ? entries.filter(result => result.isFinal).map(result => result.text).join(" ").trim() || null
    : null;
  return { preview, final };
}
