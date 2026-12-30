import { createHash } from "node:crypto";
import { readdirSync, readFileSync } from "node:fs";
import { dirname, extname, join, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { TextDecoder } from "node:util";

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const targetRoot = process.argv[2] ? resolve(process.argv[2]) : repoRoot;
const ignoredDirectories = new Set([
  ".git", "node_modules", "dist", "coverage", ".gradle", "build", ".next", ".vite"
]);
const duplicateCheckExtensions = new Set([
  ".ts", ".tsx", ".mts", ".cts", ".js", ".jsx", ".mjs", ".cjs", ".vue", ".svelte", ".html",
  ".java", ".kt", ".kts", ".cs", ".go", ".rs", ".swift", ".dart", ".rb", ".php", ".py", ".json", ".yml",
  ".yaml", ".toml", ".gradle", ".kts", ".sh", ".ps1"
]);
const conflictStart = /^<<<<<<<(?: .*)?$/;
const conflictSeparator = /^=======$/;
const conflictEnd = /^>>>>>>>(?: .*)?$/;
const conflictBase = /^\|{7}(?: .*)?$/;
const conflictFindings = [];
const duplicateImportFindings = [];
const duplicateRouteFindings = [];
const duplicateTopLevelPythonDeclarationFindings = [];
const duplicateCandidates = new Map();
const utf8 = new TextDecoder("utf-8", { fatal: true });
let scannedFiles = 0;
let skippedBinaryFiles = 0;
let scannedPythonFiles = 0;

function inspectFile(path) {
  const bytes = readFileSync(path);
  // Binary files are excluded by content, not extension, so extensionless scripts,
  // Java sources, SVGs, lockfiles and new text formats are included automatically.
  if (bytes.includes(0)) {
    skippedBinaryFiles += 1;
    return;
  }

  let content;
  try {
    content = utf8.decode(bytes);
  } catch {
    skippedBinaryFiles += 1;
    return;
  }

  scannedFiles += 1;
  const extension = extname(path).toLowerCase();
  if (extension === ".py") scannedPythonFiles += 1;
  const lines = content.split(/\r?\n/);
  const imports = new Map();
  const registrations = new Map();
  const topLevelPythonDeclarations = new Map();

  if (extension === ".py") {
    for (let index = 0; index < lines.length; index += 1) {
      const declaration = lines[index].match(/^(?:async\s+)?(?:def|class)\s+([A-Za-z_][A-Za-z0-9_]*)\b/);
      if (!declaration) continue;
      const name = declaration[1];
      const previous = topLevelPythonDeclarations.get(name);
      if (previous !== undefined) {
        duplicateTopLevelPythonDeclarationFindings.push(`${relative(targetRoot, path)}:${previous}/${index + 1} repeated top-level Python declaration ${name}`);
      } else {
        topLevelPythonDeclarations.set(name, index + 1);
      }
    }
  }

  if (duplicateCheckExtensions.has(extension)) {
    for (let index = 0; index < lines.length; index += 1) {
      const normalized = lines[index].trim();
      const importDeclaration = /^(?:import\s.+|from\s+.+\s+import\s+.+|using\s+[\w.]+;?|use\s+[\w:*{}, ]+;|require\s*\(.+\))$/;
      if (importDeclaration.test(normalized)) {
        const previous = imports.get(normalized);
        if (previous !== undefined) {
          duplicateImportFindings.push(`${relative(targetRoot, path)}:${previous}/${index + 1} duplicate import declaration`);
        } else {
          imports.set(normalized, index + 1);
        }
      }
      const routeRegistration = normalized.match(/^@?([A-Za-z_][A-Za-z0-9_]*)\.(?:get|post|put|patch|delete|include_router)\(/);
      // Limit this heuristic to conventional HTTP app/router receivers.
      if (routeRegistration && /(?:^|_)(?:app|api|router)(?:_|$)/i.test(routeRegistration[1])) {
        const previous = registrations.get(normalized);
        if (previous !== undefined) {
          duplicateRouteFindings.push(`${relative(targetRoot, path)}:${previous}/${index + 1} duplicate route registration`);
        } else {
          registrations.set(normalized, index + 1);
        }
      }
    }

  }

  // Compare exact bytes for every UTF-8 text file, independent of extension.
  // Identical files are advisory: Android resource names and legal notices can
  // require separate paths even when their contents are intentionally equal.
  const digest = createHash("sha256").update(bytes).digest("hex");
  const entries = duplicateCandidates.get(digest) ?? [];
  entries.push(relative(targetRoot, path));
  duplicateCandidates.set(digest, entries);

  let inConflict = false;
  let startLine = 0;
  let hasSeparator = false;
  let hasBase = false;

  for (let index = 0; index < lines.length; index += 1) {
    const line = lines[index];
    if (!inConflict) {
      if (conflictStart.test(line)) {
        inConflict = true;
        startLine = index + 1;
        hasSeparator = false;
        hasBase = false;
      } else if (conflictSeparator.test(line)) {
        conflictFindings.push(`${relative(targetRoot, path)}:${index + 1} orphan merge-conflict separator`);
      } else if (conflictEnd.test(line)) {
        conflictFindings.push(`${relative(targetRoot, path)}:${index + 1} orphan merge-conflict end marker`);
      } else if (conflictBase.test(line)) {
        conflictFindings.push(`${relative(targetRoot, path)}:${index + 1} orphan merge-conflict base marker`);
      }
      continue;
    }

    if (conflictBase.test(line)) {
      if (hasBase || hasSeparator) {
        conflictFindings.push(`${relative(targetRoot, path)}:${index + 1} misplaced or duplicate merge-conflict base marker`);
      } else {
        hasBase = true;
      }
    } else if (conflictSeparator.test(line)) {
      if (hasSeparator) {
        conflictFindings.push(`${relative(targetRoot, path)}:${index + 1} duplicate merge-conflict separator`);
      }
      hasSeparator = true;
    } else if (conflictStart.test(line)) {
      conflictFindings.push(`${relative(targetRoot, path)}:${index + 1} nested merge-conflict start marker`);
    } else if (conflictEnd.test(line)) {
      conflictFindings.push(
        `${relative(targetRoot, path)}:${startLine}-${index + 1} unresolved merge-conflict block${hasSeparator ? "" : " (missing separator)"}`
      );
      inConflict = false;
    }
  }

  if (inConflict) {
    conflictFindings.push(`${relative(targetRoot, path)}:${startLine} unterminated merge-conflict block`);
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

console.log("Dainik Sahayak repository integrity audit");
walk(targetRoot);
console.log(`Scanned ${scannedFiles} UTF-8 text files (including ${scannedPythonFiles} Python files); skipped ${skippedBinaryFiles} binary/non-UTF-8 files.`);

if (conflictFindings.length) {
  console.error("FAIL merge-conflict markers or malformed conflict blocks:");
  for (const finding of conflictFindings) console.error(`  ${finding}`);
} else {
  console.log("PASS no merge-conflict markers or malformed conflict blocks detected.");
}

// Android requires both adaptive-icon resource names. Keep these distinct paths
// even though their current XML payloads are intentionally identical.
const intentionalDuplicateFileGroups = [
  new Set([
    "apps/web/android/app/src/main/res/mipmap-anydpi-v26/ic_launcher.xml",
    "apps/web/android/app/src/main/res/mipmap-anydpi-v26/ic_launcher_round.xml"
  ])
];
const exactDuplicates = [...duplicateCandidates.values()].filter((paths) => paths.length > 1);
const unexpectedExactDuplicates = exactDuplicates.filter((paths) =>
  !intentionalDuplicateFileGroups.some((allowed) =>
    allowed.size === paths.length && paths.every((path) => allowed.has(path))
  )
);
if (unexpectedExactDuplicates.length) {
  console.error("FAIL byte-identical UTF-8 text files outside the intentional Android resource allowlist:");
  for (const paths of unexpectedExactDuplicates) console.error(`  ${paths.join(" = ")}`);
} else {
  console.log("PASS no unexpected byte-identical UTF-8 text files detected.");
}
if (exactDuplicates.length !== unexpectedExactDuplicates.length) {
  console.log("INFO preserved the two distinct Android adaptive-icon resource names (ic_launcher.xml and ic_launcher_round.xml).");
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

if (duplicateTopLevelPythonDeclarationFindings.length) {
  console.warn("WARN repeated top-level Python declarations (review scope/conditional definitions before removal):");
  for (const finding of duplicateTopLevelPythonDeclarationFindings) console.warn(`  ${finding}`);
} else {
  console.log("PASS no repeated top-level Python declarations detected.");
}

if (conflictFindings.length || unexpectedExactDuplicates.length || duplicateImportFindings.length || duplicateRouteFindings.length) {
  process.exitCode = 1;
}
