import { existsSync, readdirSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";
import { spawnSync } from "node:child_process";

function probe(command, args = ["--version"]) {
  const result = spawnSync(command, args, { encoding: "utf8", timeout: 8000 });
  if (result.error) return { ok: false, output: result.error.message };
  if (result.status !== 0) return { ok: false, output: (result.stderr || result.stdout || `exit ${result.status}`).trim() };
  return { ok: true, output: (result.stdout || result.stderr || "").trim().split("\n").slice(0, 3).join(" | ") };
}

const report = [];
function add(name, value, state = "INFO") {
  report.push({ name, value, state });
}

const node = process.versions.node;
const nodeMajor = Number(node.split(".")[0]);
add("Node.js", node, nodeMajor === 24 ? "PASS" : "BLOCKED: requires 24.x");

const npm = probe("npm");
add("npm", npm.ok ? npm.output : npm.output, npm.ok ? "FOUND" : "MISSING");

const java = probe("java");
add("Java", java.ok ? java.output : java.output, java.ok ? "FOUND: verify generated Gradle compatibility" : "MISSING");

const gradle = probe("gradle");
add("System Gradle", gradle.ok ? gradle.output : gradle.output, gradle.ok ? "FOUND: wrapper remains authoritative" : "NOT INSTALLED: wrapper preferred");

const sdkCandidates = [
  process.env.ANDROID_HOME,
  process.env.ANDROID_SDK_ROOT,
  join(homedir(), "Library", "Android", "sdk"),
  join(homedir(), "Android", "Sdk"),
  process.env.LOCALAPPDATA ? join(process.env.LOCALAPPDATA, "Android", "Sdk") : undefined
].filter(Boolean);
const sdk = [...new Set(sdkCandidates)].find((candidate) => existsSync(candidate));

if (!sdk) {
  add("Android SDK", "Not found in environment or standard user locations", "BLOCKED");
} else {
  add("Android SDK", sdk, "FOUND");
  const platformsPath = join(sdk, "platforms");
  const platforms = existsSync(platformsPath)
    ? readdirSync(platformsPath).filter((entry) => /^android-\d+$/.test(entry)).sort()
    : [];
  add("Installed Android platforms", platforms.join(", ") || "None detected", platforms.some((entry) => Number(entry.slice(8)) >= 31) ? "PASS API 31+" : "BLOCKED: install API 31+");
  add("ADB", existsSync(join(sdk, "platform-tools", process.platform === "win32" ? "adb.exe" : "adb")) ? "Found" : "Not found", existsSync(join(sdk, "platform-tools", process.platform === "win32" ? "adb.exe" : "adb")) ? "FOUND" : "MISSING");
}

const studioCandidates = [
  "/Applications/Android Studio.app",
  "/opt/android-studio",
  process.env.ProgramFiles ? join(process.env.ProgramFiles, "Android", "Android Studio") : undefined
].filter(Boolean);
const studio = studioCandidates.find((candidate) => existsSync(candidate));
add("Android Studio", studio || "Not detected in common installation locations; verify manually", studio ? "FOUND" : "UNKNOWN");

console.log("Dainik Sahayak toolchain diagnostic (read-only)");
console.log("This report does not install tools, modify files, or prove a successful Android build.");
for (const item of report) console.log(`${item.state} | ${item.name}: ${item.value}`);

if (nodeMajor !== 24 || !sdk) {
  console.log("Readiness: BLOCKED — resolve required Node.js and Android SDK prerequisites.");
  process.exitCode = 1;
} else {
  console.log("Readiness: BASIC PREREQUISITES FOUND — still validate Android Studio, JDK, Gradle wrapper and clean build.");
}
