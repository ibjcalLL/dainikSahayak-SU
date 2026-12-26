# WP-08 — Prototype and Stable Release Complementary File Register

**Project:** Dainik Sahayak | Daily Helper — Supreme Ultra  
**Date:** 2026-12-26  
**Purpose:** Track repository support files required for a maintainable prototype and the additional files required before a production Stable Release.

## 1. Added in this work package

| File | Purpose | Status |
|---|---|---|
| `.gitignore` | Repository-wide exclusions for dependencies, builds, local Android state, environments, secrets and temporary files | Added |
| `.editorconfig` | Consistent text encoding, line endings, indentation and whitespace | Added |
| `.gitattributes` | Text line-ending normalization and binary asset handling | Added |
| `SECURITY.md` | Private vulnerability reporting guidance and current security boundaries | Added |
| `SUPPORT.md` | Bug/build/documentation issue guidance and prototype limitations | Added |

The existing app-level `apps/web/.gitignore` and `apps/web/.npmrc` were inspected and retained. The npm configuration already enables strict engine checks, lockfile generation, exact saves, audit and disables funding output.

## 2. Prototype build foundation — remaining

| File or artifact | Purpose | Current state / action |
|---|---|---|
| `apps/web/package.json` | App manifest, pinned direct dependencies and scripts | Exists; `esbuild` explicitly declared for Vite 8 transpilation |
| `apps/web/package-lock.json` | Reproducible dependency graph for `npm ci` | Generated with Node.js 24/npm 11, metadata-validated, clean-installed with `npm ci`, committed to main; latest bootstrap workflow also runs source checks and production build |
| `apps/web/tsconfig.json` | Strict TypeScript configuration | Exists |
| `apps/web/vite.config.ts` | Web build configuration | Exists |
| `apps/web/capacitor.config.ts` | Native wrapper app identity and web output directory | Exists |
| `apps/web/index.html` | Web entry document | Exists |
| `apps/web/src/main.tsx`, `App.tsx`, `styles.css` | Prototype client entry, UI and styles | Exists; runtime/build verification pending |
| `apps/web/scripts/*` | Source, security, Android preflight and project structural checks | Exists; run under supported Node.js 24 |
| `apps/web/android/` and Gradle wrapper | Generated native Android project and pinned wrapper | Successfully generated and built in CI run `51931041423`; follow-up workflow now persists generated source and wrapper to main |
| `.github/workflows/verify-web.yml` | CI source verification and web production build | Exists and has executed; currently uses temporary `npm install` fallback until reviewed lockfile is committed, then must switch to `npm ci` |
| `.github/workflows/android-debug-apk.yml` | Debug-only Android build artifact | Successfully built and uploaded unsigned debug APK in run `51931041423`; follow-up adds native-project and checksum persistence |

## 3. Stable Release foundations — required before production

These are not safe to fabricate before the architecture and providers are selected. Each requires an approved design, implementation and tests.

| Required artifact | Purpose | Gate |
|---|---|---|
| Backend service manifest and lockfile | Reproducible server dependencies | Backend stack decision and clean install |
| Backend configuration example | Document non-secret runtime settings | API/configuration contract approved; no credentials |
| API schemas / OpenAPI document | Versioned request, response and error contracts | API ownership, auth, validation and compatibility rules approved |
| Database schema and migrations | Durable data model, constraints and migration history | Data classification, ownership, retention and backup reviewed |
| Authentication/session and RBAC implementation | Account security, role enforcement and revocation | Threat model, identity provider/credential design and independent security review |
| Consent, privacy and retention artefacts | Lawful, transparent collection and lifecycle controls | Jurisdictional legal/privacy review |
| Secret-manager configuration | Runtime secret injection and rotation | Hosting/provider selected; no secrets in repository |
| Offline storage and sync implementation | Encrypted local persistence, queues, idempotency and conflict recovery | Per-module offline contracts and security review |
| Observability and audit configuration | Redacted logs, metrics, alerts and privileged-action audit | Data minimisation and operations policy approved |
| Backup/restore and disaster-recovery runbooks | Recovery and continuity | RPO/RTO, provider and restore tests approved |
| CI security and supply-chain workflows | Dependency, secret, static and artifact checks | Lockfiles, toolchain and policy baselines established |
| Android release configuration | App signing, target SDK, permissions, privacy declarations and release variants | Release identity, key custody, privacy review and owner approval |
| Browser compatibility test configuration | Chrome, Safari, Firefox and Edge test coverage | Supported versions and test environment selected |
| Device QA evidence | Redmi 13C 5G Android 12+ and representative Android versions | Physical-device test execution |
| Release notes, versioning and rollback plan | Controlled deployment and recovery | Release manager and deployment model approved |
| Legal notices, terms and privacy policy | User-facing legal disclosures | Qualified legal review and operating jurisdiction confirmed |

