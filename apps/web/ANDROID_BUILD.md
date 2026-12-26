# Android build and artifact procedure

The Android debug CI workflow successfully generated the Capacitor project, generated/used the Gradle wrapper, built an unsigned debug APK, generated its SHA-256 checksum and uploaded the artifact (run 51931041423). The workflow is being upgraded to persist the generated native project and checksum into the repository; check the repository tree for those committed outputs before treating them as source-controlled.

## Supported baseline

- Android 12 / API 31 minimum target policy.
- Physical acceptance device: Redmi 13C 5G.
- Capacitor 9 toolchain; CI has successfully executed the generated Android Gradle project with Java 21 and Android API 36/build-tools 36.0.0. Keep generated wrapper/AGP versions together when reviewing upgrades.
- Node.js 24.x, as required by this repository's package engine policy.

## Bootstrap gates

1. Install and select Node.js 24.x.
2. Install Android Studio and SDK Platform API 31 or newer, Platform-Tools, Build-Tools and Command-line Tools.
3. Run `npm run android:diagnose` and `npm run android:preflight`.
4. Run `npm install` once to generate `package-lock.json`; review it and commit it. Never hand-author a lockfile.
5. On a clean checkout, run `npm ci`, `npm run verify:source` and `npm run build`.
6. Generate the native project using `npx cap add android` only if `android/` does not exist. Otherwise run `npx cap sync android`.
7. Review generated Gradle files, wrapper distribution, Android Gradle Plugin, JDK compatibility, SDK levels, manifest permissions, application ID and network security configuration.
8. Confirm the generated minimum SDK is at least API 31 and run `npm run android:verify-project`.
9. Build using the generated wrapper: `cd android && ./gradlew --no-daemon assembleDebug`.
10. Verify the APK exists, record SHA-256, install on the Redmi 13C 5G, and complete the approved device test matrix.

## CI activation

The Android Actions workflow requires the committed package lockfile, generates or synchronizes the Capacitor project, enforces minSdk 31, verifies the generated project, builds an unsigned debug APK, and records a checksum. A successful CI build is not a substitute for Redmi 13C 5G installation and device acceptance.

## Release boundary

This workflow creates an unsigned debug APK for prototype testing. It is not a signed Stable Release package. Production signing, Play distribution, backend secrets, real user data, privileged permissions and production integrations remain separately gated by owner approval, security review and release acceptance.
