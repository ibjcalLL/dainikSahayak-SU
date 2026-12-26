# WP-08 — Prototype and Stable Release Complementary-File Register

**Project:** Dainik Sahayak | Daily Helper — Supreme Ultra  
**Updated:** 2026-12-26  
**Repository:** `ibjcalLL/dainikSahayak-SU`

## 1. Current delivery status

The web prototype build, native Android debug build, reproducible dependency lockfiles, and initial PostgreSQL-backed API foundation have all been generated. The Android native source and Gradle wrapper are committed. CI has verified web source/build, APK generation, API typecheck/build, PostgreSQL migration execution and API readiness.

This does **not** mean the Stable Release is complete. The backend is a foundation only; authentication, module business APIs, privacy/security controls, production operations and acceptance remain open.

## 2. Repository and governance support

| File | Purpose | Status |
|---|---|---|
| `.gitignore` | Ignore generated outputs, secrets and local state | Committed |
| `.editorconfig` | Consistent text formatting | Committed |
| `.gitattributes` | Line-ending and binary handling | Committed |
| `SECURITY.md` | Vulnerability reporting and security boundary | Committed |
| `SUPPORT.md` | Support and issue guidance | Committed |
| `CONTRIBUTING.md` | Contribution and phase guidance | Updated |
| `README.md`, `docs/README.md` | Project navigation | Updated |
| `.github/dependabot.yml` | Dependency update automation | Committed |
| `.github/CODEOWNERS` | Ownership routing | Committed |
| `.github/ISSUE_TEMPLATE/*`, `.github/PULL_REQUEST_TEMPLATE.md` | Issue and PR intake | Committed |

## 3. Web prototype and dependency files

| File | Purpose | Status |
|---|---|---|
| `apps/web/package.json` | Web app manifest and scripts | Committed |
| `apps/web/package-lock.json` | Reproducible web dependencies | Generated with Node 24/npm 11, clean-installed and committed |
| `apps/web/.npmrc` | Strict engine and lockfile policy | Committed |
| `apps/web/src/vite-env.d.ts` | Vite asset/client declarations | Committed |
| `apps/web/vite.config.ts` | Vite 8 build configuration | Corrected; CI build passed |
| `apps/web/capacitor.config.ts` | Capacitor app identity and web output | Committed |
| `apps/web/scripts/repository-conflict-audit.mjs` | Repository-wide text/source conflict scan | Expanded for SQL, env templates, Docker/Gradle and extensionless files |
| `apps/web/scripts/repository-conflict-audit-test.mjs` | Conflict-audit regression fixtures | Six fixture scenarios |
| `.github/workflows/verify-web.yml` | Source checks and production web build | Green CI evidence available |

## 4. Native Android project and build outputs

| File or artifact | Purpose | Status |
|---|---|---|
| `apps/web/android/` | Generated Capacitor Android project | Generated and committed |
| `apps/web/android/gradlew`, `gradlew.bat` | Gradle wrapper launchers | Committed |
| `apps/web/android/gradle/wrapper/gradle-wrapper.jar` | Wrapper runtime | Committed |
| `apps/web/android/gradle/wrapper/gradle-wrapper.properties` | Pinned Gradle distribution | Committed |
| `apps/web/android/settings.gradle`, `build.gradle`, `variables.gradle` | Android/Gradle project configuration | Committed |
| `apps/web/android/app/build.gradle` | Android app build configuration | Committed |
| `apps/web/android/app/src/main/AndroidManifest.xml` | Android application manifest | Committed |
| `docs/delivery/android-debug-apk-SHA256SUMS.txt` | APK checksum evidence | Generated and committed |
| `.github/workflows/android-debug-apk.yml` | Generate project, build unsigned debug APK, checksum and upload | Successful APK workflow evidence available |

**Verified Android baseline:** minSdk 31 (Android 12+), generated Gradle wrapper, Java 21 and Android SDK build environment. The debug APK is unsigned and for prototype testing only. Physical installation and acceptance on the Redmi 13C 5G remain pending.

## 5. Backend API and database foundation

