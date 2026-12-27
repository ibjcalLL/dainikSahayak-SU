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
    { "public/assets/runtime/config.js": 'const token = "ghp_abcdefghijklmnopqrstuvwxyz1234567890";\n' },
    1,
    /possible GitHub personal access token/
  );

  runFixture(
    "env-leak",
    { ".env.local": 'API_SECRET="this-is-a-deliberate-test-secret-value"\n' },
    1,
    /possible hard-coded credential assignment/
  );

  runFixture(
    "production-env-leak",
    { ".env.production": 'CLIENT_SECRET="another-deliberate-test-secret-value"\n' },
    1,
    /possible hard-coded credential assignment/
  );

  runFixture(
    "development-local-env-leak",
    { ".env.development.local": 'API_SECRET="development-local-fixture-secret-value"\n' },
    1,
    /possible hard-coded credential assignment/
  );

  runFixture(
    "test-env-leak",
    { ".env.test": 'CLIENT_SECRET="test-env-fixture-secret-value"\n' },
    1,
    /possible hard-coded credential assignment/
  );

  runFixture(
    "private-key-leak",
    { "src/key.ts": "-----BEGIN PRIVATE KEY-----\nfixture-material\n" },
    1,
    /possible private key material/
  );

  runFixture(
    "aws-key-leak",
    { "src/cloud.ts": 'const accessKey = "AKIA1234567890ABCDEF";\n' },
    1,
    /possible AWS access key identifier/
  );

  runFixture(
    "jwt-leak",
    { "src/session.ts": 'const token = "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.signaturevalue123456";\n' },
    1,
    /possible embedded JWT-like token/
  );

  runFixture(
    "bearer-leak",
    { "src/api.ts": 'const authorization = "Bearer abcdefghijklmnopQRSTUV";\n' },
    1,
    /possible hard-coded bearer token/
  );

  runFixture(
    "slack-token-leak",
    { "public/integration.js": 'const token = "xoxb-1234567890-abcdefghijkl";\n' },
    1,
    /possible Slack token/
  );


  runFixture(
    "gitlab-token-leak",
    { "src/gitlab.ts": 'const token = "glpat-abcdefghijklmnopqrstuvwxyz1234";\\n' },
    1,
    /possible GitLab personal access token/
  );

  runFixture(
    "google-api-key-leak",
    { "public/maps.js": 'const key = "AIza12345678901234567890123456789012345";\\n' },
    1,
    /possible Google API key/
  );

  runFixture(
    "stripe-live-secret-leak",
    { "src/payments.ts": 'const key = "' + "sk_live_" + "123456789012345678901234" + '";\\n' },
    1,
    /possible Stripe live secret key/
  );

  console.log("PASS client-side secret scanner fixtures: 15/15");
} finally {
  rmSync(tempRoot, { recursive: true, force: true });
}
