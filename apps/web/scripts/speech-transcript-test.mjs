import assert from "node:assert/strict";
import { collectSpeechTranscript } from "../src/speechTranscript.ts";

assert.deepEqual(collectSpeechTranscript([]), { preview: "", final: null });
assert.deepEqual(collectSpeechTranscript([{ 0: { transcript: "Namaste" }, isFinal: true }]), {
  preview: "Namaste", final: "Namaste"
});
assert.deepEqual(collectSpeechTranscript([
  { 0: { transcript: "Namaste" }, isFinal: true },
  { 0: { transcript: "Dainik" }, isFinal: false }
]), { preview: "Namaste Dainik", final: null },
"an appended interim result must not hide an earlier finalized phrase");
assert.deepEqual(collectSpeechTranscript([
  { 0: { transcript: "Namaste" }, isFinal: true },
  { 0: { transcript: "Dainik" }, isFinal: true }
]), { preview: "Namaste Dainik", final: "Namaste Dainik" });
assert.deepEqual(collectSpeechTranscript([
  { 0: { transcript: "  বাংলা " }, isFinal: true },
  { 0: { transcript: "সহায়ক " }, isFinal: true }
]), { preview: "বাংলা সহায়ক", final: "বাংলা সহায়ক" },
"Indic transcripts are trimmed and preserved");
console.log("PASS: AI Mitra speech transcript accumulation and finalization");
