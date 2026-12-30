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
  const result = spawnSync(process.execPath, [scriptPath, fixtureRoot], { encoding: "utf8" });
  const output = `${result.stdout ?? ""}${result.stderr ?? ""}`;
  assert.equal(result.status, expectedExit, `${name}: unexpected audit exit\n${output}`);
  assert.match(output, expectedText, `${name}: expected audit output missing\n${output}`);
}

try {
  runFixture("clean", { "src/app.ts": "export const answer = 42;\n" }, 0, /PASS no merge-conflict markers/);
  runFixture("standard-conflict", { "src/app.ts": "<<<<<<< HEAD\nleft\n=======\nright\n>>>>>>> feature\n" }, 1, /unresolved merge-conflict block/);
  runFixture("missing-separator", { "src/app.ts": "<<<<<<< HEAD\nleft\n>>>>>>> feature\n" }, 1, /missing separator/);
  runFixture("unterminated", { "src/app.ts": "<<<<<<< HEAD\nleft\n" }, 1, /unterminated merge-conflict block/);
  runFixture("orphan-separator", { "src/app.ts": "=======\n" }, 1, /orphan merge-conflict separator/);
  runFixture("orphan-end", { "src/app.ts": ">>>>>>> feature\n" }, 1, /orphan merge-conflict end marker/);
  runFixture("orphan-base", { "src/app.ts": "||||||| base\n" }, 1, /orphan merge-conflict base marker/);
  runFixture("nested-start", { "src/app.ts": "<<<<<<< HEAD\n<<<<<<< nested\n=======\nright\n>>>>>>> feature\n" }, 1, /nested merge-conflict start marker/);
  runFixture("duplicate-separator", { "src/app.ts": "<<<<<<< HEAD\nleft\n=======\nmid\n=======\nright\n>>>>>>> feature\n" }, 1, /duplicate merge-conflict separator/);
  runFixture("java-source-is-scanned", { "src/Main.java": "<<<<<<< HEAD\nclass Main {}\n" }, 1, /unterminated merge-conflict block/);
  runFixture("svg-source-is-scanned", { "assets/brand.svg": "=======\n" }, 1, /orphan merge-conflict separator/);
  runFixture("extensionless-text-is-scanned", { "scripts/pre-commit": "<<<<<<< HEAD\n" }, 1, /unterminated merge-conflict block/);
  runFixture("binary-is-skipped", { "assets/image.bin": "PNG\u0000binary" }, 0, /skipped 1 binary/);
  runFixture("duplicate-imports", { "src/app.ts": "import { useState } from \"react\";\nimport { useState } from \"react\";\n" }, 1, /duplicate import declaration/);
  runFixture("duplicate-python-imports", { "src/api.py": "from fastapi import FastAPI\nfrom fastapi import FastAPI\n" }, 1, /duplicate import declaration/);
  runFixture("repeated-top-level-python-declarations", { "src/api.py": "def build():\n    return 1\n\nclass Service:\n    pass\n\ndef build():\n    return 2\n" }, 0, /repeated top-level Python declaration build/);
  runFixture("cross-language-duplicate-imports", { "src/app.mts": "import { value } from \"pkg\";\nimport { value } from \"pkg\";\n", "src/Component.vue": "import { value } from \"pkg\";\nimport { value } from \"pkg\";\n", "src/Widget.svelte": "import { value } from \"pkg\";\nimport { value } from \"pkg\";\n", "src/main.go": "import \"fmt\"\nimport \"fmt\"\n", "src/lib.rs": "use std::fmt;\nuse std::fmt;\n", "src/Main.kt": "import kotlin.collections.List\nimport kotlin.collections.List\n", "src/Main.swift": "import Foundation\nimport Foundation\n", "src/main.dart": "import 'dart:math';\nimport 'dart:math';\n", "src/Main.cs": "using System;\nusing System;\n", "src/task.rb": "require(\"json\")\nrequire(\"json\")\n", "src/Service.php": "use App\\Service;\nuse App\\Service;\n" }, 1, /duplicate import declaration/);
  runFixture("duplicate-routes", { "src/api.py": "@app.get(\"/health\")\n@app.get(\"/health\")\n" }, 1, /duplicate route registration/);
  runFixture("distinct-route-methods", { "src/api.py": "@app.get(\"/health\")\n@app.post(\"/health\")\n" }, 0, /PASS no exact duplicate route registrations/);
  runFixture("duplicate-files-fail", { "src/one.ts": "export const same = true;\n", "src/two.ts": "export const same = true;\n" }, 1, /FAIL byte-identical UTF-8 text files/);
  runFixture("intentional-android-launcher-resource-aliases", { "apps/web/android/app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml": "<adaptive-icon />\\n", "apps/web/android/app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml": "<adaptive-icon />\\n" }, 0, /preserved the two distinct Android adaptive-icon resource names/);
  runFixture("duplicate-extensionless-text-files-are-review-only", { "docs/NOTICE": "same notice\\n", "docs/NOTICE.copy": "same notice\\n" }, 0, /byte-identical UTF-8 text files/);
  console.log("PASS repository conflict audit fixtures: 21/21");
} finally {
  rmSync(tempRoot, { recursive: true, force: true });
}