## 4. Deliberately not created

- **Package lockfile:** cannot be truthfully generated without a supported Node.js 24 dependency-resolution run.
- **Gradle wrapper / native Android files:** must be generated by the selected Capacitor toolchain and verified; hand-authored wrapper files would be unsafe.
- **APK workflow:** blocked until local debug build evidence passes.
- **Release signing keys, keystores, passwords, OTP contact or production credentials:** must never be committed; configure only through approved secure systems.
- **Backend, database, auth, provider and legal files:** no production provider or final deployment architecture is yet approved.
- **LICENSE:** no licence choice or copyright grant has been supplied; do not invent one.
- **PWA manifest/service worker:** not required for the current Capacitor Android prototype; add only if a separately scoped installable web/PWA target is approved.

## 5. Acceptance sequence

1. Install/use Node.js 24.x and record toolchain evidence.
2. Run `npm install` once to generate `apps/web/package-lock.json`; review and commit it.
3. Prove clean-checkout `npm ci`, audit tests, `npm run verify:source` and `npm run build`.
4. Generate Android using Capacitor; verify manifest, minSdk 31+, Gradle wrapper, AGP/JDK compatibility and SDK requirements.
5. Build and inspect a local debug APK; test on Redmi 13C 5G and selected browsers.
6. Add CI workflows using the committed lockfile; add the debug APK workflow only after local build evidence.
7. Complete backend, data, security, privacy, accessibility, domain and legal implementation/reviews before production Stable Release approval.

**Decision:** Five repository-level support files were added. The lockfile, generated Android project and workflows remain gated by actual toolchain evidence. Stable Release implementation artefacts remain explicitly planned, not falsely represented as complete.

## 6. CI workflow bootstrap — 2026-12-26

Two GitHub Actions workflow files were added:

- `.github/workflows/verify-web.yml`: runs on main pushes affecting web/source workflow paths, pull requests, and manual dispatch. Uses Node.js 24, installs dependencies, runs `npm run verify:source`, runs the production Vite build, and uploads the web dist artifact. Until the reviewed lockfile exists it temporarily uses `npm install --no-audit --no-fund`; after lockfile commit, change this to mandatory `npm ci` and enable npm caching.
- `.github/workflows/android-debug-apk.yml`: manual dispatch only while the native project is being bootstrapped. It fails fast unless the reviewed package lockfile and generated Android Gradle wrapper are committed; then it runs npm ci, source checks, web build, Capacitor sync, project verification, Gradle assembleDebug and SHA-256 artifact upload. It is not yet runnable successfully because the required lockfile and Android project are absent.

Also added root `.env.example` and `apps/web/.env.example`; both explicitly prohibit storing secrets and explain that `VITE_*` values are public.

**Workflow files exist and are committed; no GitHub Actions run has yet been observed or claimed successful.**

## 7. Additional repository completion files — 2026-12-26

