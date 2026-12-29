import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
const html = await readFile(new URL("../index.html", import.meta.url), "utf8");
const css = await readFile(new URL("../src/indic-fonts.css", import.meta.url), "utf8");
const main = await readFile(new URL("../src/main.tsx", import.meta.url), "utf8");
const fonts = [
 ["NotoSansSymbols2","NotoSansSymbols2-Regular.ttf","Noto Sans Symbols 2"],
 ["NotoSansBengali","NotoSansBengali[wdth,wght].ttf","Noto Sans Bengali"],
 ["NotoSansDevanagari","NotoSansDevanagari[wdth,wght].ttf","Noto Sans Devanagari"],
 ["NotoSansGujarati","NotoSansGujarati[wdth,wght].ttf","Noto Sans Gujarati"],
 ["NotoSansGurmukhi","NotoSansGurmukhi[wdth,wght].ttf","Noto Sans Gurmukhi"],
 ["NotoSansOriya","NotoSansOriya[wdth,wght].ttf","Noto Sans Oriya"],
 ["NotoSansTamil","NotoSansTamil[wdth,wght].ttf","Noto Sans Tamil"],
 ["NotoSansTelugu","NotoSansTelugu[wdth,wght].ttf","Noto Sans Telugu"],
 ["NotoSansKannada","NotoSansKannada[wdth,wght].ttf","Noto Sans Kannada"],
 ["NotoSansMalayalam","NotoSansMalayalam[wdth,wght].ttf","Noto Sans Malayalam"],
 ["NotoSansSinhala","NotoSansSinhala[wdth,wght].ttf","Noto Sans Sinhala"],
 ["NotoSansMeeteiMayek","NotoSansMeeteiMayek[wght].ttf","Noto Sans Meetei Mayek"],
 ["NotoSansOlChiki","NotoSansOlChiki[wght].ttf","Noto Sans Ol Chiki"],
 ["NotoSansArabic","NotoSansArabic[wdth,wght].ttf","Noto Sans Arabic"],
 ["NotoNastaliqUrdu","NotoNastaliqUrdu[wght].ttf","Noto Nastaliq Urdu"]
];
for (const [folder,file,family] of fonts) {
  const asset = new URL(`../public/fonts/${folder}/${file}`, import.meta.url);
  const license = new URL(`../public/fonts/${folder}/OFL.txt`, import.meta.url);
  const bytes = await readFile(asset);
  assert.ok(bytes.length > 10000, `font asset missing/empty: ${file}`);
  assert.ok((await readFile(license, "utf8")).includes("SIL OPEN FONT LICENSE Version 1.1"), `OFL license missing: ${folder}`);
  assert.ok(css.includes(`font-family: "${family} Local"`), `@font-face missing: ${family}`);
  assert.ok(css.includes(`url("/fonts/${folder}/${file}")`), `font URL missing: ${file}`);
}
for (const family of ["Noto+Sans"]) assert.ok(html.includes(family), `Google Fonts fallback missing: ${family}`);
for (const lang of ["bn","hi","gu","pa","or","ta","te","kn","ml","si","mni","sat","ur","ar"]) assert.ok(css.includes(`:lang(${lang})`), `missing script fallback: ${lang}`);
assert.ok(css.includes("font-display: swap"), "font-display swap required");
assert.ok(css.includes("system-ui, sans-serif"), "system fallback required");
assert.ok(main.includes('import "./indic-fonts.css"'), "font stylesheet must be loaded");
console.log(`PASS Unicode font configuration: ${fonts.length} bundled TTFs, per-family OFL licenses, Google fallback and 14 script selectors.`);
console.log("NOTE: Source contract only; visual glyph shaping still requires browser/device QA.");
