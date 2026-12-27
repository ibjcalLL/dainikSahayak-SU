import assert from "node:assert/strict";
import {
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

console.log("PASS: 14 catalogue payload validation checks");