Created and committed:
- `.github/dependabot.yml` — weekly npm and GitHub Actions dependency update proposals.
- `.github/CODEOWNERS` — repository-owner review routing for workflows, package/toolchain, security documentation.
- `.github/PULL_REQUEST_TEMPLATE.md` — implementation, verification, privacy and release-safety checklist.
- `.github/ISSUE_TEMPLATE/bug_report.yml` — structured defect reporting with explicit secret/privacy warning.
- `.github/ISSUE_TEMPLATE/feature_request.yml` — structured feature proposal and acceptance criteria.
- `CODE_OF_CONDUCT.md` — contributor conduct and private reporting guidance.
- `apps/web/ANDROID_BUILD.md` — exact gated local Android bootstrap, debug build and CI activation procedure.

These are repository governance and build-procedure files. They do not substitute for the generated package lockfile, Capacitor Android project, Gradle wrapper, native build or test evidence.

### Lockfile bootstrap automation

- `.github/workflows/bootstrap-web-lockfile.yml` is now available as a manual Node.js 24 workflow. It generates a candidate npm lockfile with lifecycle scripts disabled, checks lockfile metadata and uploads the candidate as a short-lived Actions artifact.
- This workflow has only been committed, not executed. The candidate must be downloaded, reviewed, tested with `npm ci`, and committed as `apps/web/package-lock.json` before the Android APK workflow can pass its prerequisite gate.

## 8. Red-cross investigation and build corrections — 2026-12-26

GitHub Actions history was inspected rather than guessing at the red X.

- The main-branch Web verification runs failed at `npm run typecheck` with `TS2882`: TypeScript 7 could not resolve the side-effect import `./styles.css` from `src/main.tsx`.
- The conflict audit and its regression fixtures had already passed in that same run: 299 supported text/source/configuration files scanned, no conflict blocks or byte-identical source/config files, and fixture tests 5/5.
- Added `apps/web/src/vite-env.d.ts` with the standard Vite client type reference. The subsequent run passed all source checks and typecheck.
- The same run then exposed a Vite 8 build error: the bundler's transpilation path required `esbuild`, which was not a declared dependency. Removed the explicit deprecated `minify: esbuild` override and added `esbuild` (`^0.27.0`) to `apps/web/package.json`.
- The next main-branch verification runs were cancelled by newer commits/concurrency and the latest observed run was queued. The final green result is not yet verified.

The Android workflow's earlier red X was a deliberate prerequisite failure because the package lockfile was absent. The current Android workflow is manual-only and retains that gate; it is not a passing APK build.

## 9. Completion boundary

Repository support-file coverage is substantially populated, but “100% complete” is not an honest status for the application as a whole. The reviewed npm lockfile, generated native Android project and Gradle wrapper, verified APK, device/browser acceptance evidence, and Stable Release backend/security/operational/legal deliverables remain open until actually produced and checked.

### Follow-up: Vite 8 production build correction

The new run `51930369228` confirmed the TypeScript declaration fix: repository verification passed, including typecheck, conflict audit, 14/14 Indic fixture checks, 13/13 prototype integrity checks and 12/12 client-secret scanner fixtures. It then exposed a Vite 8 build blocker. Removing the explicit `minify: "esbuild"` override alone did not resolve it, because Vite's transpilation path still required the package. Added `esbuild` (`^0.27.0`) to `apps/web/package.json` in commit `1eac061e85647a34d359ab03d3da8056e1edefd5`. The latest observed workflow run after that change is still queued; a successful production build and green status have not yet been confirmed.

### Green main-branch verification confirmed

- GitHub Actions run **51930539511** completed with conclusion **success** on main commit `a22280f6129bb336b8a81f0016d9f50a29b82039`.
- Confirmed successful steps: Node.js 24 setup, dependency installation, `npm run verify:source`, `npm run build`, and web artifact upload.
- Artifact: `dainik-sahayak-web-dist`, artifact ID `17905053759`, SHA-256 digest `9955a91fc48c697566aa9c82b8bdc6f928592e6f04a4d3a9386930c4daefd8f1`, expires 2027-01-02.
- This clears the current main-branch web verification red cross for the verified commit. Older failed runs remain visible in Actions history.
- It proves a successful web prototype build in GitHub Actions, not Android APK generation, physical-device acceptance, or Stable Release readiness.

