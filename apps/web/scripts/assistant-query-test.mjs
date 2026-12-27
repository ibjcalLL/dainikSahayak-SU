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
assert.equal(normalizeAssistantQuery("ক্ষ".repeat(100)), "ক্ষ".repeat(100), "100 Bengali conjunct graphemes fit the query limit");
assert.throws(() => normalizeAssistantQuery("ক্ষ".repeat(101)), /100 characters/, "101 Bengali conjunct graphemes exceed the query limit");
assert.equal(normalizeAssistantQuery("👨‍👩‍👧‍👦".repeat(100)), "👨‍👩‍👧‍👦".repeat(100), "family emoji sequences count as one grapheme each");
assert.equal(normalizeAssistantQuery("ক্‌ষ"), "ক্‌ষ", "Bengali ZWNJ shaping controls are preserved");
assert.equal(normalizeAssistantQuery("👨‍👩‍👧‍👦"), "👨‍👩‍👧‍👦", "emoji ZWJ sequences are preserved");
console.log("PASS: 13 AI Mitra query validation checks");
