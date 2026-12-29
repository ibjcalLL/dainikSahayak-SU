import { readdirSync, readFileSync } from "node:fs";
import { dirname, extname, join, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";
const require = createRequire(import.meta.url);
const loadedTypeScript = require("typescript");
const ts = loadedTypeScript.default ?? loadedTypeScript;
// TypeScript 7 package entry points may expose the compiler API under default.
// Keep explicit fallbacks for script kinds and latest target for compatible parsers.
const scriptKinds = ts.ScriptKind ?? { JS: 1, JSX: 2, TS: 3, TSX: 4 };
const latestScriptTarget = ts.ScriptTarget?.Latest ?? 99;

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const targetRoot = process.argv[2] ? resolve(process.argv[2]) : repoRoot;
const ignoredDirectories = new Set([
  ".git", "node_modules", "dist", "coverage", ".gradle", "build", ".next", ".vite"
]);
const sourceExtensions = new Map([
  [".js", scriptKinds.JS],
  [".jsx", scriptKinds.JSX],
  [".mjs", scriptKinds.JS],
  [".cjs", scriptKinds.JS],
  [".ts", scriptKinds.TS],
  [".mts", scriptKinds.TS],
  [".cts", scriptKinds.TS],
  [".tsx", scriptKinds.TSX]
]);
const findings = [];
let scannedFiles = 0;

function staticPropertyName(name) {
  if (ts.isIdentifier(name) || ts.isStringLiteral(name) ||
      ts.isNumericLiteral(name) || ts.isNoSubstitutionTemplateLiteral(name)) {
    return name.text;
  }
  if (ts.isComputedPropertyName(name)) {
    const expression = name.expression;
    if (ts.isStringLiteral(expression) || ts.isNumericLiteral(expression) ||
        ts.isNoSubstitutionTemplateLiteral(expression)) return expression.text;
  }
  return null;
}

function inspectObjectLiteral(sourceFile, filePath, node) {
  const seen = new Map();
  for (const member of node.properties) {
    if (ts.isSpreadAssignment(member)) continue;
    const name = staticPropertyName(member.name);
    if (name === null) continue;

    const kind = ts.isGetAccessorDeclaration(member) ? "get"
      : ts.isSetAccessorDeclaration(member) ? "set" : "value";
    const previous = seen.get(name) ?? [];
    const complementaryAccessors = previous.length === 1 &&
      ((previous[0].kind === "get" && kind === "set") ||
       (previous[0].kind === "set" && kind === "get"));
    if (previous.length && !complementaryAccessors) {
      const line = sourceFile.getLineAndCharacterOfPosition(member.name.getStart(sourceFile)).line + 1;
      const first = previous[0].line;
      findings.push(`${relative(targetRoot, filePath)}:${first}/${line} duplicate object key "${name}"`);
    }
    previous.push({
      kind,
      line: sourceFile.getLineAndCharacterOfPosition(member.name.getStart(sourceFile)).line + 1
    });
    seen.set(name, previous);
  }
}

function inspectFile(filePath) {
  const extension = extname(filePath).toLowerCase();
  const scriptKind = sourceExtensions.get(extension);
  if (scriptKind === undefined) return;
  const source = readFileSync(filePath, "utf8");
  scannedFiles += 1;
  const sourceFile = ts.createSourceFile(filePath, source, latestScriptTarget, true, scriptKind);

  function visit(node) {
    if (ts.isObjectLiteralExpression(node)) inspectObjectLiteral(sourceFile, filePath, node);
    ts.forEachChild(node, visit);
  }
  visit(sourceFile);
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

console.log("Dainik Sahayak duplicate object-key audit");
walk(targetRoot);
console.log(`Scanned ${scannedFiles} JavaScript/TypeScript source files.`);
if (findings.length) {
  console.error("FAIL duplicate static object keys:");
  for (const finding of findings) console.error(`  ${finding}`);
  process.exitCode = 1;
} else {
  console.log("PASS no duplicate static object keys detected.");
}
