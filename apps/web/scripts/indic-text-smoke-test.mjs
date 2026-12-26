import assert from "node:assert/strict";

const fixtures = [
  { id: "bn-basic", script: "Bengali", text: "বাংলা ভাষায় দৈনন্দিন সহায়তা" },
  { id: "hi-basic", script: "Devanagari", text: "दैनिक सहायता और जानकारी" },
  { id: "en-basic", script: "Latin", text: "Daily Helper — settings, search, and help" },
  { id: "bn-mixed", script: "Bengali + Latin", text: "বাংলা text এবং English শব্দ" },
  { id: "hi-mixed", script: "Devanagari + Latin", text: "हिंदी text और English शब्द" },
  { id: "gu-basic", script: "Gujarati", text: "ગુજરાતી ભાષા સહાય" },
  { id: "or-basic", script: "Odia", text: "ଓଡ଼ିଆ ଭାଷା ସହାୟତା" },
  { id: "pa-basic", script: "Gurmukhi", text: "ਪੰਜਾਬੀ ਭਾਸ਼ਾ ਸਹਾਇਤਾ" },
  { id: "ta-basic", script: "Tamil", text: "தமிழ் மொழி உதவி" },
  { id: "te-basic", script: "Telugu", text: "తెలుగు భాషా సహాయం" },
  { id: "kn-basic", script: "Kannada", text: "ಕನ್ನಡ ಭಾಷಾ ಸಹಾಯ" },
  { id: "ml-basic", script: "Malayalam", text: "മലയാളം ഭാഷാ സഹായം" },
  { id: "mni-basic", script: "Meetei Mayek", text: "ꯃꯤꯇꯩꯂꯣꯟ" },
  { id: "sat-basic", script: "Ol Chiki", text: "ᱥᱟᱱᱛᱟᱲᱤ" }
];

const segmenter = new Intl.Segmenter("und", { granularity: "grapheme" });
let failed = 0;

console.log("Indic text fixture smoke test (Unicode integrity only)");
for (const fixture of fixtures) {
  try {
    assert.ok(fixture.text.length > 0, "fixture must not be empty");
    assert.equal(fixture.text.includes("\uFFFD"), false, "fixture contains replacement character");
    assert.equal(fixture.text.normalize("NFC").normalize("NFC"), fixture.text.normalize("NFC"), "NFC must be idempotent");
    assert.equal([...fixture.text].join(""), fixture.text, "code-point iteration must preserve text");
    assert.ok([...segmenter.segment(fixture.text)].length > 0, "grapheme segmentation must produce segments");
    console.log(`PASS ${fixture.id} [${fixture.script}]`);
  } catch (error) {
    failed += 1;
    console.error(`FAIL ${fixture.id}: ${error.message}`);
  }
}

console.log(`Result: ${fixtures.length - failed}/${fixtures.length} fixture integrity checks passed.`);
console.log("NOTE: This script does not test font coverage, glyph shaping, visual layout, browser rendering, or accessibility.");
if (failed) process.exitCode = 1;