## 10. Reproducible lockfile and Android CI progress — 2026-12-26

- `apps/web/package-lock.json` now exists in main. It was generated by npm 11.21.3 under Node 24.24.0, lockfileVersion 3, with the root Node engine constraint `>=24 <25`; `npm ci` succeeded.
- The lockfile bootstrap workflow was upgraded to run `npm ci`, all `verify:source` checks and `npm run build` before committing the generated lockfile. The latest completed bootstrap run `51930921941` reported all these steps successful.
- The web verification workflow run `51930539511` completed successfully and uploaded the web distribution artifact.
- Android workflow was changed to generate the Capacitor Android project on the runner, install Android API 36/build-tools 36, enforce minSdk 31 (Android 12+), run the project verifier, build `assembleDebug`, and upload APK plus SHA-256. The first attempt failed because `yes | sdkmanager --licenses` exited with a broken-pipe status; changed it to tolerate that expected pipe closure while still failing on SDK package installation errors.
- Latest Android run `51931041423` is in progress after that correction. APK build success is not yet established.

## 11. Native Android source, APK checksum and backend/database foundation — 2026-12-26

### Android project now committed

- `apps/web/android/` has been generated by Capacitor CI and committed to main.
- The committed project includes `apps/web/android/gradlew`, `gradlew.bat`, Gradle wrapper JAR/properties, root and app Gradle build files, Android manifest, Java activity, resources and Capacitor settings.
- Android debug workflow run `51931522307` completed successfully after generating/committing the native project, building `assembleDebug`, generating checksum and uploading the artifact.
- APK SHA-256 recorded in `docs/delivery/android-debug-apk-SHA256SUMS.txt`: `1b4488db9d2217234fb67c4719c2bccc383aefe090956bdbe3ead0f90b3351ba`.
- Artifact: `dainik-sahayak-android-debug`, ID `17906265159`, 4,171,896 bytes, expires 2027-01-09. It is an unsigned debug APK, not a production release.

### Backend and PostgreSQL scaffold added

- `apps/api/` now contains a Node.js 24 / TypeScript / Fastify service foundation, environment validation, PostgreSQL connection pool, liveness/readiness and versioned metadata routes.
- `apps/api/package-lock.json` was generated with Node 24/npm in CI, clean-installed, typechecked, built and committed by successful workflow `51931669369`.
- `apps/api/db/migrations/0001_core_foundation.sql` creates initial account references, language/accessibility preferences, consent history, role assignments, minimised audit events, offline-sync receipts and migration tracking.
- `apps/api/openapi.yaml` defines the initial health and metadata contract.
- This is a backend foundation, not the completed Stable Release backend. Authentication, identity provider, RBAC enforcement, module business APIs, privacy/retention, production secret management, deployment, monitoring, backups and restore tests remain unimplemented/gated.
- API verification workflow has been upgraded to run PostgreSQL 16, apply the migration twice, check schema tables and smoke-test API readiness. Await its run result before marking database integration green.

## 12. Backend container and deployment complements — 2026-12-26

Added and tracked:
- `apps/api/.npmrc` and `apps/api/package-lock.json` for strict Node 24 dependency installation.
- `apps/api/Dockerfile` multi-stage image build, production-only dependency install and non-root runtime.
- `apps/api/.dockerignore` to exclude local environments and build/dependency output.
- `apps/api/compose.yaml` loopback-bound local PostgreSQL/API development stack with health dependency.
- `apps/api/DEPLOYMENT_READINESS.md` with explicit Stable Release blockers and production gates.
- `apps/api/DB_OPERATIONS.md` with migration/runtime role separation, migration, backup and data-minimisation guidance.
- API CI now builds the production container image and runs PostgreSQL migration/readiness checks.

Do not interpret these files as a production deployment. Hosting, identity provider, secret manager, production database, backup/restore, monitoring and legal/privacy decisions remain open. No production credentials are stored in the repository.
