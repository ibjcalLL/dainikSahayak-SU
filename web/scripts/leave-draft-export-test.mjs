import assert from "node:assert/strict";
import { buildLeaveDraftExport } from "../src/leaveDraftExport.ts";

const draft = "To,\nThe Principal\n\nআমি ছুটির আবেদন করছি।\n";
const blob = buildLeaveDraftExport(draft);
assert.equal(blob.type, "text/plain;charset=utf-8");
assert.equal(await blob.text(), draft, "export must preserve edited Unicode text exactly");
assert.throws(() => buildLeaveDraftExport("  "), /non-empty/);
assert.throws(() => buildLeaveDraftExport(null), /non-empty/);
console.log("Leave draft export tests passed.");