| File | Purpose | Status |
|---|---|---|
| `apps/api/package.json`, `package-lock.json` | Node 24 API dependencies | Lockfile generated, clean install, build passed and committed |
| `apps/api/.npmrc`, `.env.example` | Strict npm policy and non-secret configuration template | Committed |
| `apps/api/tsconfig.json` | Strict TypeScript compilation | Committed |
| `apps/api/src/config.ts` | Environment validation | Implemented |
| `apps/api/src/database.ts` | PostgreSQL connection pool | Implemented |
| `apps/api/src/app.ts`, `server.ts` | Fastify API, health/readiness and metadata routes | Implemented |
| `apps/api/db/migrations/0001_core_foundation.sql` | Initial account, preference, consent, role, audit and offline receipt schema | Committed; PostgreSQL CI migration test passed |
| `apps/api/openapi.yaml` | Initial versioned API contract | Committed |
| `apps/api/DB_OPERATIONS.md` | Migration and database operations guidance | Committed |
| `apps/api/Dockerfile`, `.dockerignore` | Multi-stage, non-root API container | Committed; production image build passed in API CI run `51932088832` |
| `apps/api/compose.yaml` | Loopback-only local PostgreSQL/API stack | Committed; local development only |
| `apps/api/DEPLOYMENT_READINESS.md` | Production blockers and release gates | Committed |
| `.github/workflows/bootstrap-api-lockfile.yml` | Generate API lockfile under Node 24 | Successful |
| `.github/workflows/verify-api.yml` | Build, PostgreSQL migration/readiness and container verification | PostgreSQL migration/readiness run passed; container-build run pending verification |

The database migration includes core account references, language/accessibility preferences (English, Bengali, Hindi, Banglish and Hinglish), consent history, role assignments, minimised audit events and offline-sync receipts. It intentionally does not invent storage formats for all 102 service modules.

## 6. CI evidence

| Evidence | Result |
|---|---|
| Web source verification and production build — run `51930539511` | Passed |
| Web source verification including expanded conflict audit — run `51931894361` | Passed |
| Android debug APK, SHA-256 and artifact upload — run `51931522307` | Passed |
| API lockfile generation, clean install, typecheck and build — run `51931669369` | Passed |
| API PostgreSQL migration twice and live readiness smoke test — run `51931804637` | Passed |
| API production container build and PostgreSQL readiness — run `51932088832` | Passed |

APK checksum:
`1b4488db9d2217234fb67c4719c2bccc383aefe090956bdbe3ead0f90b3351ba`

The APK and checksum are also available in the [Android Actions artifact](https://github.com/ibjcalLL/dainikSahayak-SU/actions/runs/51931522307).

## 7. Stable Release work still required

The following are not complete and must not be represented as production-ready:

1. Identity provider selection, authentication, MFA policy, secure sessions and account recovery.
2. Enforced authorization middleware, resource ownership and administrative privilege controls.
3. Versioned business APIs and module-specific validation/data schemas for the 102 approved modules.
4. Per-module data classification, privacy notices, consent workflows, lawful basis, retention, deletion and export.
5. Encryption/key management, production secret manager, credential rotation and least-privilege database roles.
6. Offline data encryption, sync queue semantics, idempotency and module-specific conflict resolution.
7. Payments and other third-party integrations, with provider selection and explicit permission/security review.
8. Production hosting, network boundaries, TLS, deployment and rollback strategy.
9. Redacted observability, security monitoring, incident response and audit operations.
10. Encrypted backups, restore drills, disaster recovery, documented RPO/RTO.
11. Signed Android release configuration, signing-key custody, target-SDK/privacy declarations and distribution readiness.
12. Independent architecture, security, privacy, accessibility and QA reviews.
13. Browser compatibility and physical-device acceptance on the selected targets.

## 8. Release boundaries

- **Prototype:** synthetic data only; unsigned debug APK; no production authentication or production backend integration.
- **Stable Release:** not approved until the outstanding security, data, module, operational, legal, device/browser and owner-acceptance gates are satisfied.
- Never commit production secrets, signing keys, real personal data or fabricated build evidence.

### Latest repository-wide conflict-audit evidence

Web verification run `51932199125` completed successfully on the tree containing the API, SQL migration, Docker files, generated Android project and complementary documentation. The audit scanned **341 supported text/source/configuration files**, reported zero complete or unterminated merge-conflict blocks and zero byte-identical source/configuration files. All **6/6** conflict-audit regression fixtures passed, followed by TypeScript checks and production web build.
