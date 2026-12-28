import { readFileSync, readdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const read = (path) => readFileSync(join(root, path), "utf8");
const files = (path) => readdirSync(join(root, path)).filter((name) => name.endsWith(".md"));
const fail = [];
const catalogue = read("docs/modules/01-master-service-module-catalogue.md");
const tracker = read("docs/modules/module-specification-tracker.md");
const capabilities = read("docs/platform/01-shared-platform-capability-register.md");
const matrix = JSON.parse(read("docs/delivery/27-stable-release-audit-matrix.json"));
const acceptanceMatrix = JSON.parse(read("docs/delivery/stable-release-module-acceptance-matrix.json"));
const gradle = read("apps/web/android/variables.gradle");
const workflow = read(".github/workflows/android-debug-apk.yml");
const appGradle = read("apps/web/android/app/build.gradle");
const capacitor = read("apps/web/capacitor.config.ts");
const ids = [...catalogue.matchAll(/^\|\s*(mod_\d{2,3})\s*\|/gm)].map((x) => x[1]);
const catalogueRows = [...catalogue.matchAll(/^\|\s*(mod_\d{2,3})\s*\|\s*([^|]+)\|/gm)];
const tracked = [...tracker.matchAll(/^\|\s*(mod_\d{2,3})\s*\|/gm)].map((x) => x[1]);
const specs = files("docs/modules/specifications");
const specIds = specs.map((name) => name.match(/^(mod_\d{2,3})-/)?.[1]).filter(Boolean);
const caps = [...capabilities.matchAll(/^\|\s*(\d{2})\s*\|/gm)].map((x) => x[1]);
const sdk = Number(gradle.match(/compileSdkVersion\s*=\s*(\d+)/)?.[1] ?? 0);
const ciSdk = Number(workflow.match(/platforms;android-(\d+)/)?.[1] ?? 0);
const expectedIds = Array.from({ length: 102 }, (_, index) => "mod_" + String(index + 1).padStart(2, "0"));
const sameIds = (values) => values.length === expectedIds.length && new Set(values).size === expectedIds.length && expectedIds.every((id) => values.includes(id));
const matrixMatchesCatalogue = matrix.modules?.length === ids.length && ids.every((id, index) => matrix.modules[index]?.module_id === id && matrix.modules[index]?.exact_name === catalogueRows[index]?.[2].trim());
const acceptanceMatrixMatchesAudit = acceptanceMatrix.modules?.length === 102
  && matrix.modules?.length === 102
  && matrix.modules.every((module, index) => {
    const row = acceptanceMatrix.modules[index];
    return row?.module_id === module.module_id
      && row.name === module.exact_name
      && row.repository_evidence?.specification_file === module.specification_file
      && row.repository_evidence?.api_domain_source_file === module.api_domain_source_file
      && row.repository_evidence?.dedicated_api_test_file === module.dedicated_api_test_file
      && row.repository_evidence?.ui_component_file === module.ui_component_file
      && JSON.stringify(row.repository_evidence?.implementation_evidence) === JSON.stringify(module.implementation_evidence)
      && row.repository_evidence?.artifact_assessment === module.implementation_assessment
      && row.implementation_status === module.implementation_assessment
      && row.formal_acceptance === "not_accepted";
  });

const specAudit = specs.map((filename) => {
  const id = filename.match(/^(mod_\d{2,3})-/)?.[1] ?? null;
  const source = read("docs/modules/specifications/" + filename);
  const row = catalogueRows.find((item) => item[1] === id);
  const exactName = row?.[2].trim() ?? null;
  const sectionMatches = [...source.matchAll(/^##\s+(\d+)\.\s*(.*)$/gm)];
  const sectionNumbers = sectionMatches.map((match) => Number(match[1]));
  const missingSections = Array.from({ length: 17 }, (_, index) => index + 1).filter((number) => !sectionNumbers.includes(number));
  const sectionCounts = sectionNumbers.reduce((counts, number) => {
    counts[number] = (counts[number] ?? 0) + 1;
    return counts;
  }, {});
  const duplicateSections = Object.entries(sectionCounts).filter(([, count]) => count > 1).map(([number]) => Number(number));
  const emptySectionTitles = sectionMatches.filter((match) => !match[2].trim()).map((match) => Number(match[1]));
  const idPresent = id !== null && new RegExp("Module ID\\s*:?[\\s|]+(?:\\x60)?" + id + "(?:\\x60)?", "i").test(source);
  const namePresent = exactName !== null && source.includes(exactName);
  return { id, filename, idPresent, namePresent, missingSections, duplicateSections, emptySectionTitles };
});
const malformedSpecs = specAudit.filter((item) => !item.idPresent || !item.namePresent);
const sectionQualityFailures = specAudit.filter((item) => item.missingSections.length || item.duplicateSections.length || item.emptySectionTitles.length);
const fullySectionedSpecs = specAudit.length - sectionQualityFailures.length;
const missingSectionCounts = Array.from({ length: 17 }, (_, index) => ({
  section: index + 1,
  missing: specAudit.filter((item) => item.missingSections.includes(index + 1)).length
}));

const checks = [
  ["catalogue has all 102 stable module IDs", sameIds(ids)],
  ["tracker has all 102 module IDs", sameIds(tracked)],
  ["specification directory has all 102 stable module IDs", sameIds(specIds)],
  ["all specification files identify their canonical module ID and exact catalogue name", malformedSpecs.length === 0],
  ["all 17 numbered specification sections occur exactly once with non-empty headings", sectionQualityFailures.length === 0],
  ["capability register has 38 entries", caps.length === 38 && new Set(caps).size === 38],
  ["audit matrix matches catalogue IDs and names", matrixMatchesCatalogue],
  ["module implementation/acceptance matrix matches all 102 evidence rows and preserves not-accepted status", acceptanceMatrixMatchesAudit],
  ["audit matrix covers all 38 capability IDs", matrix.capabilities?.length === 38 && matrix.capabilities.every((item, index) => item.capability_id === String(index + 1).padStart(2, "0"))],
  ["Android compile SDK matches CI-installed SDK", sdk === ciSdk],
  ["AndroidX Core is pinned to SDK 36-compatible 1.17.0", gradle.includes("androidxCoreVersion") && gradle.includes("1.17.0")],
  ["Android target SDK is explicitly applied to app variant", appGradle.includes("targetSdkVersion rootProject.ext.targetSdkVersion")],
  ["Android application ID and namespace use the approved stable identity", appGradle.includes('applicationId "in.dainiksahayak.supremeultra.stable"') && appGradle.includes('namespace = "in.dainiksahayak.supremeultra.stable"')],
  ["Capacitor application ID matches the approved stable identity", capacitor.includes('appId: "in.dainiksahayak.supremeultra.stable"')],
  ["Android CI build-tools match audited toolchain", workflow.includes("build-tools;36.0.0")]
];
for (const [label, ok] of checks) {
  console.log((ok ? "PASS " : "FAIL ") + label);
  if (!ok) fail.push(label);
}
console.log("Specification quality inventory: " + specAudit.length + " files checked; " + fullySectionedSpecs + " have all 17 unique numbered sections with non-empty headings; " + malformedSpecs.length + " ID/name mismatches; " + sectionQualityFailures.length + " section-quality failures.");
for (const item of missingSectionCounts) {
  console.log("Specification section " + item.section + ": missing in " + item.missing + " files.");
}
if (malformedSpecs.length) console.error("Malformed specification identity: " + malformedSpecs.map((item) => item.filename).join(", "));
console.log("Current Android SDK: compile " + sdk + ", CI platform " + ciSdk + ".");
if (fail.length) {
  console.error("Stable-release audit failed: " + fail.join("; "));
  process.exitCode = 1;
} else {
  console.log("Stable-release inventory checks passed; section coverage is reported separately and approval/implementation acceptance remains independently gated.");
}
