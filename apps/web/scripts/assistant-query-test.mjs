import assert from "node:assert/strict";
import { MAX_ASSISTANT_QUERY_LENGTH, normalizeAssistantQuery } from "../src/assistantQuery.ts";

assert.equal(normalizeAssistantQuery("  loan   EMI  "), "loan EMI");
assert.equal(normalizeAssistantQuery("Cafe\u0301"), "Café", "query is normalized to NFC");
assert.equal(normalizeAssistantQuery("বাংলা সহায়তা"), "বাংলা সহায়তা", "Indic Unicode text is preserved");
assert.throws(() => normalizeAssistantQuery("a"), /at least two/);
assert.throws(() => normalizeAssistantQuery("safe\u0000query"), /control characters/);
assert.throws(() => normalizeAssistantQuery("safe\u202Equery"), /control characters/);
assert.throws(() => normalizeAssistantQuery("ab" + String.fromCharCode(0xD800)), /control characters/);
assert.throws(() => normalizeAssistantQuery("x".repeat(MAX_ASSISTANT_QUERY_LENGTH + 1)), /100 characters/);
assert.equal(Array.from(normalizeAssistantQuery("😀".repeat(100))).length, 100, "limit counts Unicode code points");
console.log("PASS: 8 AI Mitra query validation checks");
