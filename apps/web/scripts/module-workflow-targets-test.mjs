import assert from "node:assert/strict";
import { getModuleWorkflowTarget, getMountedModuleWorkflowCount } from "../src/moduleWorkflowTargets.ts";

// Keep this as entry pairs rather than an object literal: duplicate object keys
// are silently overwritten before assertions can detect them.
const expectedEntries = [
  ["mod_01", "#leave-title"],
  ["mod_02", "#bank-kyc-title"],
  ["mod_06", "#resume-title"],
  ["mod_10", "#loan-title"],
  ["mod_11", "#savings-title"],
  ["mod_12", "#gst-profit-title"],
  ["mod_13", "#gold-loan-title"],
  ["mod_14", "#crop-input-title"],
  ["mod_15", "#mandi-profit-title"],
  ["mod_16", "#kcc-title"],
  ["mod_17", "#electricity-title"],
  ["mod_18", "#ration-change-title"],
  ["mod_19", "#civil-registration-title"],
  ["mod_20", "#character-domicile-title"],
  ["mod_21", "#name-spelling-title"],
  ["mod_22", "#school-transfer-title"],
  ["mod_23", "#fee-concession-title"],
  ["mod_24", "#medical-leave-title"],
  ["mod_25", "#mod_25-title"],
  ["mod_26", "#mod_26-title"],
  ["mod_27", "#mod_27-title"],
  ["mod_28", "#mod_28-title"],
  ["mod_29", "#mod_29-title"],
  ["mod_30", "#mod_30-title"],
  ["mod_31", "#mod_31-title"],
  ["mod_32", "#mod_32-title"],
  ["mod_33", "#mod_33-title"],
  ["mod_34", "#offer-title"],
  ["mod_39", "#mod-39-title"],
  ["mod_40", "#mod-40-title"],
  ["mod_41", "#mod-41-title"],
  ["mod_43", "#mod-43-title"],
  ["mod_44", "#mod-44-title"],
  ["mod_45", "#mod-45-title"],
  ["mod_46", "#mod-46-title"],
  ["mod_47", "#mod-47-title"],
  ["mod_48", "#mod-48-title"],
  ["mod_49", "#mod-49-title"],
  ["mod_50", "#mod-50-title"],
  ["mod_51", "#mod-51-title"],
  ["mod_52", "#mod-52-title"],
  ["mod_53", "#mod-53-title"],
  ["mod_54", "#mod-54-title"],
  ["mod_55", "#mod-55-title"],
  ["mod_56", "#mod-56-title"],
];

const moduleCodes = expectedEntries.map(([moduleCode]) => moduleCode);
assert.equal(new Set(moduleCodes).size, moduleCodes.length,
  "expected workflow fixture must not contain duplicate module codes");
assert.equal(expectedEntries.length, 45);
assert.equal(getMountedModuleWorkflowCount(), expectedEntries.length,
  "mounted workflow count must match the explicit fixture");

for (const [moduleCode, target] of expectedEntries) {
  assert.equal(getModuleWorkflowTarget(moduleCode), target, `wrong target for ${moduleCode}`);
  assert.match(target, /^#[a-z][a-z0-9_-]*$/);
}
for (const moduleCode of ["mod_05", "mod_35", "mod_102", "unknown"]) {
  assert.equal(getModuleWorkflowTarget(moduleCode), null,
    `unmounted workflow must not be exposed: ${moduleCode}`);
}
console.log("PASS: 45 unique mounted workflows have explicit targets; unmounted catalogue entries remain non-actionable");
