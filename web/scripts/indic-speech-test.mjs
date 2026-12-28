import assert from "node:assert/strict";
import { detectIndicLanguage, segmentGraphemes, toIndicPhonemePreview } from "../src/indicSpeech.ts";

const fixtures = [
  ["বাংলা", "bn"], ["অসমীয়া", "bn"], ["हिन्दी", "hi"], ["ગુજરાતી", "gu"],
  ["ਪੰਜਾਬੀ", "pa"], ["ଓଡ଼ିଆ", "or"], ["தமிழ்", "ta"], ["తెలుగు", "te"],
  ["ಕನ್ನಡ", "kn"], ["മലയാളം", "ml"], ["සිංහල", "si"], ["ꯃꯤꯇꯩ", "mni"],
  ["ᱥᱟᱱᱛᱟᱲᱤ", "sat"]
];
for (const [sample, language] of fixtures) {
  assert.equal(detectIndicLanguage(sample), language, `language detection: ${sample}`);
  assert.ok(segmentGraphemes(sample).length > 0, `grapheme segmentation: ${sample}`);
}
assert.match(toIndicPhonemePreview("বাংলা")?.ipa ?? "", /b|ɔ/u);
assert.match(toIndicPhonemePreview("नमस्ते")?.ipa ?? "", /n/u);
assert.equal(toIndicPhonemePreview("தமிழ்"), null, "unimplemented phonetic models are not guessed");

const originalSegmenter = Intl.Segmenter;
try {
  Object.defineProperty(Intl, "Segmenter", { configurable: true, value: undefined });
  assert.deepEqual(segmentGraphemes("কি"), ["কি"], "fallback keeps Bengali vowel signs with base consonants");
  assert.deepEqual(segmentGraphemes("क्ष"), ["क्ष"], "fallback keeps Indic virama conjuncts intact");
  assert.deepEqual(segmentGraphemes("क्‍ष"), ["क्‍ष"], "fallback keeps Indic joiner conjuncts intact");
  assert.deepEqual(segmentGraphemes("ශ්‍රී"), ["ශ්‍රී"], "fallback keeps Sinhala virama sequences intact");
  assert.deepEqual(segmentGraphemes("👍🏽"), ["👍🏽"], "fallback keeps emoji skin-tone modifiers attached");
  assert.deepEqual(segmentGraphemes("🇮🇳🇺🇸"), ["🇮🇳", "🇺🇸"], "fallback pairs regional indicators into flags");
  assert.deepEqual(segmentGraphemes("👩‍👩‍👧‍👦"), ["👩‍👩‍👧‍👦"], "fallback keeps emoji ZWJ families intact");
  assert.deepEqual(segmentGraphemes("\r\n"), ["\r\n"], "fallback keeps CRLF as one grapheme");
} finally {
  Object.defineProperty(Intl, "Segmenter", { configurable: true, value: originalSegmenter });
}
console.log(`PASS ${fixtures.length} Indic language detection fixtures, Bengali/Hindi phonetic previews and legacy-WebView grapheme fallback.`);
