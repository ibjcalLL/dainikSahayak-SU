import assert from "node:assert/strict";
import { mkdtempSync, mkdirSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { spawnSync } from "node:child_process";

const scriptPath = resolve(dirname(fileURLToPath(import.meta.url)), "duplicate-object-key-audit.mjs");
const tempRoot = mkdtempSync(join(tmpdir(), "dainik-object-key-audit-"));

function runFixture(name, files, expectedExit, expectedText) {
  const fixtureRoot = join(tempRoot, name);
  mkdirSync(fixtureRoot, { recursive: true });
  for (const [relativePath, content] of Object.entries(files)) {
    const destination = join(fixtureRoot, relativePath);
    mkdirSync(dirname(destination), { recursive: true });
    writeFileSync(destination, content, "utf8");
  }
  const result = spawnSync(process.execPath, [scriptPath, fixtureRoot], { encoding: "utf8" });
  const output = `${result.stdout ?? ""}${result.stderr ?? ""}`;
  assert.equal(result.status, expectedExit, `${name}: unexpected audit exit\n${output}`);
  assert.match(output, expectedText, `${name}: expected audit output missing\n${output}`);
}

try {
  runFixture("clean-object", { "src/app.ts": "const config = { alpha: 1, beta: 2 };" }, 0, /PASS no duplicate static object keys/);
  runFixture("duplicate-identifiers", { "src/app.ts": "const config = { alpha: 1, alpha: 2 };" }, 1, /duplicate object key "alpha"/);
  runFixture("duplicate-strings", { "src/app.js": "const config = { 'mode': 1, \"mode\": 2 };" }, 1, /duplicate object key "mode"/);
  runFixture("computed-static-key", { "src/app.ts": "const config = { [\"ready\"]: true, ready: false };" }, 1, /duplicate object key "ready"/);
  runFixture("numeric-key", { "src/app.ts": "const config = { 1: 'one', 1: 'again' };" }, 1, /duplicate object key "1"/);
  runFixture("equivalent-numeric-keys", { "src/app.ts": "const config = { 1: 'one', 0x1: 'again' };" }, 1, /duplicate object key "1"/);
  runFixture("equivalent-computed-numeric-keys", { "src/app.ts": "const config = { [1]: 'one', [0x1]: 'again' };" }, 1, /duplicate object key "1"/);
  runFixture("numeric-separator-key", { "src/app.ts": "const config = { 1000: 'one', 1_000: 'again' };" }, 1, /duplicate object key "1000"/);
  runFixture("bigint-equivalent-keys", { "src/app.ts": "const config = { 1n: 'one', 0x1n: 'again' };" }, 1, /duplicate object key "1"/);
  runFixture("computed-bigint-equivalent-keys", { "src/app.ts": "const config = { [1n]: 'one', [\"1\"]: 'again' };" }, 1, /duplicate object key \"1\"/);
  runFixture("getter-setter-pair", { "src/app.ts": "const value = { get item() { return 1; }, set item(next) {} };" }, 0, /PASS no duplicate static object keys/);
  runFixture("duplicate-getter", { "src/app.ts": "const value = { get item() { return 1; }, get item() { return 2; } };" }, 1, /duplicate object key "item"/);
  runFixture("dynamic-computed-keys", { "src/app.ts": "const value = { [keyA]: 1, [keyB]: 2 };" }, 0, /PASS no duplicate static object keys/);
  runFixture("nested-objects", { "src/app.ts": "const value = { left: { same: 1 }, right: { same: 2 } };" }, 0, /PASS no duplicate static object keys/);
  runFixture("jsx-source", { "src/App.jsx": "const props = { title: 'one', title: 'two' };" }, 1, /duplicate object key "title"/);
  runFixture("mts-source", { "src/app.mts": "const config = { mode: 'one', mode: 'two' };" }, 1, /duplicate object key "mode"/);
  runFixture("cts-source", { "src/app.cts": "const config = { mode: 'one', mode: 'two' };" }, 1, /duplicate object key "mode"/);
  console.log("PASS duplicate object-key audit fixtures: 17/17");
} finally {
  rmSync(tempRoot, { recursive: true, force: true });
}
