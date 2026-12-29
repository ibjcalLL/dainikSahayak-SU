import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
const manifest=readFileSync(fileURLToPath(new URL("../android/app/src/main/AndroidManifest.xml",import.meta.url)),"utf8");
const variables=readFileSync(fileURLToPath(new URL("../android/variables.gradle",import.meta.url)),"utf8");
const permissions=[...manifest.matchAll(/<uses-permission\s+android:name="([^"]+)"/gu)].map(match=>match[1]).sort();
assert.deepEqual(permissions,["android.permission.INTERNET","android.permission.RECORD_AUDIO"]);
for(const permission of ["CAMERA","READ_MEDIA_IMAGES","READ_EXTERNAL_STORAGE","ACCESS_FINE_LOCATION","ACCESS_COARSE_LOCATION","ACCESS_BACKGROUND_LOCATION","READ_CONTACTS","WRITE_CONTACTS","READ_SMS","SEND_SMS","READ_PHONE_STATE","MANAGE_EXTERNAL_STORAGE","SYSTEM_ALERT_WINDOW"]){
 assert.ok(!permissions.some(value=>value.endsWith(permission)),permission+" must not be declared without a reviewed feature requirement");
}
assert.match(variables,/minSdkVersion\s*=\s*31\b/);
assert.match(variables,/compileSdkVersion\s*=\s*36\b/);
assert.match(variables,/targetSdkVersion\s*=\s*36\b/);
assert.match(manifest,/android:allowBackup="false"/, "Android app data backup remains disabled until encrypted backup/restore is designed and accepted");
assert.doesNotMatch(manifest,/usesCleartextTraffic\s*=\s*"true"/);
assert.doesNotMatch(manifest,/android:name="[^"]*(?:Microphone|AudioCapture|AlwaysOn)[^"]*Service"/i);
console.log("SR-08 Android 12+ least-privilege manifest baseline: passed");
