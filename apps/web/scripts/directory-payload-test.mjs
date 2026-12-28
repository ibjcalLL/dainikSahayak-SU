import assert from "node:assert/strict";
import { parseCapabilityDirectoryPayload, parseModuleDirectoryPayload } from "../src/directoryPayload.ts";

const modules = [{ module_code: "mod_06", display_name: "Resume Builder", lifecycle_status: "in_development" }];
assert.deepEqual(parseModuleDirectoryPayload({ modules }), modules);
assert.throws(() => parseModuleDirectoryPayload({ modules: "not-an-array" }), /invalid response/);
assert.throws(() => parseModuleDirectoryPayload({ modules: [{ ...modules[0], module_code: "mod_6" }] }), /invalid record/);
assert.throws(() => parseModuleDirectoryPayload({ modules: [{ ...modules[0], display_name: "bad\u202Ename" }] }), /invalid record/);
assert.throws(() => parseModuleDirectoryPayload({ modules: Array.from({ length: 103 }, (_, index) => ({ ...modules[0], module_code: `mod_${String(index + 1).padStart(2, "0")}` })) }), /invalid response/);

const capabilities = [{ capability_id: "13", display_name: "Search across all services", lifecycle_status: "in_development" }];
assert.deepEqual(parseCapabilityDirectoryPayload({ capabilities }), capabilities);
assert.throws(() => parseCapabilityDirectoryPayload({ capabilities: [{ ...capabilities[0], capability_id: "138" }] }), /invalid record/);
assert.throws(() => parseCapabilityDirectoryPayload({ capabilities: Array.from({ length: 39 }, () => capabilities[0]) }), /invalid response/);

console.log("PASS: 8 module and capability directory payload validation checks");

assert.throws(() => parseModuleDirectoryPayload({ modules: [modules[0], modules[0]] }), /duplicate identifier/);
assert.throws(() => parseCapabilityDirectoryPayload({ capabilities: [capabilities[0], capabilities[0]] }), /duplicate identifier/);
console.log("PASS: duplicate directory identifiers are rejected");
