import assert from "node:assert/strict";
import { mkdtemp, mkdir, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { spawnSync } from "node:child_process";

const verifier = new URL("./android-project-verify.mjs", import.meta.url);
const appId = "in.dainiksahayak.supremeultra";

async function runCase(name, { configuredAppId = appId, applicationId = appId, namespace = appId, minSdk = 31, extraPermission = "", gradleKotlinDsl = false, additionalGradleFile = false, omitGradleFile = false } = {}, expectedStatus = 0, expectedOutput = "") {
  const root = await mkdtemp(join(tmpdir(), "dainik-android-verifier-"));
  try {
    await mkdir(join(root, "android", "gradle", "wrapper"), { recursive: true });
    await mkdir(join(root, "android", "app", "src", "main"), { recursive: true });
    await writeFile(join(root, "android", "gradlew"), "#!/bin/sh\n");
    await writeFile(join(root, "android", "gradle", "wrapper", "gradle-wrapper.properties"), "distributionUrl=https\\://services.gradle.org/distributions/gradle-9.8.2-bin.zip\n");
    const gradleFile = gradleKotlinDsl ? "build.gradle.kts" : "build.gradle";
    const applicationIdLine = gradleKotlinDsl ? `applicationId = "${applicationId}"` : `applicationId "${applicationId}"`;
    const gradleContent = `android {\n  namespace = "${namespace}"\n  defaultConfig {\n    ${applicationIdLine}\n    minSdk = ${minSdk}\n  }\n}\n`;
    if (!omitGradleFile) await writeFile(join(root, "android", "app", gradleFile), gradleContent);
    if (additionalGradleFile) await writeFile(join(root, "android", "app", gradleKotlinDsl ? "build.gradle" : "build.gradle.kts"), gradleContent);
    await writeFile(join(root, "android", "app", "src", "main", "AndroidManifest.xml"), `<manifest xmlns:android="http://schemas.android.com/apk/res/android">\n${extraPermission}\n</manifest>\n`);
    await writeFile(join(root, "capacitor.config.ts"), `const config = { appId: "${configuredAppId}" };\nexport default config;\n`);

    const result = spawnSync(process.execPath, [verifier.pathname], { cwd: root, encoding: "utf8" });
    assert.equal(result.status, expectedStatus, `${name}: unexpected exit status\n${result.stdout}\n${result.stderr}`);
    if (expectedOutput) assert.match(result.stderr + result.stdout, new RegExp(expectedOutput));
  } finally {
    await rm(root, { recursive: true, force: true });
  }
}

await runCase("matching application identity");
await runCase("matching Kotlin DSL application identity", { gradleKotlinDsl: true });
await runCase("Kotlin DSL minimum SDK below API 31", { gradleKotlinDsl: true, minSdk: 30 }, 1, "below API 31");
await runCase("ambiguous dual Gradle build files", { additionalGradleFile: true }, 1, "Multiple Android app Gradle build files");
await runCase("missing app Gradle build file", { omitGradleFile: true }, 1, "Cannot verify application identity");
await runCase("matching but unapproved application identity", { configuredAppId: "in.example.unapproved", applicationId: "in.example.unapproved", namespace: "in.example.unapproved" }, 1, "does not match approved application ID");
await runCase("Capacitor app ID drift", { configuredAppId: "in.example.wrong" }, 1, "does not match Android applicationId");
await runCase("application ID drift", { applicationId: "in.example.wrong" }, 1, "does not match Android applicationId");
await runCase("namespace drift", { namespace: "in.example.wrong" }, 1, "does not match Android namespace");
await runCase("missing namespace", { namespace: "" }, 1, "Could not identify namespace");
await runCase("unsupported minimum SDK", { minSdk: 30 }, 1, "below API 31");
await runCase("high-risk permission", { extraPermission: '<uses-permission android:name="android.permission.MANAGE_EXTERNAL_STORAGE" />' }, 1, "high-risk");

console.log("PASS: Android project verifier integration fixtures (12/12), including Groovy and Kotlin DSL, ambiguous or missing Gradle files, and identity drift, missing declarations, SDK floor and high-risk permission.");
