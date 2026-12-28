import assert from "node:assert/strict";
import { buildLeaveDraftExport } from "../src/leaveDraftExport.ts";

const draft = "To,\\nThe Principal\\n\\nআমি ছুটির আবেদন করছি।\\n";
const blob = buildLeaveDraftExport(draft);
assert.equal(blob.type, "text/plain;charset=utf-8");
assert.equal(await blob.text(), draft, "export must preserve edited Unicode text exactly");
assert.throws(() => buildLeaveDraftExport("  "), /non-empty/);
assert.throws(() => buildLeaveDraftExport(null), /non-empty/);

const exactLimit = "x".repeat(100_000);
assert.equal(new TextEncoder().encode(exactLimit).byteLength, 100_000);
assert.doesNotThrow(() => buildLeaveDraftExport(exactLimit));
assert.throws(() => buildLeaveDraftExport("x".repeat(100_001)), /100 KB/);
assert.throws(() => buildLeaveDraftExport("বাংলা".repeat(20_000)), /100 KB/);
console.log("Leave draft export tests passed.");
