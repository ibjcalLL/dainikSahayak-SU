import assert from "node:assert/strict";
import { buildLeaveDraftPrintDocument } from "../src/leaveDraftPrint.ts";

const blob = buildLeaveDraftPrintDocument("বাংলা আবেদন\\n<script>alert(1)</script> & 'quoted'", "bn");
assert.equal(blob.type, "text/html;charset=utf-8");
const html = await blob.text();
assert.ok(html.includes('<html lang="bn">'));
assert.ok(html.includes("বাংলা আবেদন"));
assert.ok(html.includes("&lt;script&gt;alert(1)&lt;/script&gt;"));
assert.ok(html.includes("&amp; &#39;quoted&#39;"));
assert.ok(html.includes("default-src 'none'"));
assert.ok(!html.includes("<script>"));
assert.throws(() => buildLeaveDraftPrintDocument(" "), /non-empty/);
assert.throws(() => buildLeaveDraftPrintDocument("x".repeat(100001)), /100 KB/);
assert.throws(() => buildLeaveDraftPrintDocument("বাংলা".repeat(20000)), /100 KB/);
assert.throws(() => buildLeaveDraftPrintDocument("draft", "xx"), /supported document language/);
assert.throws(() => buildLeaveDraftPrintDocument("draft", "<img>"), /supported document language/);
console.log("Leave draft printable export tests passed.");
