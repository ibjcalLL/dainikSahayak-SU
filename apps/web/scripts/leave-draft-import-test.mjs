import assert from "node:assert/strict";
import { readLeaveDraftImport } from "../src/leaveDraftImport.ts";

const file = (value, type = "text/plain", size = new TextEncoder().encode(value).byteLength) => ({
  type, size, async text() { return value; }
});
assert.equal(await readLeaveDraftImport(file("বাংলা আবেদন\\nOffice leave")), "বাংলা আবেদন\\nOffice leave");
assert.equal(await readLeaveDraftImport(file("Draft", "")), "Draft");
assert.equal(await readLeaveDraftImport(file("line one\\r\\nline two")), "line one\\r\\nline two");
await assert.rejects(readLeaveDraftImport(file(" ")), /empty|unsupported/);
await assert.rejects(readLeaveDraftImport(file("draft", "application/octet-stream")), /plain-text/);
await assert.rejects(readLeaveDraftImport(file("draft", "text/plain", 100001)), /plain-text/);
await assert.rejects(readLeaveDraftImport(file("draft", "text/plain", 1)), /control characters/);
await assert.rejects(readLeaveDraftImport(file("bad" + String.fromCharCode(0) + "text")), /control characters/);
await assert.rejects(readLeaveDraftImport(file("bad" + String.fromCodePoint(0x202e) + "text")), /control characters/);
await assert.rejects(readLeaveDraftImport({ type: "text/plain", size: 4, text: "not a function" }), /plain-text/);
console.log("Leave draft import tests passed.");
