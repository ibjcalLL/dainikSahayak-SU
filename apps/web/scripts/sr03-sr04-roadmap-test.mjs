import assert from "node:assert/strict";
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(fileURLToPath(new URL("../../..", import.meta.url)));
const ledgerPath = resolve(root, "docs/delivery/33-sr03-sr04-implementation-dependency-roadmap.json");
const sr03Path = resolve(root, "docs/delivery/SR03_IMPLEMENTATION_MATRIX.json");
const sr03 = JSON.parse(readFileSync(sr03Path, "utf8"));
const ledger = JSON.parse(readFileSync(ledgerPath, "utf8"));
const sr04Path = resolve(root, "docs/delivery/SR04_IMPLEMENTATION_MATRIX.json");
const sr04 = JSON.parse(readFileSync(sr04Path, "utf8"));
assert.equal(sr04.modules.length, 102, "SR-04 matrix must contain 102 modules");
for (const module of sr04.modules) {
  for (const key of ["source_paths", "test_paths", "ui_paths"]) {
    assert.ok(Array.isArray(module[key]) && module[key].length > 0, `missing SR-04 ${key}: ${module.module_id}`);
    for (const item of module[key]) {
      const path = typeof item === "string" ? item : item.path;
      assert.ok(typeof path === "string" && exists(path), `stale SR-04 ${key} path ${module.module_id}: ${path}`);
    }
  }
  assert.equal(module.implementation_status, "partial_evidence_only");
  assert.equal(module.formal_acceptance, "not_accepted");
}
assert.equal(sr04.modules.filter((x) => x.ui_paths.length > 0).length, 102);
assert.equal(sr04.scope.formally_accepted, 0, "SR-04 UI mapping must not alter formal acceptance");

const exists = (path) => existsSync(resolve(root, path));

assert.equal(ledger.capability_mapping.length, 38, "SR-03 must contain exactly 38 capability rows");
assert.equal(sr03.capabilities.length, 38, "SR-03 implementation matrix must contain 38 capabilities");
for (const capability of sr03.capabilities) {
  assert.ok(Array.isArray(capability.ui_paths) && capability.ui_paths.length > 0, `missing SR-03 UI mapping: ${capability.capability_id}`);
  for (const item of capability.ui_paths) {
    assert.ok(typeof item.scope === "string" && item.scope.length > 0, `missing UI mapping scope: ${capability.capability_id}`);
    assert.ok(exists(item.path), `stale SR-03 UI mapping path ${capability.capability_id}: ${item.path}`);
  }
}
assert.equal(sr03.capabilities.filter((x) => x.ui_paths.length > 0).length, 38);
assert.equal(sr03.scope.formally_accepted, 0, "UI mapping must not alter formal acceptance");
assert.equal(ledger.module_mapping.length, 102, "SR-04 must contain exactly 102 module rows");
assert.deepEqual(ledger.capability_mapping.map((x) => x.id), Array.from({ length: 38 }, (_, i) => String(i + 1).padStart(2, "0")));
assert.deepEqual(ledger.module_mapping.map((x) => x.id), Array.from({ length: 102 }, (_, i) => `mod_${String(i + 1).padStart(2, "0")}`));

for (const row of ledger.capability_mapping) {
  assert.equal(row.owner, "Dr. Patitpaban Pal");
  assert.ok(exists(row.specification.path), `missing capability specification/register: ${row.id}`);
  for (const path of [...row.mapped_source_paths, ...row.mapped_test_paths]) assert.ok(exists(path), `stale capability evidence path ${row.id}: ${path}`);
  assert.equal(row.formal_acceptance, "not_accepted");
}
for (const row of ledger.module_mapping) {
  assert.equal(row.owner, "Dr. Patitpaban Pal");
  assert.ok(row.specification_path && exists(row.specification_path), `missing module specification: ${row.id}`);
  assert.ok(exists(row.capability_mapping.proposal_path), `missing capability mapping proposal: ${row.id}`);
  for (const path of [...row.source_paths, ...row.test_paths, ...row.ui_paths]) assert.ok(exists(path), `stale module evidence path ${row.id}: ${path}`);
  assert.equal(row.formal_acceptance, "not_accepted");
  assert.deepEqual(row.verified_module_dependencies, [], "candidate references must not be promoted to verified edges");
}
assert.equal(ledger.candidate_dependency_edges.length, 27);
assert.ok(ledger.candidate_dependency_edges.every((edge) => edge.status === "candidate_only" && edge.dependency_direction === "unknown"));
assert.equal(ledger.baseline.dependencies.verified_edges, 0);
assert.equal(ledger.baseline.dependencies.owner_validated_edges, 0);

const capabilityIds = ledger.capability_backlog.flatMap((wave) => wave.capability_ids);
assert.equal(new Set(capabilityIds).size, 38, "capability backlog must cover each capability exactly once");
assert.deepEqual([...capabilityIds].sort(), ledger.capability_mapping.map((x) => x.id).sort());
const moduleIds = ledger.module_backlog_groups.flatMap((group) => {
  const match = group.ids.match(/^mod_(\d{2,3})[-–]mod_(\d{2,3})$/);
  assert.ok(match, `invalid module wave range: ${group.ids}`);
  const start = Number(match[1]), end = Number(match[2]);
  return Array.from({ length: end - start + 1 }, (_, i) => `mod_${String(start + i).padStart(2, "0")}`);
});
assert.equal(new Set(moduleIds).size, 102, "module backlog must cover every module exactly once");
assert.deepEqual([...moduleIds].sort(), ledger.module_mapping.map((x) => x.id).sort());

console.log("PASS SR-03/SR-04 roadmap integrity: 38 capability rows, 102 module rows, all mapped specification/evidence paths exist, all 38 SR-03 capabilities and 102 SR-04 modules have mapped UI evidence, 27 dependency candidates remain unverified, and both backlogs cover their full scopes.");
