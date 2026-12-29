import assert from "node:assert/strict";
import { getInterfaceLocale, getSpeechRecognitionLocale, SUPPORTED_INTERFACE_LANGUAGES } from "../src/languageContract.ts";

assert.deepEqual(SUPPORTED_INTERFACE_LANGUAGES, ["English", "বাংলা", "Banglish", "हिन्दी", "Hinglish"]);
const expected = [
  ["English", "en", "en-IN"],
  ["বাংলা", "bn", "bn-IN"],
  ["Banglish", "en", "bn-IN"],
  ["हिन्दी", "hi", "hi-IN"],
  ["Hinglish", "en", "hi-IN"]
];
for (const [language, html, speech] of expected) {
  assert.equal(getInterfaceLocale(language), html, `${language} interface locale`);
  assert.equal(getSpeechRecognitionLocale(language), speech, `${language} speech locale`);
}
assert.equal(getInterfaceLocale("unknown"), "en");
assert.equal(getSpeechRecognitionLocale("unknown"), "en-IN");
console.log("Language contract: 5 supported choices and safe fallbacks passed.");
