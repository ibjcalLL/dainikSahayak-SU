import assert from "node:assert/strict";
import { buildLeaveDraftPrintDocument } from "../src/leaveDraftPrint.ts";

const draft = "বাংলা আবেদন\\n<script>alert(1)</script> & 'quoted'";
const blob = buildLeaveDraftPrintDocument(draft, "bn");
assert.equal(blob.type, "text/html;charset=utf-8");
const html = await blob.text();
assert.ok(html.includes('<html lang="bn">'));
assert.ok(html.includes("<title>ছুটির আবেদনের খসড়া</title>"));
assert.ok(html.includes("<h1>ছুটির আবেদনের খসড়া</h1>"));
assert.ok(html.includes("বাংলা আবেদন"));
assert.ok(html.includes("&lt;script&gt;alert(1)&lt;/script&gt;"));
assert.ok(html.includes("&amp; &#39;quoted&#39;"));
assert.ok(html.includes("default-src 'none'"));
assert.ok(html.includes("@page{size:auto;margin:18mm}"));
assert.ok(html.includes("orphans:3;widows:3"));
assert.ok(!html.includes("<script>"));

const localized = [
  ["en", "Leave application draft"],
  ["bn", "ছুটির আবেদনের খসড়া"],
  ["bn-Latn", "Chhutir abedoner khosra"],
  ["hi", "अवकाश आवेदन का मसौदा"],
  ["hi-Latn", "Avakash aavedan ka masooda"]
];
for (const [language, label] of localized) {
  const document = await buildLeaveDraftPrintDocument("A safe draft", language).text();
  assert.ok(document.includes(`<html lang="${language}">`));
  assert.ok(document.includes(`<title>${label}</title>`));
}
assert.equal(new TextEncoder().encode("x".repeat(100_000)).byteLength, 100_000);
assert.doesNotThrow(() => buildLeaveDraftPrintDocument("x".repeat(100_000)));
assert.throws(() => buildLeaveDraftPrintDocument(" "), /non-empty/);
assert.throws(() => buildLeaveDraftPrintDocument("x".repeat(100_001)), /100 KB/);
assert.throws(() => buildLeaveDraftPrintDocument("বাংলা".repeat(20_000)), /100 KB/);
assert.throws(() => buildLeaveDraftPrintDocument("draft", "xx"), /supported document language/);
assert.throws(() => buildLeaveDraftPrintDocument("draft", "<img>"), /supported document language/);
for (const unsafe of ["bad\\u0000text", "bad\\u007ftext", "bad\\u202etext", "bad\\u2066text"]) {
  assert.throws(() => buildLeaveDraftPrintDocument(unsafe), /control or directional override/);
}
assert.doesNotThrow(() => buildLeaveDraftPrintDocument("বাংলা\\nहिन्दी\\tעברית"));

console.log("Leave draft printable export tests passed.");
