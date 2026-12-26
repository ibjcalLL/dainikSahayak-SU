# Android build and artifact procedure

This file documents the intended local build sequence. It does not mean the native Android project or APK has already been generated.

## Supported baseline

- Android 12 / API 31 minimum target policy.
- Physical acceptance device: Redmi 13C 5G.
- Capacitor 9 candidate toolchain; confirm the exact Android Studio, Android Gradle Plugin, Gradle wrapper and JDK compatibility from the generated project before pinning CI.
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

The Android Actions workflow intentionally checks for both the reviewed package lockfile and generated Gradle wrapper. Do not remove those guards. After a successful clean-checkout local debug build, commit the reviewed native project/wrapper and run the workflow manually. Confirm the workflow uses the same validated JDK/Gradle/AGP tuple.

## Release boundary

This workflow creates an unsigned debug APK for prototype testing. It is not a signed Stable Release package. Production signing, Play distribution, backend secrets, real user data, privileged permissions and production integrations remain separately gated by owner approval, security review and release acceptance.
