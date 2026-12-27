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
const gradle = read("apps/web/android/variables.gradle");
const workflow = read(".github/workflows/android-debug-apk.yml");
const appGradle = read("apps/web/android/app/build.gradle");
const ids = [...catalogue.matchAll(/^\|\s*(mod_\d{2,3})\s*\|/gm)].map((x) => x[1]);
const tracked = [...tracker.matchAll(/^\|\s*(mod_\d{2,3})\s*\|/gm)].map((x) => x[1]);
const specs = files("docs/modules/specifications");
const specIds = specs.map((name) => name.match(/^(mod_\d{2,3})-/)?.[1]).filter(Boolean);
const caps = [...capabilities.matchAll(/^\|\s*(\d{2})\s*\|/gm)].map((x) => x[1]);
const sdk = Number(gradle.match(/compileSdkVersion\s*=\s*(\d+)/)?.[1] ?? 0);
const ciSdk = Number(workflow.match(/platforms;android-(\d+)/)?.[1] ?? 0);
const expectedIds = Array.from({ length: 102 }, (_, index) => "mod_" + String(index + 1).padStart(2, "0"));
const sameIds = (values) => values.length === expectedIds.length && new Set(values).size === expectedIds.length && expectedIds.every((id) => values.includes(id));
const matrixMatchesCatalogue = matrix.modules?.length === ids.length && ids.every((id, index) => matrix.modules[index]?.module_id === id && matrix.modules[index]?.exact_name === [...catalogue.matchAll(/^\|\s*(mod_\d{2,3})\s*\|\s*([^|]+)\|/gm)][index]?.[2].trim());
const checks = [
  ["catalogue has all 102 stable module IDs", sameIds(ids)],
  ["tracker has all 102 module IDs", sameIds(tracked)],
  ["specification directory has all 102 stable module IDs", sameIds(specIds)],
  ["capability register has 38 entries", caps.length === 38 && new Set(caps).size === 38],
  ["audit matrix matches catalogue IDs and names", matrixMatchesCatalogue],
  ["audit matrix covers all 38 capability IDs", matrix.capabilities?.length === 38 && matrix.capabilities.every((item, index) => item.capability_id === String(index + 1).padStart(2, "0"))],
  ["Android compile SDK matches CI-installed SDK", sdk === ciSdk],
  ["AndroidX Core is pinned to SDK 36-compatible 1.17.0", gradle.includes("androidxCoreVersion") && gradle.includes("1.17.0")],
  ["Android target SDK is explicitly applied to app variant", appGradle.includes("targetSdkVersion rootProject.ext.targetSdkVersion")],
  ["Android CI build-tools match audited toolchain", workflow.includes("build-tools;36.0.0")]
];
for (const [label, ok] of checks) {
  console.log((ok ? "PASS " : "FAIL ") + label);
  if (!ok) fail.push(label);
}
console.log("Current Android SDK: compile " + sdk + ", CI platform " + ciSdk + ".");
if (fail.length) {
  console.error("Stable-release audit failed: " + fail.join("; "));
  process.exitCode = 1;
} else {
  console.log("Stable-release inventory checks passed; module/capability acceptance remains separately gated.");
}
