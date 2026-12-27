import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";

const auditPath = fileURLToPath(new URL("../../../docs/delivery/30-module-dependency-evidence-audit.json", import.meta.url));
const audit = JSON.parse(await readFile(auditPath, "utf8"));
const ids = audit.modules.map((module) => module.module_id);
const expectedIds = Array.from({ length: 102 }, (_, index) => `mod_${String(index + 1).padStart(2, "0")}`);
assert.equal(audit.summary.specifications_reviewed, 102);
assert.deepEqual(ids, expectedIds, "dependency evidence must cover each stable module ID exactly once and in order");
assert.equal(new Set(ids).size, 102, "module IDs must be unique");
for (const module of audit.modules) {
  assert.ok(module.specification_path.startsWith("docs/modules/specifications/"));
  for (const target of module.candidate_module_references) {
    assert.ok(new Set(ids).has(target), `${module.module_id} references unknown module ${target}`);
    assert.notEqual(target, module.module_id, `${module.module_id} cannot reference itself`);
  }
}
const candidateModules = audit.modules.filter((module) => module.candidate_module_references.length > 0);
const candidateCount = audit.modules.reduce((sum, module) => sum + module.candidate_module_references.length, 0);
assert.equal(candidateModules.length, audit.summary.modules_with_candidate_cross_module_references);
assert.equal(candidateCount, audit.summary.candidate_reference_count);
assert.equal(audit.summary.verified_dependency_edges, 0, "candidate references must not be promoted to verified dependencies");
assert.equal(audit.summary.modules_with_no_explicit_cross_module_reference_in_reviewed_sections, 102 - candidateModules.length);
console.log("Module dependency evidence test passed: 102 unique modules, 27 valid candidate references, 0 verified edges.");
