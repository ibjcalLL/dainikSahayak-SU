import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const app = readFileSync(new URL("../src/App.tsx", import.meta.url), "utf8");
const css = readFileSync(new URL("../src/styles.css", import.meta.url), "utf8");
const pkg = JSON.parse(readFileSync(new URL("../package.json", import.meta.url), "utf8"));

assert.match(app, /type ServiceRegion = "domestic" \| "international"/);
assert.match(app, /useState<ServiceRegion>\("domestic"\)/);
assert.match(app, /aria-pressed=\{serviceRegion === "domestic"\}/);
assert.match(app, /aria-pressed=\{serviceRegion === "international"\}/);
assert.match(app, /does not enable country services, payments or legal coverage/);
assert.match(css, /\.region-selector/);
assert.match(css, /\.region-option:focus-visible/);
assert.match(css, /prefers-reduced-motion:reduce/);
assert.equal(pkg.scripts["test:regional-experience"], "node scripts/regional-experience-test.mjs");
assert.match(pkg.scripts["verify:source"], /test:regional-experience/);
console.log("Domestic/international dashboard context contract passed.");
