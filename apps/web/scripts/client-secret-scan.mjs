import { existsSync, readdirSync, readFileSync } from "node:fs";
import { extname, join } from "node:path";

const roots = [
  "src",
  "public",
  "index.html",
  "vite.config.ts",
  "capacitor.config.ts",
  "package.json",
  "package-lock.json",
  ".npmrc"
];
// Include every root-level .env* file, including mode-specific variants such
// as .env.production.local and .env.test, without recursively scanning folders.
const extensions = new Set([".ts", ".tsx", ".js", ".jsx", ".html", ".json", ".css"]);
const findings = [];
const checks = [
  { name: "private key material", pattern: /-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/ },
  { name: "GitHub personal access token", pattern: /gh[pousr]_[A-Za-z0-9_]{30,}/ },
  { name: "AWS access key identifier", pattern: /AKIA[0-9A-Z]{16}/ },
  { name: "hard-coded credential assignment", pattern: /(?:password|passwd|client_secret|api_secret)\s*[:=]\s*["'][^"'\s]{8,}["']/i },
  { name: "embedded JWT-like token", pattern: /eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}/ },
  { name: "hard-coded bearer token", pattern: /authorization\s*[:=]\s*["']Bearer\s+[A-Za-z0-9._~+\/-]{16,}["']/i },
  { name: "Slack token", pattern: /xox[baprs]-[A-Za-z0-9-]{10,}/ },
  { name: "GitLab personal access token", pattern: /glpat-[A-Za-z0-9_-]{20,}/ },
  { name: "Google API key", pattern: /AIza[0-9A-Za-z_-]{35}/ },
  { name: "Stripe live secret key", pattern: /sk_live_[0-9a-zA-Z]{24,}/ }
];

function walk(path) {
  for (const entry of readdirSync(path, { withFileTypes: true })) {
    const full = join(path, entry.name);
    if (entry.isDirectory()) walk(full);
    else if (extensions.has(extname(entry.name))) inspect(full);
  }
}

function inspect(path) {
  const content = readFileSync(path, "utf8");
  for (const check of checks) {
    if (check.pattern.test(content)) findings.push(`${path}: possible ${check.name}`);
  }
}

const rootEnvFiles = readdirSync(".", { withFileTypes: true })
  .filter((entry) => entry.isFile() && entry.name.startsWith(".env"))
  .map((entry) => entry.name);

for (const root of [...roots, ...rootEnvFiles]) {
  if (!existsSync(root)) continue;
  if (root === "src" || root === "public") walk(root);
  else inspect(root);
}

if (findings.length) {
  console.error("Client-side secret scan failed:");
  for (const finding of findings) console.error(`FAIL ${finding}`);
  process.exitCode = 1;
} else {
  console.log("PASS client-side secret scan: no high-confidence credential patterns found.");
  console.log("Note: this heuristic is not a substitute for repository secret scanning or security review.");
}
