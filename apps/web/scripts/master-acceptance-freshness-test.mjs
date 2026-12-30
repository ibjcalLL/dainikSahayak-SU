import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const read = path => JSON.parse(readFileSync(path, "utf8"));
const audit = read("../../docs/delivery/50-master-acceptance-matrix-freshness-audit-2026-12-30.json");
const sr03 = read("../../docs/delivery/SR03_IMPLEMENTATION_MATRIX.json");
const sr04 = read("../../docs/delivery/SR04_IMPLEMENTATION_MATRIX.json");
const master = read("../../docs/delivery/29-stable-release-master-acceptance-matrix.json");
const capability = read("../../docs/delivery/stable-release-capability-evidence-matrix.json");
const moduleMatrix = read("../../docs/delivery/stable-release-module-acceptance-matrix.json");
assert.equal(audit.audited_main_commit, master.baseline.main_sha);
assert.equal(sr03.current_main_sha, audit.audited_main_commit);
assert.equal(sr04.current_main_sha, audit.audited_main_commit);
assert.equal(audit.current_authoritative_status_counts.sr03.partial_evidence_only, 38);
assert.equal(audit.current_authoritative_status_counts.sr03.not_verified, 0);
assert.equal(audit.current_authoritative_status_counts.sr04.partial_evidence_only, 102);
assert.equal(audit.current_authoritative_status_counts.sr04.not_verified, 0);
assert.equal(audit.matrix_source_commit, audit.audited_main_commit);
assert.equal(audit.matrix_source_commit, master.baseline.main_sha);
assert.equal(audit.matrix_baseline_main_sha, master.baseline.main_sha);
assert.equal(audit.staleness.is_stale, false);
assert.equal(master.source_commit, capability.source_commit);
assert.equal(master.source_commit, moduleMatrix.source_commit);
assert.equal(master.modules.length, 102); assert.equal(master.capabilities.length, 38);
const mm = new Map(master.modules.map(item => [item.module_id, item]));
for (const source of moduleMatrix.modules) { const item=mm.get(source.module_id); assert.ok(item,source.module_id);
 for (const key of ["name","specification_path","specification_status","owner","risk_tier","shared_capability_mapping","release_decision","implementation_status","test_status","integration_status","formal_acceptance"]) assert.deepEqual(item[key],source[key],source.module_id+" "+key);
 assert.deepEqual(item.repository_evidence,source.repository_evidence,source.module_id+" repository evidence"); }
const mc = new Map(master.capabilities.map(item => [item.capability_id,item]));
for (const source of capability.capabilities) { const item=mc.get(source.capability_id); assert.ok(item,source.capability_id);
 for (const key of ["name","source_files","test_files","evidence_assessment","source_and_test_execution","runtime_or_device_verification","provider_or_authorisation_status","end_to_end_integration","formal_acceptance","owner","acceptance_criteria_status","security_privacy_status"]) assert.deepEqual(item[key],source[key],source.capability_id+" "+key); }
assert.equal(master.baseline.module_inventory.module_artifact_evidence.modules_with_api_source_test_pair,102);
assert.equal(master.baseline.module_inventory.module_artifact_evidence.modules_with_ui_component,102);
assert.equal(master.baseline.capability_inventory.capabilities_with_source_and_test_paths,38);
assert.equal(capability.capabilities.filter(item=>item.evidence_assessment==="partial_evidence_only").length,38);
assert.equal(capability.capabilities.filter(item=>item.evidence_assessment==="not_verified").length,0);
for (const item of capability.capabilities) { assert.ok(item.source_files.length>0,item.capability_id+" source mapping"); assert.ok(item.test_files.length>0,item.capability_id+" test mapping"); assert.ok(item.source_files.every(path=>typeof path==="string"&&path.length>0),item.capability_id+" source paths"); assert.ok(item.test_files.every(path=>typeof path==="string"&&path.length>0),item.capability_id+" test paths"); }
assert.equal(capability.capabilities.filter(item=>item.evidence_assessment==="partial_evidence_only").length,38);
assert.equal(capability.capabilities.filter(item=>item.evidence_assessment==="not_verified").length,0);
for (const item of capability.capabilities) { assert.ok(item.source_files.length>0,item.capability_id+" source mapping"); assert.ok(item.test_files.length>0,item.capability_id+" test mapping"); assert.ok(item.source_files.every(path=>typeof path==="string"&&path.length>0),item.capability_id+" source paths"); assert.ok(item.test_files.every(path=>typeof path==="string"&&path.length>0),item.capability_id+" test paths"); }
assert.deepEqual(master.baseline.android.manifest_permissions,["android.permission.INTERNET","android.permission.RECORD_AUDIO"]);
assert.equal(master.baseline.android.allow_backup, false);
assert.equal(master.baseline.module_inventory.module_artifact_evidence.modules_without_mapped_module_source_test_or_ui_artifacts,0);
assert.equal(audit.current_tree_audit.sr03.missing_paths.length,0);
assert.equal(audit.current_tree_audit.sr04.missing_paths.length,0);
assert.equal(master.modules.filter(item=>item.formal_acceptance==="accepted").length,0);
assert.equal(master.capabilities.filter(item=>item.formal_acceptance==="accepted").length,0);
console.log("master acceptance matrix freshness and 140-item authoritative parity: passed");