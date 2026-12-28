import { existsSync, readdirSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";

const failures = [];
const warnings = [];
const nodeMajor = Number(process.versions.node.split(".")[0]);

console.log("Dainik Sahayak Android build preflight");
console.log(`Node.js: ${process.versions.node}`);
if (nodeMajor !== 24) failures.push("Node.js 24.x is required by this repository pinned engine policy and Capacitor 9 baseline.");
else console.log("PASS Node.js major version");

const candidates = [
  process.env.ANDROID_HOME,
  process.env.ANDROID_SDK_ROOT,
  join(homedir(), "Library", "Android", "sdk"),
  join(homedir(), "Android", "Sdk"),
  "/opt/android-sdk",
  "/usr/lib/android-sdk",
  "/usr/local/android-sdk",
  process.env.LOCALAPPDATA ? join(process.env.LOCALAPPDATA, "Android", "Sdk") : undefined,
  process.env.ProgramFiles ? join(process.env.ProgramFiles, "Android", "Sdk") : undefined
].filter(Boolean);
const uniqueCandidates = [...new Set(candidates)];
// Prefer a directory that has recognizable SDK contents so a stale/empty
// environment-variable path cannot hide a valid SDK in a later candidate.
const sdkMarkers = ["platforms", "platform-tools", "cmdline-tools", "build-tools"];
const sdk = uniqueCandidates.find((path) =>
  existsSync(path) && sdkMarkers.some((marker) => existsSync(join(path, marker)))
) ?? uniqueCandidates.find((path) => existsSync(path));

if (!sdk) {
  failures.push("Android SDK not found. Install it with Android Studio and set ANDROID_HOME or ANDROID_SDK_ROOT.");
} else {
  console.log(`Android SDK: ${sdk}`);
  const platformsDir = join(sdk, "platforms");
  const installedPlatforms = existsSync(platformsDir)
    ? readdirSync(platformsDir).filter((name) => /^android-\d+$/.test(name)).map((name) => Number(name.slice(8))).sort((a, b) => a - b)
    : [];
  if (installedPlatforms.some((api) => api >= 31)) {
    console.log(`PASS Android SDK platform API ${installedPlatforms.filter((api) => api >= 31).join(", ")} installed`);
  } else {
    failures.push("Android SDK Platform API 31 or newer is not installed.");
  }

  const adb = join(sdk, "platform-tools", process.platform === "win32" ? "adb.exe" : "adb");
  if (existsSync(adb)) console.log("PASS Android platform-tools (adb) found");
  else warnings.push("Android platform-tools/adb not found; install Android SDK Platform-Tools.");

  const buildToolsDir = join(sdk, "build-tools");
  if (existsSync(buildToolsDir) && readdirSync(buildToolsDir).length > 0) console.log("PASS Android SDK Build-Tools directory found");
  else warnings.push("No Android SDK Build-Tools version found; install the version required by the generated Gradle project.");

  const commandLineToolsDir = join(sdk, "cmdline-tools");
  const sdkManagerNames = process.platform === "win32" ? ["sdkmanager.bat", "sdkmanager.exe"] : ["sdkmanager"];
  const sdkManagerCandidates = existsSync(commandLineToolsDir)
    ? readdirSync(commandLineToolsDir, { withFileTypes: true })
        .filter((entry) => entry.isDirectory())
        .flatMap((entry) => sdkManagerNames.map((name) => join(commandLineToolsDir, entry.name, "bin", name)))
    : [];
  const sdkManager = sdkManagerCandidates.find((candidate) => existsSync(candidate));
  if (sdkManager) console.log(`PASS Android SDK Command-line Tools executable found: ${sdkManager}`);
  else warnings.push("Android SDK Command-line Tools sdkmanager executable not found; install Command-line Tools (latest) with Android Studio SDK Manager.");
}

const javaHome = process.env.JAVA_HOME;
if (javaHome) console.log(`JAVA_HOME: ${javaHome} (verify this JDK against the generated AGP/Gradle project)`);
else warnings.push("JAVA_HOME is unset. Android Studio can provide its bundled JDK; verify the actual Gradle JDK before building.");

for (const warning of warnings) console.warn(`WARN ${warning}`);
for (const failure of failures) console.error(`FAIL ${failure}`);

if (failures.length) {
  console.error(`Preflight blocked: ${failures.length} required prerequisite(s) missing.`);
  process.exitCode = 1;
} else {
  console.log("Preflight prerequisites passed. This does not prove that Gradle builds or the APK works.");
}
