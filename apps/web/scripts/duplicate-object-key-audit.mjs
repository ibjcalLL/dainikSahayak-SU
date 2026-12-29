import { readdirSync, readFileSync } from "node:fs";
import { dirname, extname, join, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import {
  isBigIntLiteral,
  isComputedPropertyName,
  isGetAccessorDeclaration,
  isIdentifier,
  isNoSubstitutionTemplateLiteral,
  isNumericLiteral,
  isObjectLiteralExpression,
  isSetAccessorDeclaration,
  isSpreadAssignment,
  isStringLiteral
} from "typescript/ast/is";
import { API } from "typescript/sync";

// TypeScript 7.1 split its compiler API into focused entry points.
// Keep the synchronous API and AST helpers explicit instead of loading the
// legacy TypeScript 6 monolithic API from the TypeScript 7 package root.
using api = new API();

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const targetRoot = process.argv[2] ? resolve(process.argv[2]) : repoRoot;
const ignoredDirectories = new Set([
  ".git", "node_modules", "dist", "coverage", ".gradle", "build", ".next", ".vite"
]);
const sourceExtensions = new Set([
  ".js", ".jsx", ".mjs", ".cjs", ".ts", ".mts", ".cts", ".tsx"
]);
const findings = [];
let scannedFiles = 0;

function staticPropertyName(name) {
  if (isIdentifier(name) || isStringLiteral(name) ||
      isNoSubstitutionTemplateLiteral(name)) {
    return name.text;
  }
  if (isNumericLiteral(name)) return normalizeNumericPropertyName(name.text);
  if (isBigIntLiteral(name)) return normalizeNumericPropertyName(`${name.text}n`);
  if (isComputedPropertyName(name)) {
    const expression = name.expression;
    if (isStringLiteral(expression) || isNoSubstitutionTemplateLiteral(expression)) {
      return expression.text;
    }
    if (isNumericLiteral(expression)) return normalizeNumericPropertyName(expression.text);
    if (isBigIntLiteral(expression)) return normalizeNumericPropertyName(`${expression.text}n`);
  }
  return null;
}

function normalizeNumericPropertyName(text) {
  const normalized = text.replaceAll("_", "");
  try {
    // JavaScript coerces numeric property names to their canonical string form.
    // BigInt literals are also converted to decimal strings when used as keys.
    return normalized.endsWith("n")
      ? String(BigInt(normalized.slice(0, -1)))
      : String(Number(normalized));
  } catch {
    return text;
  }
}

function inspectObjectLiteral(sourceFile, filePath, node) {
  const seen = new Map();
  for (const member of node.properties) {
    if (isSpreadAssignment(member)) continue;
    const name = staticPropertyName(member.name);
    if (name === null) continue;

    const kind = isGetAccessorDeclaration(member) ? "get"
      : isSetAccessorDeclaration(member) ? "set" : "value";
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
  if (!sourceExtensions.has(extension)) return;
  const source = readFileSync(filePath, "utf8");
  scannedFiles += 1;
  using lease = api.createSourceFile(filePath, source);
  const sourceFile = lease.sourceFile;

  function visit(node) {
    if (isObjectLiteralExpression(node)) inspectObjectLiteral(sourceFile, filePath, node);
    node.forEachChild(visit);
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
