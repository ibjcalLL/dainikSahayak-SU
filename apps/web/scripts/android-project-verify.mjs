import { existsSync, readFileSync } from "node:fs";
import { join } from "node:path";

const root = process.cwd();
const androidDir = join(root, "android");
const failures = [];
const notes = [];
const approvedApplicationId = "in.dainiksahayak.supremeultra";
const required = [
  "gradlew",
  "gradle/wrapper/gradle-wrapper.properties",
  "app/src/main/AndroidManifest.xml"
];

console.log("Dainik Sahayak generated Android project verification");
if (!existsSync(androidDir)) {
  console.error("FAIL android/ directory does not exist. Generate it with the pinned Capacitor CLI after web build validation.");
  process.exit(1);
}

for (const relative of required) {
  if (existsSync(join(androidDir, relative))) console.log(`PASS android/${relative}`);
  else failures.push(`Missing android/${relative}`);
}

const gradleFiles = [
  "app/build.gradle",
  "app/build.gradle.kts",
  "variables.gradle",
  "gradle.properties"
].map((file) => join(androidDir, file)).filter(existsSync);

const gradleText = gradleFiles.map((file) => readFileSync(file, "utf8")).join("\n");
const minSdkMatches = [
  ...gradleText.matchAll(/minSdk(?:Version)?\s*(?:=\s*)?(?:\(?\s*)(\d+)/g)
].map((match) => Number(match[1]));

if (minSdkMatches.length === 0) {
  failures.push("Could not identify a numeric minSdk declaration; inspect generated Gradle configuration manually.");
} else if (minSdkMatches.some((api) => api < 31)) {
  failures.push(`A minSdk declaration is below API 31: ${minSdkMatches.join(", ")}`);
} else {
  console.log(`PASS minSdk declarations meet API 31+: ${minSdkMatches.join(", ")}`);
}


const capacitorConfigPath = join(root, "capacitor.config.ts");
const appGradlePaths = [join(androidDir, "app/build.gradle"), join(androidDir, "app/build.gradle.kts")].filter(existsSync);
if (appGradlePaths.length > 1) failures.push("Multiple Android app Gradle build files exist; keep exactly one of build.gradle or build.gradle.kts.");
const appGradlePath = appGradlePaths[0];
if (existsSync(capacitorConfigPath) && appGradlePath) {
  const capacitorConfig = readFileSync(capacitorConfigPath, "utf8");
  const appGradle = readFileSync(appGradlePath, "utf8");
  const configuredAppId = capacitorConfig.match(/\bappId\s*:\s*["']([^"']+)["']/)?.[1];
  const gradleApplicationId = appGradle.match(/\bapplicationId\s*(?:=\s*)?["']([^"']+)["']/)?.[1];
  const gradleNamespace = appGradle.match(/\bnamespace\s*=\s*["']([^"']+)["']/)?.[1];
  if (!configuredAppId) failures.push("Could not identify appId in capacitor.config.ts.");
  if (configuredAppId && configuredAppId !== approvedApplicationId) {
    failures.push(`Capacitor appId (${configuredAppId}) does not match approved application ID (${approvedApplicationId}).`);
  }
  if (!gradleApplicationId) failures.push("Could not identify applicationId in android/app/build.gradle.");
  if (!gradleNamespace) failures.push("Could not identify namespace in android/app/build.gradle.");
  if (configuredAppId && gradleApplicationId && configuredAppId !== gradleApplicationId) {
    failures.push(`Capacitor appId (${configuredAppId}) does not match Android applicationId (${gradleApplicationId}).`);
  } else if (configuredAppId && gradleApplicationId) {
    console.log(`PASS application ID matches Capacitor config: ${configuredAppId}`);
  }
  if (configuredAppId && gradleNamespace && configuredAppId !== gradleNamespace) {
    failures.push(`Capacitor appId (${configuredAppId}) does not match Android namespace (${gradleNamespace}).`);
  } else if (configuredAppId && gradleNamespace) {
    console.log(`PASS Android namespace matches Capacitor appId: ${gradleNamespace}`);
  }
} else {
  failures.push("Cannot verify application identity: capacitor.config.ts or android/app/build.gradle is missing.");
}

const wrapperPath = join(androidDir, "gradle/wrapper/gradle-wrapper.properties");
if (existsSync(wrapperPath)) {
  const wrapperText = readFileSync(wrapperPath, "utf8");
  const distribution = wrapperText.match(/^distributionUrl=.*gradle-([^\/-]+)-(?:bin|all)\.zip/m);
  if (distribution) console.log(`Gradle wrapper distribution: ${distribution[1]}`);
  else failures.push("Gradle wrapper distributionUrl is missing or could not be parsed.");
}

const manifestPath = join(androidDir, "app/src/main/AndroidManifest.xml");
if (existsSync(manifestPath)) {
  const manifest = readFileSync(manifestPath, "utf8");
  const permissions = [...manifest.matchAll(/<uses-permission\s+android:name="([^"]+)"/g)].map((match) => match[1]);
  console.log(`Manifest permissions (${permissions.length}): ${permissions.length ? permissions.join(", ") : "none"}`);
  if (permissions.some((permission) => /REQUEST_INSTALL_PACKAGES|SYSTEM_ALERT_WINDOW|BIND_ACCESSIBILITY_SERVICE|MANAGE_EXTERNAL_STORAGE/.test(permission))) {
    failures.push("Review high-risk/special Android permission declarations before proceeding.");
  }
}

if (!existsSync(join(androidDir, "gradlew.bat"))) notes.push("Windows Gradle wrapper script is absent; confirm if Windows build support is required.");
for (const note of notes) console.warn(`NOTE ${note}`);
for (const failure of failures) console.error(`FAIL ${failure}`);

if (failures.length) {
  console.error(`Android project verification blocked: ${failures.length} issue(s).`);
  process.exitCode = 1;
} else {
  console.log("Structural checks passed. This is not a Gradle build, APK validation, security review or device test.");
}
