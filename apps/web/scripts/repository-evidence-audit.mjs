import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const read = (path) => readFileSync(join(root, path), "utf8");
const exists = (path) => Boolean(path && existsSync(join(root, path)));
const matrix = JSON.parse(read("docs/delivery/27-stable-release-audit-matrix.json"));
const fail = [];
const capabilityEvidence = [{"capability_id":"01","name":"Multilingual voice assistant","source_files":["apps/web/src/indicSpeech.ts","apps/web/src/speechTranscript.ts"],"test_files":["apps/web/scripts/indic-speech-test.mjs","apps/web/scripts/speech-transcript-test.mjs"]},{"capability_id":"02","name":"Bengali, Banglish, Hindi, Hinglish and English interface","source_files":["apps/web/src/indic-fonts.css","apps/web/src/indicSpeech.ts"],"test_files":["apps/web/scripts/indic-text-smoke-test.mjs","apps/web/scripts/indic-phonetics-test.mjs"]},{"capability_id":"03","name":"Offline and online operating modes","source_files":["apps/web/src/networkProfile.ts","apps/web/src/taskStore.ts","apps/web/src/localTaskImport.ts","apps/web/src/localTaskExport.ts","apps/web/src/offlineAssistant.ts"],"test_files":["apps/web/scripts/network-profile-test.mjs","apps/web/scripts/task-store-validation-test.mjs","apps/web/scripts/local-task-import-test.mjs","apps/web/scripts/local-task-export-test.mjs","apps/web/scripts/offline-assistant-test.mjs"]},{"capability_id":"04","name":"AI-powered question-answering assistant","source_files":["apps/web/src/AiMitra.tsx","apps/web/src/assistantQuery.ts","apps/web/src/boundedResponse.ts","apps/web/src/offlineAssistant.ts"],"test_files":["apps/web/scripts/assistant-query-test.mjs","apps/web/scripts/bounded-response-test.mjs","apps/web/scripts/assistant-privacy-test.mjs","apps/web/scripts/offline-assistant-test.mjs"]},{"capability_id":"05","name":"Document creation, editing and PDF export","source_files":[],"test_files":[]},{"capability_id":"06","name":"OCR and document scanning","source_files":[],"test_files":[]},{"capability_id":"07","name":"Speech-to-text and text-to-speech","source_files":["apps/web/src/indicSpeech.ts","apps/web/src/speechTranscript.ts","apps/web/src/systemSpeech.ts","apps/web/android/app/src/main/java/in/dainiksahayak/supremeultra/SystemSpeechEnginePlugin.java"],"test_files":["apps/web/scripts/indic-speech-test.mjs","apps/web/scripts/speech-transcript-test.mjs","apps/web/scripts/system-speech-engine-test.mjs"]},{"capability_id":"08","name":"Family profiles and controlled sharing","source_files":[],"test_files":[]},{"capability_id":"09","name":"Daily reminders and intelligent notifications","source_files":[],"test_files":[]},{"capability_id":"10","name":"Secure local database and backup","source_files":["apps/web/src/taskStore.ts","apps/web/src/localTaskImport.ts","apps/web/src/localTaskExport.ts"],"test_files":["apps/web/scripts/task-store-validation-test.mjs","apps/web/scripts/local-task-import-test.mjs","apps/web/scripts/local-task-export-test.mjs"]},{"capability_id":"11","name":"Verified UPI payment integration","source_files":[],"test_files":[]},{"capability_id":"12","name":"Location-aware service discovery","source_files":[],"test_files":[]},{"capability_id":"13","name":"Search across all services","source_files":["apps/web/src/ServiceSearch.tsx","apps/web/src/directoryPayload.ts","apps/web/src/cataloguePayload.ts","apps/api/src/dainik_sahayak_api/main.py"],"test_files":["apps/web/scripts/directory-payload-test.mjs","apps/web/scripts/catalogue-payload-test.mjs","apps/api/tests/test_catalog.py"]},{"capability_id":"14","name":"One-command workflows across multiple services","source_files":[],"test_files":[]},{"capability_id":"15","name":"Plugin architecture for future expansion","source_files":[],"test_files":[]},{"capability_id":"16","name":"Accessibility support for senior citizens","source_files":["apps/web/src/App.tsx","apps/web/src/styles.css"],"test_files":["apps/web/scripts/accessibility-source-contract-test.mjs"]},{"capability_id":"17","name":"Data export, deletion and privacy controls","source_files":["apps/web/src/PrivacyControls.tsx","apps/web/src/localTaskExport.ts","apps/web/src/localTaskImport.ts"],"test_files":["apps/web/scripts/assistant-privacy-test.mjs","apps/web/scripts/local-task-export-test.mjs","apps/web/scripts/local-task-import-test.mjs"]},{"capability_id":"18","name":"Modular architecture for future expansion to 100+ services","source_files":["apps/web/src/ModuleDirectory.tsx","apps/web/src/directoryPayload.ts","apps/api/src/dainik_sahayak_api/main.py"],"test_files":["apps/web/scripts/directory-payload-test.mjs","apps/api/tests/test_catalog.py","apps/api/tests/test_platform_contracts.py"]},{"capability_id":"19","name":"Personalised Smart Dashboard","source_files":["apps/web/src/dashboardPreferences.ts"],"test_files":["apps/web/scripts/dashboard-preferences-test.mjs"]},{"capability_id":"20","name":"Intelligent Task Automation","source_files":["apps/web/src/taskAutomation.ts"],"test_files":["apps/web/scripts/task-automation-test.mjs"]},{"capability_id":"21","name":"Universal Form Autofill Engine","source_files":[],"test_files":[]},{"capability_id":"22","name":"Document Authenticity & Verification Adapter","source_files":[],"test_files":[]},{"capability_id":"23","name":"Digital Signature & eSign Integration","source_files":[],"test_files":[]},{"capability_id":"24","name":"Government Integration Gateway","source_files":[],"test_files":[]},{"capability_id":"25","name":"DigiLocker Integration Adapter","source_files":[],"test_files":[]},{"capability_id":"26","name":"UPI Payment Gateway Adapter","source_files":[],"test_files":[]},{"capability_id":"27","name":"Smart Notification Delivery (push, SMS, email)","source_files":[],"test_files":[]},{"capability_id":"28","name":"Family Emergency Alert Engine","source_files":[],"test_files":[]},{"capability_id":"29","name":"Voice Command Workflow Engine","source_files":[],"test_files":[]},{"capability_id":"30","name":"Intelligent Recommendation Engine","source_files":[],"test_files":[]},{"capability_id":"31","name":"User Feedback & Rating Engine","source_files":[],"test_files":[]},{"capability_id":"32","name":"Helpdesk & Support Engine","source_files":[],"test_files":[]},{"capability_id":"33","name":"Data Import & Export Engine","source_files":["apps/web/src/localTaskImport.ts","apps/web/src/localTaskExport.ts"],"test_files":["apps/web/scripts/local-task-import-test.mjs","apps/web/scripts/local-task-export-test.mjs"]},{"capability_id":"34","name":"Low-Bandwidth Optimisation Engine","source_files":["apps/web/src/networkProfile.ts","apps/web/src/boundedResponse.ts"],"test_files":["apps/web/scripts/network-profile-test.mjs","apps/web/scripts/bounded-response-test.mjs"]},{"capability_id":"35","name":"Advanced Fraud & Risk Detection","source_files":[],"test_files":[]},{"capability_id":"36","name":"Automated Backup & Disaster Recovery","source_files":[],"test_files":[]},{"capability_id":"37","name":"Service Quality & Availability Monitoring","source_files":[],"test_files":[]},{"capability_id":"38","name":"Admin & Platform Management Console","source_files":[],"test_files":[]}];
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
  manifest_permissions: [...manifest.matchAll(/<uses-permission android:name="([^"]+)"/g)].map((match) => match[1]),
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
