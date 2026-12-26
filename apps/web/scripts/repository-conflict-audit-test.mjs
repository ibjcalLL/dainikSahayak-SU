import assert from "node:assert/strict";
import { mkdtempSync, mkdirSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { spawnSync } from "node:child_process";

const scriptPath = resolve(dirname(fileURLToPath(import.meta.url)), "repository-conflict-audit.mjs");
const tempRoot = mkdtempSync(join(tmpdir(), "dainik-repository-audit-"));

function runFixture(name, files, expectedExit, expectedText) {
  const fixtureRoot = join(tempRoot, name);
  mkdirSync(fixtureRoot, { recursive: true });
  for (const [relativePath, content] of Object.entries(files)) {
    const destination = join(fixtureRoot, relativePath);
    mkdirSync(dirname(destination), { recursive: true });
    writeFileSync(destination, content, "utf8");
  }
  const result = spawnSync(process.execPath, [scriptPath, fixtureRoot], {
    encoding: "utf8"
  });
  const output = `${result.stdout ?? ""}${result.stderr ?? ""}`;
  assert.equal(result.status, expectedExit, `${name}: unexpected audit exit\n${output}`);
  assert.match(output, expectedText, `${name}: expected audit output missing\n${output}`);
}

try {
  runFixture(
    "clean",
    { "src/app.ts": "export const answer = 42;\n", "README.md": "# Clean fixture\n" },
    0,
    /PASS no complete or unterminated Git merge-conflict blocks detected/
  );
  runFixture(
    "merge-conflict",
    { "src/app.ts": "<<<<<<< HEAD\nconst value = 1;\n=======\nconst value = 2;\n>>>>>>> feature\n" },
    1,
    /unresolved merge-conflict block/
  );
  runFixture(
    "malformed-complete-conflict",
    { "src/app.ts": "<<<<<<< HEAD\nconst value = 1;\n>>>>>>> feature\n" },
    1,
    /unresolved merge-conflict block/
  );
  runFixture(
    "unterminated-conflict",
    { "src/app.ts": "<<<<<<< HEAD\nconst value = 1;\n" },
    1,
    /unterminated merge-conflict block/
  );
  runFixture(
    "bare-conflict-markers",
    { "src/app.ts": "<<<<<<<\nconst value = 1;\n>>>>>>>\n" },
    1,
    /unresolved merge-conflict block/
  );
  runFixture(
    "duplicate-imports",
    { "src/app.ts": `import { useState } from "react";
import { useState } from "react";` },
    1,
    /duplicate import declaration/
  );
  runFixture(
    "duplicate-routes",
    { "src/api.py": `@app.get("/health")
@app.get("/health")` },
    1,
    /duplicate route registration/
  );
  runFixture(
    "duplicate-files",
    { "src/one.ts": "export const shared = true;\n", "src/two.ts": "export const shared = true;\n" },
    0,
    /byte-identical source\/configuration files/
  );
  runFixture(
    "duplicate-python-imports",
    { "src/api.py": `from fastapi import FastAPI
from fastapi import FastAPI
` },
    1,
    /duplicate import declaration/
  );
  runFixture(
    "valid-distinct-route-methods",
    { "src/api.py": String.raw`@app.get("/health")
@app.post("/health")` },
    0,
    /PASS no exact duplicate route registrations detected/
  );
  runFixture(
    "valid-distinct-import-bindings",
    { "src/app.ts": String.raw`import { useState } from "react";
import { useEffect } from "react";` },
    0,
    /PASS no exact duplicate import declarations detected/
  );
  runFixture(
    "duplicate-router-inclusion",
    { "src/api.py": String.raw`api_router.include_router(users.router)
api_router.include_router(users.router)` },
    1,
    /duplicate route registration/
  );
  console.log("PASS repository conflict audit fixtures: 12/12");
} finally {
  rmSync(tempRoot, { recursive: true, force: true });
}
