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


import {
  parseCatalogueSuggestionsPayload,
  parseUnifiedCataloguePayload,
} from "../src/cataloguePayload.ts";

const unifiedPage = {
  results: [
    { kind: "module", id: "mod_10", display_name: "Loan EMI Calculator", lifecycle_status: "planned" },
    { kind: "capability", id: "13", display_name: "Unified catalogue search", lifecycle_status: "implemented" },
  ],
  pagination: { limit: 20, offset: 0, total: 2, has_more: false, next_offset: null },
};
assert.deepEqual(parseUnifiedCataloguePayload(unifiedPage), unifiedPage);
assert.deepEqual(parseCatalogueSuggestionsPayload({ results: unifiedPage.results }), unifiedPage.results);
assert.throws(() => parseUnifiedCataloguePayload({ ...unifiedPage, pagination: { ...unifiedPage.pagination, has_more: true } }), /inconsistent pagination/);
assert.throws(() => parseUnifiedCataloguePayload({ ...unifiedPage, pagination: { ...unifiedPage.pagination, total: 141 } }), /invalid pagination/);
assert.throws(() => parseUnifiedCataloguePayload({ ...unifiedPage, results: [{ ...unifiedPage.results[0], id: "mod_1000" }] }), /unsupported result kind/);
assert.throws(() => parseUnifiedCataloguePayload({ ...unifiedPage, results: [unifiedPage.results[0], unifiedPage.results[0]] }), /duplicate results/);
assert.throws(() => parseCatalogueSuggestionsPayload({ results: Array.from({ length: 21 }, () => unifiedPage.results[0]) }), /invalid response/);
console.log("PASS: unified catalogue response, pagination and suggestion contract checks");
