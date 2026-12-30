# Android build and artifact procedure

## Verified repository toolchain baseline

The committed native project under `apps/web/android/` is a Capacitor 9.2.1 Android application. The current repository and CI configuration specify:

- Minimum supported Android version: API 31 (Android 12).
- Compile SDK 36 and target SDK 36.
- Android Build Tools 36.0.0.
- Node.js 24.x (the package engine is `>=24 <25`).
- Capacitor Core, Android and CLI 9.2.1.
- JDK 21 in GitHub Actions.
- Gradle wrapper 9.8.2 and Android Gradle Plugin 9.4.1.
- Android application ID and namespace: `in.dainiksahayak.supremeultra` (must match `appId` in `capacitor.config.ts`).

The app manifest declares `android.permission.INTERNET` and `android.permission.RECORD_AUDIO` for the native speech-recognition workflow. Microphone access must still be requested at runtime; denial must leave non-voice workflows usable. Camera, location, contacts, notifications and other privileged permissions are not declared by this native manifest; add them only with a reviewed user journey, runtime-consent handling and platform tests. The Google Services Gradle plugin is conditional on a local `google-services.json`; that provider configuration is not part of the committed baseline and push delivery is not thereby enabled.

## Bootstrap and verification gates

1. Install Node.js 24.x, Android Studio, Android SDK Platform API 31 or newer, Platform-Tools, Build-Tools 36.0.0 and Command-line Tools.
2. Run `npm run android:diagnose` and `npm run android:preflight`.
3. Run `npm ci`, `npm run verify:source` and `npm run build` from `apps/web/`.
4. The native `android/` project is already committed. Use `npx cap sync android`; run `npx cap add android` only when creating a fresh project with no native directory.
5. Review Gradle/plugin/wrapper versions, SDK levels, application ID, namespace, manifest permissions and network security configuration after Capacitor changes. The project verifier now fails if the Capacitor `appId`, Gradle `applicationId` and Gradle `namespace` diverge.
6. Run `npm run android:verify-project`.
7. Build with the committed wrapper: `cd android && ./gradlew --no-daemon assembleDebug`.
8. Verify the APK exists and record its SHA-256 checksum.

## CI behaviour

The Android Actions workflow installs Node 24, Java 21, Android platform API 36 and Build Tools 36.0.0; runs source verification and the web build; synchronises the committed Capacitor project; enforces minSdk 31; verifies the generated native project; builds an unsigned debug APK; and uploads the APK and checksum as a short-lived CI artifact.

A successful CI build proves only that the configured build pipeline produced the debug artifact. It does not prove physical-device compatibility, accessibility, offline reliability, backend integration, production security or release acceptance.

## Android 12+ physical-device testing requirement

Android 12 (API 31) is the minimum supported OS for physical testing. Devices running Android 11/API 30 or lower are outside the supported test and installation baseline. Test on real devices running API 31 or newer; include at least one Android 12/API 31 device and, where available, representative newer Android versions and device manufacturers. Do not treat an emulator-only run or a successful APK build as physical-device acceptance.

Before installation, record the device manufacturer/model, Android version, API level, build fingerprint, APK filename, source commit and APK SHA-256. Confirm the device reports API 31 or higher with `adb shell getprop ro.build.version.sdk`. Install the exact CI-produced APK and record install/first-launch results. Run module navigation and preview flows, network-offline/online transitions, keyboard and screen-size checks, locale rendering, microphone permission grant/deny/regrant behaviour, background/foreground recovery and crash/relaunch checks. Record each result, defect and evidence link against the exact APK checksum. Never use real payment credentials, production personal data or unapproved provider accounts during this physical test.

Example install commands (after downloading the verified CI artifact):

```bash
adb devices
adb shell getprop ro.build.version.sdk
adb install -r app-debug.apk
adb shell monkey -p in.dainiksahayak.supremeultra 1
```

A device below API 31 must be marked unsupported, not counted as a failed supported-device test. An API 31+ device test is still pending until a human tester records the actual hardware run and evidence; the CI workflow does not execute physical-device tests.

## Release boundary

The current workflow builds an unsigned debug APK. It does not configure or verify a signed Stable Release package, production signing-key custody, Play distribution, production backend secrets, real-user data handling or production integrations. Physical-device acceptance (including Redmi 13C 5G, if retained as the target device) remains outstanding and must be recorded with device/OS details, install and upgrade results, permission-denial/regrant behaviour, voice-service availability, offline/online transitions, multilingual rendering, navigation, crash recovery and APK checksum. CI success is not a substitute for this evidence. Device availability and test execution are external prerequisites.
