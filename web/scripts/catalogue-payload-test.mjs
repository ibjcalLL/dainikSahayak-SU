import assert from "node:assert/strict";
import {
  normalizeCatalogueSearchTerm,
  parseCapabilitySearchPayload,
  parseServiceSearchPayload,
} from "../src/cataloguePayload.ts";

const service = {
  module_code: "mod_21",
  display_name: "Name correction draft",
  lifecycle_status: null,
};
const capability = {
  capability_id: "34",
  display_name: "Low-bandwidth optimisation",
  lifecycle_status: "in_development",
};

assert.deepEqual(parseServiceSearchPayload({ results: [service] }), [service]);
assert.deepEqual(parseServiceSearchPayload({ results: [] }), []);
assert.deepEqual(parseCapabilitySearchPayload({ results: [capability] }), [capability]);
assert.deepEqual(parseCapabilitySearchPayload({ results: [] }), []);
assert.equal(normalizeCatalogueSearchTerm("  Cafe\u0301   Service  "), "Café Service", "search input is NFC-normalized and whitespace-collapsed");
assert.equal(normalizeCatalogueSearchTerm("বাংলা   সহায়তা"), "বাংলা সহায়তা", "Bengali catalogue queries are preserved");
assert.equal(normalizeCatalogueSearchTerm("ক্‌ষ"), "ক্‌ষ", "Bengali ZWNJ shaping control is preserved");
assert.equal(normalizeCatalogueSearchTerm("👨‍👩‍👧‍👦 help"), "👨‍👩‍👧‍👦 help", "emoji ZWJ sequences are preserved");
assert.throws(() => normalizeCatalogueSearchTerm("safe" + String.fromCharCode(0x202e) + "query"), /control characters/, "bidi override controls are rejected");
assert.throws(() => normalizeCatalogueSearchTerm("a"), /at least two/);
assert.throws(() => normalizeCatalogueSearchTerm("safe" + String.fromCharCode(0x202e) + "query"), /control characters/);
assert.throws(() => normalizeCatalogueSearchTerm("x".repeat(101)), /100 characters/);
assert.equal(normalizeCatalogueSearchTerm("  mod_26  "), "mod_26", "module IDs are trimmed before search");

assert.throws(() => parseServiceSearchPayload(null), /invalid response/);
assert.throws(() => parseServiceSearchPayload({ results: {} }), /invalid response/);
assert.throws(() => parseServiceSearchPayload({ results: [{ ...service, display_name: 7 }] }), /invalid service record/);
assert.throws(() => parseServiceSearchPayload({ results: Array.from({ length: 103 }, () => service) }), /invalid response/);
assert.throws(() => parseCapabilitySearchPayload({ results: [{ ...capability, capability_id: "" }] }), /invalid capability record/);
assert.throws(() => parseCapabilitySearchPayload({ results: Array.from({ length: 39 }, () => capability) }), /invalid response/);


assert.throws(() => parseServiceSearchPayload({ results: [{ ...service, module_code: "mod_9999" }] }), /invalid service record/);
assert.throws(() => parseServiceSearchPayload({ results: [{ ...service, display_name: "Unsafe" + String.fromCharCode(10) + "label" }] }), /invalid service record/);
assert.throws(() => parseCapabilitySearchPayload({ results: [{ ...capability, capability_id: "3" }] }), /invalid capability record/);
assert.throws(() => parseCapabilitySearchPayload({ results: [{ ...capability, display_name: "Unsafe" + String.fromCharCode(0) + "label" }] }), /invalid capability record/);

console.log("PASS: 23 catalogue payload and search normalization checks");
