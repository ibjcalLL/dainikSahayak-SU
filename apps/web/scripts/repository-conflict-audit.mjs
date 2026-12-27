import { createHash } from "node:crypto";
import { readdirSync, readFileSync } from "node:fs";
import { dirname, extname, join, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const targetRoot = process.argv[2] ? resolve(process.argv[2]) : repoRoot;
const ignoredDirectories = new Set([".git", "node_modules", "dist", "coverage", ".gradle", "build"]);
const textExtensions = new Set([
  ".md", ".txt", ".json", ".jsonc", ".yml", ".yaml", ".toml", ".ini", ".properties",
  ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py", ".css", ".scss", ".html", ".xml",
  ".gradle", ".kts", ".sh", ".bat", ".ps1", ".sql", ".conf", ".cfg", ".gitignore", ".npmrc"
]);
const duplicateCheckExtensions = new Set([
  ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".py", ".json", ".yml", ".yaml",
  ".toml", ".gradle", ".kts", ".sh", ".ps1"
]);
const conflictStart = /^<<<<<<<(?: .*)?$/;
const conflictSeparator = /^=======$/;
const conflictEnd = /^>>>>>>>(?: .*)?$/;
const conflictBase = /^\|{7}(?: .*)?$/;
const conflictFindings = [];
const duplicateImportFindings = [];
const duplicateRouteFindings = [];
const duplicateCandidates = new Map();
let scannedFiles = 0;
let scannedPythonFiles = 0;

function inspectFile(path) {
  const extension = extname(path).toLowerCase();
  const name = path.split(/[\\/]/).pop();
  const specialTextNames = new Set([
    ".env", ".env.example", ".dockerignore", ".gitattributes", ".editorconfig",
    "Dockerfile", "Makefile", "Procfile", "LICENSE", "README", "gradlew", "gradlew.bat"
  ]);
  if (!textExtensions.has(extension) && !specialTextNames.has(name)) return;

  const content = readFileSync(path, "utf8");
  scannedFiles += 1;
  if (extension === ".py") scannedPythonFiles += 1;
  const lines = content.split(/\r?\n/);
  const imports = new Map();
  const registrations = new Map();
  for (let index = 0; index < lines.length; index += 1) {
    const normalized = lines[index].trim();
    if (/^(?:import\s.+|from\s+.+\s+import\s+.+)$/.test(normalized)) {
      const previous = imports.get(normalized);
      if (previous !== undefined) {
        duplicateImportFindings.push(`${relative(targetRoot, path)}:${previous}/${index + 1} duplicate import declaration`);
      } else {
        imports.set(normalized, index + 1);
      }
    }
    const routeRegistration = normalized.match(/^@?([A-Za-z_][A-Za-z0-9_]*)\.(?:get|post|put|patch|delete|include_router)\(/);
    // Restrict this heuristic to conventional HTTP application/router receivers.
    // Generic objects such as IndexedDB stores also expose put/delete methods.
    if (routeRegistration && /(?:^|_)(?:app|api|router)(?:_|$)/i.test(routeRegistration[1])) {
      const previous = registrations.get(normalized);
      if (previous !== undefined) {
        duplicateRouteFindings.push(`${relative(targetRoot, path)}:${previous}/${index + 1} duplicate route registration`);
      } else {
        registrations.set(normalized, index + 1);
      }
    }
  }
  let inConflict = false;
  let startLine = 0;

  for (let index = 0; index < lines.length; index += 1) {
    const line = lines[index];
    if (!inConflict && conflictStart.test(line)) {
      inConflict = true;
      startLine = index + 1;
      continue;
    }
    if (inConflict && (conflictBase.test(line) || conflictSeparator.test(line))) {
      continue;
    }
    if (inConflict && conflictEnd.test(line)) {
      conflictFindings.push(`${relative(targetRoot, path)}:${startLine}-${index + 1} unresolved merge-conflict block`);
      inConflict = false;
    }
  }
  if (inConflict) conflictFindings.push(`${relative(targetRoot, path)}:${startLine} unterminated merge-conflict block`);

  if (duplicateCheckExtensions.has(extension)) {
    const digest = createHash("sha256").update(content).digest("hex");
    const entries = duplicateCandidates.get(digest) ?? [];
    entries.push(relative(targetRoot, path));
    duplicateCandidates.set(digest, entries);
  }
}

function walk(directory) {
  for (const entry of readdirSync(directory, { withFileTypes: true })) {
    if (entry.isSymbolicLink()) continue;
    const path = join(directory, entry.name);
    if (entry.isDirectory()) {
      if (!ignoredDirectories.has(entry.name)) walk(path);
    } else if (entry.isFile()) {
      inspectFile(path);
    }
  }
}

console.log("Dainik Sahayak repository conflict audit");
walk(targetRoot);
console.log(`Scanned ${scannedFiles} supported text/source/configuration files, including ${scannedPythonFiles} Python files.`);

if (conflictFindings.length) {
  console.error("FAIL unresolved merge-conflict markers:");
  for (const finding of conflictFindings) console.error(`  ${finding}`);
} else {
  console.log("PASS no complete or unterminated Git merge-conflict blocks detected.");
}

const exactDuplicates = [...duplicateCandidates.values()].filter((paths) => paths.length > 1);
if (exactDuplicates.length) {
  console.warn("WARN byte-identical source/configuration files (review; not automatically errors):");
  for (const paths of exactDuplicates) console.warn(`  ${paths.join(" = ")}`);
} else {
  console.log("PASS no byte-identical source/configuration files detected.");
}

if (duplicateImportFindings.length) {
  console.error("FAIL duplicate import declarations:");
  for (const finding of duplicateImportFindings) console.error(`  ${finding}`);
} else {
  console.log("PASS no exact duplicate import declarations detected.");
}

if (duplicateRouteFindings.length) {
  console.error("FAIL duplicate route registrations:");
  for (const finding of duplicateRouteFindings) console.error(`  ${finding}`);
} else {
  console.log("PASS no exact duplicate route registrations detected.");
}

if (conflictFindings.length || duplicateImportFindings.length || duplicateRouteFindings.length) process.exitCode = 1;
