import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const read = (path) => readFileSync(join(root, path), "utf8");
const exists = (path) => Boolean(path && existsSync(join(root, path)));
const matrix = JSON.parse(read("docs/delivery/27-stable-release-audit-matrix.json"));
const fail = [];
const capabilityMatrix = JSON.parse(read("docs/delivery/SR03_IMPLEMENTATION_MATRIX.json"));
const capabilityMatrix = JSON.parse(read("docs/delivery/SR03_IMPLEMENTATION_MATRIX.json"));
const capabilityEvidence = capabilityMatrix.capabilities.map((item) => ({
  capability_id: item.capability_id,
  name: item.name,
  source_files: (item.source_paths ?? []).map((entry) => typeof entry === "string" ? entry : entry.path),
  test_files: (item.test_paths ?? []).map((entry) => typeof entry === "string" ? entry : entry.path)
}));
const modules = matrix.modules.map((module) => {
  const evidence = {
    specification_present: exists(module.specification_file),
    api_source_present: exists(module.api_domain_source_file),
    api_test_present: exists(module.dedicated_api_test_file),
    ui_component_present: exists(module.ui_component_file)
  };
  evidence.api_source_test_pair_present = evidence.api_source_present && evidence.api_test_present;
  evidence.assessment = evidence.api_source_present || evidence.api_test_present || evidence.ui_component_present
    ? "partial_evidence_only" : "not_verified";
  return { ...module, repository_evidence: evidence, acceptance_status: "not_accepted" };
});
const capabilities = capabilityEvidence.map((item) => {
  const source_files_present = item.source_files.filter(exists);
  const test_files_present = item.test_files.filter(exists);
  const implementation_assessment = source_files_present.length && test_files_present.length
    ? "partial_evidence_only" : source_files_present.length ? "source_only_unverified" : "not_verified";
  return { ...item, source_files_present, test_files_present,
    source_evidence_count: source_files_present.length, test_evidence_count: test_files_present.length,
    implementation_assessment, acceptance_status: "not_accepted" };
});
const androidDoc = read("apps/web/ANDROID_BUILD.md");
const capabilityRegister = read("docs/platform/01-shared-platform-capability-register.md");
const registerRows = [...capabilityRegister.matchAll(/^\|\s*(\d{2})\s*\|\s*([^|]+)\|/gm)];
const capabilityRegisterMatches = registerRows.length === 38 && capabilityEvidence.every((item, index) => item.capability_id === String(index + 1).padStart(2, "0") && registerRows[index]?.[1] === item.capability_id && registerRows[index]?.[2].trim() === item.name);
const pkg = JSON.parse(read("apps/web/package.json"));
const variables = read("apps/web/android/variables.gradle");
const appGradle = read("apps/web/android/app/build.gradle");
const rootGradle = read("apps/web/android/build.gradle");
const wrapper = read("apps/web/android/gradle/wrapper/gradle-wrapper.properties");
const workflow = read(".github/workflows/android-debug-apk.yml");
const manifest = read("apps/web/android/app/src/main/AndroidManifest.xml");
const num = (text, regex) => Number(text.match(regex)?.[1] || 0);
const android = {
  node_engine: pkg.engines.node, node_ci: workflow.match(/node-version:\s*(\d+)/)?.[1] || null,
  capacitor_core: pkg.dependencies["@capacitor/core"], capacitor_android: pkg.devDependencies["@capacitor/android"],
  capacitor_cli: pkg.devDependencies["@capacitor/cli"],
  gradle_wrapper: wrapper.match(/gradle-([0-9.]+)-all/)?.[1] || null,
  android_gradle_plugin: rootGradle.match(/com\.android\.tools\.build:gradle:([0-9.]+)/)?.[1] || null,
  min_sdk: num(variables, /minSdkVersion\s*=\s*(\d+)/),
  compile_sdk: num(variables, /compileSdkVersion\s*=\s*(\d+)/),
  target_sdk: num(variables, /targetSdkVersion\s*=\s*(\d+)/),
  ci_platform: num(workflow, /platforms;android-(\d+)/),
  ci_build_tools: workflow.match(/build-tools;([0-9.]+)/)?.[1] || null,
  app_id: appGradle.match(/applicationId\s+"([^"]+)"/)?.[1] || null,
  namespace: appGradle.match(/namespace\s*=\s*"([^"]+)"/)?.[1] || null,
  signed_release: "not_configured_or_verified_by_debug_workflow", device_acceptance: "not_verified"
};
android.checks = {
  node_major_matches: android.node_engine === ">=24 <25" && android.node_ci === "24",
  capacitor_major_matches: [android.capacitor_core, android.capacitor_android, android.capacitor_cli].every((version) => version?.startsWith("9.")),
  min_sdk_matches_document: android.min_sdk === 31 && androidDoc.includes("Minimum supported Android version: API 31") && androidDoc.includes("Compile SDK 36") && androidDoc.includes("target SDK 36"),
  sdk_ci_alignment: android.compile_sdk === android.ci_platform && android.compile_sdk === 36 && android.target_sdk === 36,
  build_tools_match: android.ci_build_tools === "36.0.0", wrapper_present: Boolean(android.gradle_wrapper),
  app_id_namespace_match: android.app_id === android.namespace, jdk_ci_21: workflow.includes('java-version: "21"'),
  debug_only_boundary: androidDoc.includes("unsigned debug APK") && androidDoc.includes("does not configure or verify a signed Stable Release package")
};
const treeInventory = {
  specification_files: modules.filter((module) => module.repository_evidence.specification_present).length,
  api_module_source_files: modules.filter((module) => module.repository_evidence.api_source_present).length,
  dedicated_module_test_files: modules.filter((module) => module.repository_evidence.api_test_present).length,
  top_level_ui_components: modules.filter((module) => module.repository_evidence.ui_component_present).length,
  modules_with_api_source: modules.filter((module) => module.repository_evidence.api_source_present).length,
  modules_with_dedicated_api_test: modules.filter((module) => module.repository_evidence.api_test_present).length,
  modules_with_ui_component: modules.filter((module) => module.repository_evidence.ui_component_present).length,
  modules_with_api_source_test_pair: modules.filter((module) => module.repository_evidence.api_source_test_pair_present).length,
  modules_with_any_partial_evidence: modules.filter((module) => module.repository_evidence.assessment === "partial_evidence_only").length,
  modules_accepted: 0,
  capabilities_with_source_and_test_evidence: capabilities.filter((item) => item.implementation_assessment === "partial_evidence_only").length,
  capabilities_source_only: capabilities.filter((item) => item.implementation_assessment === "source_only_unverified").length,
  capabilities_without_evidence: capabilities.filter((item) => item.implementation_assessment === "not_verified").length,
  capabilities_accepted: 0
};
const report = {
  schema_version: 1, generated_from: "repository source tree and canonical stable-release audit matrix",
  scope: { modules: 102, capabilities: 38 }, inventory: treeInventory,
  modules, capabilities, android_build: android,
  interpretation: {
    module_evidence: "File presence is repository-artifact evidence only; it does not prove complete journeys, production persistence, authorization, integration, accessibility or acceptance.",
    capability_evidence: "Source/test path presence is partial evidence only; acceptance requires execution, full-contract coverage, operational/security review and end-to-end evidence.",
    release: "No module or capability is accepted by this inventory. Android debug build evidence is not signed release or physical-device acceptance."
  }
};
const outputPath = join(root, "docs/delivery/28-repository-evidence-audit.json");
if (process.argv.includes("--write")) {
  writeFileSync(outputPath, JSON.stringify(report, null, 2) + "\n");
  console.log("Wrote " + outputPath);
} else {
  const committed = JSON.parse(read("docs/delivery/28-repository-evidence-audit.json"));
  const canonical = (value) => JSON.stringify(value, (key, item) => item && typeof item === "object" && !Array.isArray(item) ? Object.fromEntries(Object.entries(item).sort(([left], [right]) => left.localeCompare(right))) : item);
  if (canonical(committed) !== canonical(report)) fail.push("committed repository evidence audit is stale; run npm run audit:repository-evidence -- --write");
  for (const [name, passed] of Object.entries(android.checks)) if (!passed) fail.push("Android documentation/native project mismatch: " + name);
  if (modules.length !== 102 || modules.some((module) => !module.repository_evidence.specification_present)) fail.push("module specification inventory is incomplete");
  if (capabilities.length !== 38 || !capabilityRegisterMatches) fail.push("shared capability register does not match the audited capability IDs and names");
  if (capabilities.some((item) => item.source_files.length !== item.source_files_present.length || item.test_files.length !== item.test_files_present.length)) fail.push("one or more capability evidence paths are missing");
  console.log("Repository evidence audit: " + modules.length + " modules; " + capabilities.length + " capabilities.");
  console.log("Module source/test pairs: " + treeInventory.modules_with_api_source_test_pair + "; modules with any partial artifacts: " + treeInventory.modules_with_any_partial_evidence + "; accepted: 0.");
  console.log("Capabilities with source and test artifacts: " + treeInventory.capabilities_with_source_and_test_evidence + "; source only: " + treeInventory.capabilities_source_only + "; without evidence: " + treeInventory.capabilities_without_evidence + "; accepted: 0.");
  console.log("Android native project reconciliation: " + Object.values(android.checks).filter(Boolean).length + "/" + Object.keys(android.checks).length + " checks pass.");
  if (fail.length) { for (const item of fail) console.error("FAIL " + item); process.exitCode = 1; }
  else console.log("PASS repository evidence snapshot and Android reconciliation");
}
