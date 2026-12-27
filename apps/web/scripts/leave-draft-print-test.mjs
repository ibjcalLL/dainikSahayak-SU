import assert from "node:assert/strict";
import { buildLeaveDraftPrintDocument } from "../src/leaveDraftPrint.ts";

const blob = buildLeaveDraftPrintDocument("বাংলা আবেদন\\n<script>alert(1)</script> & 'quoted'");
assert.equal(blob.type, "text/html;charset=utf-8");
const html = await blob.text();
assert.ok(html.includes("বাংলা আবেদন"));
assert.ok(html.includes("&lt;script&gt;alert(1)&lt;/script&gt;"));
assert.ok(html.includes("&amp; &#39;quoted&#39;"));
assert.ok(html.includes("default-src 'none'"));
assert.ok(!html.includes("<script>"));
assert.throws(() => buildLeaveDraftPrintDocument(" "), /non-empty/);
assert.throws(() => buildLeaveDraftPrintDocument("x".repeat(100001)), /100 KB/);
console.log("Leave draft printable export tests passed.");
