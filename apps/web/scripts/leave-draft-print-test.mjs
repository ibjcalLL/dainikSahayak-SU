import assert from "node:assert/strict";
import { buildLeaveDraftPrintDocument } from "../src/leaveDraftPrint.ts";

const blob = buildLeaveDraftPrintDocument("বাংলা আবেদন\\n<script>alert(1)</script> & 'quoted'");
assert.equal(blob.type, "text/html;charset=utf-8");
const html = await blob.text();
assert.match(html, /বাংলা আবেদন/);
assert.match(html, /&lt;script&gt;alert\(1\)&lt;\\/script&gt;/);
assert.match(html, /&amp; &quot;quoted&quot;/);
assert.match(html, /default-src 'none'/);
assert.doesNotMatch(html, /<script>/i);
assert.throws(() => buildLeaveDraftPrintDocument(" "), /non-empty/);
assert.throws(() => buildLeaveDraftPrintDocument("x".repeat(100001)), /100 KB/);
console.log("Leave draft printable export tests passed.");
