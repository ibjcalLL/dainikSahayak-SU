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
add("npm", npm.output, npm.ok ? "FOUND" : "MISSING");

const java = probe("java", ["-version"]);
add("Java/JDK", java.output, java.ok ? "FOUND: confirm compatibility with generated Gradle project" : "MISSING");

const gradle = probe("gradle");
add("System Gradle", gradle.output, gradle.ok ? "FOUND: generated wrapper remains authoritative" : "NOT INSTALLED: wrapper preferred");

const sdkCandidates = [
  process.env.ANDROID_HOME,
  process.env.ANDROID_SDK_ROOT,
  join(homedir(), "Library", "Android", "sdk"),
  join(homedir(), "Android", "Sdk"),
  join(homedir(), "AppData", "Local", "Android", "Sdk"),
  "/opt/android-sdk",
  "/usr/lib/android-sdk",
  "/usr/local/android-sdk",
  process.env.LOCALAPPDATA ? join(process.env.LOCALAPPDATA, "Android", "Sdk") : undefined,
  process.env.ProgramFiles ? join(process.env.ProgramFiles, "Android", "Sdk") : undefined
].filter(Boolean);
const uniqueSdkCandidates = [...new Set(sdkCandidates)];
const sdkMarkers = ["platforms", "platform-tools", "cmdline-tools", "build-tools"];
const sdk = uniqueSdkCandidates.find((candidate) =>
  existsSync(candidate) && sdkMarkers.some((marker) => existsSync(join(candidate, marker)))
) ?? uniqueSdkCandidates.find((candidate) => existsSync(candidate));

if (!sdk) {
  add("Android SDK", "Not found in environment or common user locations", "BLOCKED");
} else {
  add("Android SDK", sdk, "FOUND");
  const platformsPath = join(sdk, "platforms");
  const platforms = existsSync(platformsPath)
    ? readdirSync(platformsPath).filter((entry) => /^android-\d+$/.test(entry)).map((entry) => Number(entry.slice(8))).sort((a, b) => a - b)
    : [];
  add("Installed Android platforms", platforms.join(", ") || "None detected", platforms.some((api) => api >= 31) ? "PASS API 31+" : "BLOCKED: install API 31+");

  const adbPath = join(sdk, "platform-tools", process.platform === "win32" ? "adb.exe" : "adb");
  add("ADB", existsSync(adbPath) ? adbPath : "Not found", existsSync(adbPath) ? "FOUND" : "MISSING");

  const buildToolsPath = join(sdk, "build-tools");
  const buildTools = existsSync(buildToolsPath) ? readdirSync(buildToolsPath) : [];
  add("Android Build-Tools", buildTools.join(", ") || "Not detected", buildTools.length ? "FOUND" : "MISSING");

  const cmdlinePath = join(sdk, "cmdline-tools");
  const sdkManagerNames = process.platform === "win32" ? ["sdkmanager.bat", "sdkmanager.exe"] : ["sdkmanager"];
  const sdkManagerCandidates = existsSync(cmdlinePath)
    ? readdirSync(cmdlinePath, { withFileTypes: true })
        .filter((entry) => entry.isDirectory())
        .flatMap((entry) => sdkManagerNames.map((name) => join(cmdlinePath, entry.name, "bin", name)))
    : [];
  const sdkManager = sdkManagerCandidates.find((candidate) => existsSync(candidate));
  add("Android SDK Command-line Tools", sdkManager || "sdkmanager executable not found", sdkManager ? "FOUND" : "MISSING");
}

const studioCandidates = [
  "/Applications/Android Studio.app",
  "/opt/android-studio",
  join(homedir(), "android-studio"),
  join(homedir(), "Applications", "Android Studio.app"),
  process.env.ProgramFiles ? join(process.env.ProgramFiles, "Android", "Android Studio") : undefined,
  process.env.LOCALAPPDATA ? join(process.env.LOCALAPPDATA, "Programs", "Android Studio") : undefined
].filter(Boolean);
const studio = studioCandidates.find((candidate) => existsSync(candidate));
add("Android Studio", studio || "Not detected in common locations; verify manually", studio ? "FOUND" : "UNKNOWN");

add("package-lock.json", existsSync(join(process.cwd(), "package-lock.json")) ? "Present" : "Not yet generated", existsSync(join(process.cwd(), "package-lock.json")) ? "FOUND" : "PENDING");
add("Web build output (dist)", existsSync(join(process.cwd(), "dist")) ? "Present" : "Not yet generated", existsSync(join(process.cwd(), "dist")) ? "FOUND" : "PENDING");
add("Generated Android project", existsSync(join(process.cwd(), "android")) ? "Present" : "Not yet generated", existsSync(join(process.cwd(), "android")) ? "FOUND" : "PENDING");

console.log("Dainik Sahayak toolchain diagnostic (read-only)");
console.log("This report does not install tools, modify files, or prove a successful Android build.");
for (const item of report) console.log(`${item.state} | ${item.name}: ${item.value}`);

const apiReady = report.some((item) => item.name === "Installed Android platforms" && item.state === "PASS API 31+");
if (nodeMajor !== 24 || !sdk || !apiReady) {
  console.log("Readiness: BLOCKED — resolve Node.js 24.x and Android SDK API 31+ prerequisites.");
  process.exitCode = 1;
} else {
  console.log("Readiness: BASIC PREREQUISITES FOUND — next verify Android Studio, JDK, generated Gradle wrapper and a clean debug build.");
}
