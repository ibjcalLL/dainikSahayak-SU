import assert from "node:assert/strict";
import { detectIndicScript, graphemeToPhoneme, phonemeToGrapheme } from "../src/indicPhonetics.ts";

const originalSegmenter = Intl.Segmenter;

const samples = [
  ["বাংলা", "Bengali", "b"],
  ["নমস্কার", "Bengali", "n"],
  ["नमस्ते", "Devanagari", "n"],
  ["ગુજરાતી", "Gujarati", "ɡ"],
  ["ਪੰਜਾਬੀ", "Gurmukhi", "p"],
  ["ଓଡ଼ିଆ", "Odia", "ɔ"],
  ["தமிழ்", "Tamil", "t"],
  ["తెలుగు", "Telugu", "t"],
  ["ಕನ್ನಡ", "Kannada", "k"],
  ["മലയാളം", "Malayalam", "m"]
];
for (const [text,script,expected] of samples) {
  assert.equal(detectIndicScript(text),script);
  assert.ok(graphemeToPhoneme(text).length > 0);
  assert.ok(graphemeToPhoneme(text).includes(expected));
}
assert.equal(phonemeToGrapheme("k", "Bengali"), "ক");
assert.equal(phonemeToGrapheme("k", "Devanagari"), "क");
assert.equal(graphemeToPhoneme("hello", "Latin"), "hello");
assert.equal(detectIndicScript(""), "Unknown");
try {
  Object.defineProperty(Intl, "Segmenter", { configurable: true, value: undefined });
  assert.ok(graphemeToPhoneme("কি", "Bengali").length > 0, "phonetic conversion supports legacy WebViews without Intl.Segmenter");
} finally {
  Object.defineProperty(Intl, "Segmenter", { configurable: true, value: originalSegmenter });
}
console.log(`PASS ${samples.length} Indic script detection and grapheme-to-phoneme samples; reverse mapping and fallback passed.`);
