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
const ids = [...catalogue.matchAll(/^\|\s*(mod_\d{2,3})\s*\|/gm)].map((x) => x[1]);
const tracked = [...tracker.matchAll(/^\|\s*(mod_\d{2,3})\s*\|/gm)].map((x) => x[1]);
const specs = files("docs/modules/specifications");
const caps = [...capabilities.matchAll(/^\|\s*(\d{2})\s*\|/gm)].map((x) => x[1]);
const sdk = Number(gradle.match(/compileSdkVersion\s*=\s*(\d+)/)?.[1] ?? 0);
const ciSdk = Number(workflow.match(/platforms;android-(\d+)/)?.[1] ?? 0);
const checks = [
  ["catalogue has 102 unique module IDs", ids.length === 102 && new Set(ids).size === 102],
  ["tracker has all 102 module IDs", tracked.length === 102 && new Set(tracked).size === 102],
  ["specification directory has 102 files", specs.length === 102],
  ["capability register has 38 entries", caps.length === 38 && new Set(caps).size === 38],
  ["audit matrix covers 102 modules and 38 capabilities", matrix.modules?.length === 102 && matrix.capabilities?.length === 38],
  ["Android compile SDK matches CI-installed SDK", sdk === ciSdk]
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
