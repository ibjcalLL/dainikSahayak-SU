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
const longIndic = "ক্ষ".repeat(60);
const bounded = collectSpeechTranscript([{ 0: { transcript: longIndic }, isFinal: true }]);
assert.ok(bounded.preview.length <= 100, "voice preview respects the query field's 100 UTF-16 unit limit");
assert.equal(bounded.preview, "ক্ষ".repeat(33), "voice truncation preserves complete Bengali conjunct graphemes");
assert.equal(bounded.final, "ক্ষ".repeat(33), "final voice query is bounded before entering the search field");
const longEmoji = "👨‍👩‍👧‍👦".repeat(20);
const emojiBounded = collectSpeechTranscript([{ 0: { transcript: longEmoji }, isFinal: true }]);
assert.equal(emojiBounded.preview, "👨‍👩‍👧‍👦".repeat(9), "voice truncation never splits a multi-code-point emoji grapheme");

console.log("PASS: AI Mitra speech transcript accumulation, finalization and bounded grapheme-safe input");

assert.deepEqual(collectSpeechTranscript([
  { 0: { transcript: 42 }, isFinal: true },
  { 0: { transcript: null }, isFinal: "true" }, null,
  { 0: { transcript: "safe phrase" }, isFinal: true }
]), { preview: "safe phrase", final: "safe phrase" });
