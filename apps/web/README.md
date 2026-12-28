# Dainik Sahayak Supreme Ultra — Daily Helper (Prototype Web Client)

**Owner and Developer:** Dr. Patitpaban Pal.

**English app name:** Daily Helper.

This directory contains the first lightweight, synthetic-data-only prototype shell for the Stable Version direction.

## Current functionality

- Responsive dashboard shell with a small task demonstration.
- English, Bengali, Banglish, Hindi and Hinglish display selection.
- Browser online/offline indicator.
- Accessible labels, keyboard-visible focus and touch-friendly controls.
- No authentication, backend calls, production data, external analytics or privileged device permissions.
- Dashboard task data is stored locally in browser IndexedDB in the current prototype; this is device/browser-local persistence, not encrypted account storage or server synchronisation.

## Candidate toolchain

- Node.js 24.x
- React / React DOM 19.3.1
- Vite 8.4.5 and @vitejs/plugin-react 6.4.0
- TypeScript 7.1.2
- Capacitor core / CLI / Android 9.2.1

Versions are pinned as a first implementation candidate, not yet proven as an integrated clean-checkout build. Bootstrap the lockfile once with `npm install` on Node.js 24.x, review and commit `package-lock.json`, then use `npm ci` for subsequent reproducible clean installs. Do not hand-author the lockfile. The deprecated `bundledWebRuntime` option is intentionally omitted because Capacitor removed it before v9.

## Local commands

First confirm Node.js 24.x and inspect the host prerequisites. From this directory:

```bash
node --version
npm --version
npm run android:diagnose
npm run android:preflight
```

Proceed only when the required Node.js and Android SDK checks pass. Then bootstrap the lockfile once:

```bash
npm install
```

Review and commit the generated `package-lock.json`. On every subsequent clean checkout, use `npm ci` instead of `npm install`, then run the source gates:

```bash
npm ci
npm run verify:source
npm run build
```

After the web build succeeds, generate the native Android project once, then synchronize it:

```bash
npx cap add android
npx cap sync android
npm run android:preflight
npm run android:verify-project
```

If `android/` already exists, do not run `cap add android` again; use `npx cap sync android`. Inspect generated Gradle/JDK/AGP configuration before attempting the local debug build. The commands above are instructions, not evidence that any step has passed.

Capacitor 9 requires Node.js 24+ and Android Studio 2026.1.4 or newer; its documented platform floor is Android API 26, while this project deliberately targets API 31 (Android 12) or higher. Run `npm run android:diagnose` for a read-only summary of Node, npm, Java, Gradle, Android Studio and SDK detection. Then run `npm run android:preflight` to enforce the required Node and local Android SDK prerequisites. After platform generation, run `npm run android:verify-project`, verify the generated minSdk is 31 or higher, inspect the manifest and Gradle files, and build a debug APK using the generated Gradle wrapper. The verifier is a structural gate only; it does not replace a Gradle build or device test. Do not guess or manually fabricate the wrapper/AGP/JDK/SDK tuple.

## Client-side secret check

Run both commands before committing frontend changes:

```bash
npm run test:client-secret-scan
npm run security:client-scan
```

The isolated fixture suite exercises clean input plus representative private-key, GitHub, AWS, credential-assignment, JWT-like, bearer-token and Slack-token patterns, including nested `public/` assets and all root-level `.env*` files, including mode-specific variants such as `.env.production.local` and `.env.test`. The scanner inspects supported source/configuration extensions under `src/` and `public/`, plus selected root configuration and environment files. It does not inspect every repository path, binary files, Git history, dependencies, generated bundles or remote secret stores; patterns can also miss unknown credential formats or produce false positives. Treat it as a narrow pre-commit guard only, not a complete secret scanner. Keep repository-level secret scanning enabled and require independent security review.

## Build status

The source scaffold and Capacitor Android project are committed. The repository CI has produced unsigned debug APK artifacts after source verification, web build, Capacitor sync and Gradle packaging. These CI artifacts do not establish physical-device acceptance on Redmi 13C 5G, browser-family acceptance, signed release packaging or production readiness. Continue to use the current CI workflow as build evidence only; do not describe its debug APK as a Stable Release.

## Admin control panel — inactive prototype placeholder

The dashboard includes a visible, disabled Admin User Control Panel placeholder for the owner-designated admin identity:
- Admin username: `P3@allRounder`
- Planned OTP contact: owner-designated address, to be configured only in the secure backend at activation (not embedded in this client or repository)
- State: inactive; no admin privileges; no login or OTP operation is available.

The supplied password and OTP email address are intentionally not stored in source code, repository files, frontend build variables or the APK. Before activation, implement server-side authentication, salted password hashing with a modern password-hashing algorithm, short-lived OTP challenges with rate limits and replay protection, recovery controls, session revocation, audit events, least-privilege RBAC and independent security review. Keep secrets in an approved secret manager; never commit credentials. Activation requires explicit App Owner approval after security/QA acceptance. This placeholder is not a functioning admin account.

## Native Android and backend boundaries

The generated Capacitor Android project and Gradle wrapper are tracked in `android/`. The current CI pipeline creates an unsigned debug APK and records its SHA-256 checksum; physical-device acceptance is still required.

The API is maintained separately in [`apps/api/`](../api/README.md). The web prototype continues to use synthetic demo data and does not yet authenticate against the API or persist its task data in PostgreSQL. Do not treat the backend foundation as an integrated production service.

The separate API foundation currently recognises the app locale codes `en`, `bn`, `hi`, `banglish` and `hinglish` in its initial preference schema. This does not yet mean the web prototype is connected to persistent account preferences.

The separate server-side API follows the approved FastAPI + PostgreSQL architecture (Python 3.12), with a database-backed read-only registry for `mod_01`–`mod_102`. Business routes and persistent user-data integration are not yet implemented in the web prototype.

The backend scaffold now has hash-pinned Python requirements, production configuration guards, PostgreSQL migrations for core account/privacy foundations and the 102-ID module registry, plus CI migration/API smoke checks. These foundations are not a substitute for the still-pending module business APIs, authentication and production privacy/security controls.
