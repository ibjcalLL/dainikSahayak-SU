import assert from "node:assert/strict";
import { mkdtempSync, mkdirSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { spawnSync } from "node:child_process";

const scriptPath = resolve(dirname(fileURLToPath(import.meta.url)), "client-secret-scan.mjs");
const tempRoot = mkdtempSync(join(tmpdir(), "dainik-client-secret-scan-"));

function runFixture(name, files, expectedExit, expectedText) {
  const fixtureRoot = join(tempRoot, name);
  mkdirSync(fixtureRoot, { recursive: true });
  for (const [relativePath, content] of Object.entries(files)) {
    const destination = join(fixtureRoot, relativePath);
    mkdirSync(dirname(destination), { recursive: true });
    writeFileSync(destination, content, "utf8");
  }

  const result = spawnSync(process.execPath, [scriptPath], {
    cwd: fixtureRoot,
    encoding: "utf8"
  });
  const output = `${result.stdout ?? ""}${result.stderr ?? ""}`;
  assert.equal(result.status, expectedExit, `${name}: unexpected scanner exit\n${output}`);
  assert.match(output, expectedText, `${name}: expected output was not present\n${output}`);
}

try {
  runFixture(
    "clean",
    { "src/app.ts": 'export const greeting = "hello";\n', "public/config.js": "window.demoMode = true;\n" },
    0,
    /PASS client-side secret scan/
  );

  runFixture(
    "public-leak",
    { "public/runtime.js": 'const token = "ghp_123456789012345678901234567890123456";\n' },
    1,
    /possible GitHub personal access token/
  );

  runFixture(
    "nested-public-leak",
    { "public/assets/runtime/config.js": 'const token = "ghp_abcdefghijklmnopqrstuvwxyz1234567890";\\n' },
    1,
    /possible GitHub personal access token/
  );

  runFixture(
    "env-leak",
    { ".env.local": 'API_SECRET="this-is-a-deliberate-test-secret-value"\\n' },
    1,
    /possible hard-coded credential assignment/
  );

  runFixture(
    "production-env-leak",
    { ".env.production": 'CLIENT_SECRET="another-deliberate-test-secret-value"\\n' },
    1,
    /possible hard-coded credential assignment/
  );

  console.log("PASS client-side secret scanner fixtures: 5/5");
} finally {
  rmSync(tempRoot, { recursive: true, force: true });
}
