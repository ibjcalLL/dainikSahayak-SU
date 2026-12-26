# WP-08 — Evidence-Based Candidate Toolchain Baseline and Compatibility Decision

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Implementation readiness and delivery transition
- Revision: 01
- Date: 2026-12-26
- Status: Research-backed candidate baseline; not approved, not tested as an integrated project, and not implementation authorisation
- Scope: Synthetic-data technical POC only

## 1. Decision summary

This record narrows the candidate toolchain for a future bounded POC and identifies an evidence-backed compatibility envelope. It does not close P-04, approve ADR-008/013/014, or release the implementation hold.

**Preferred candidate for a controlled compatibility spike:** Node.js 24 + Capacitor 9 + Android Studio 2026.1.4 (or a later compatible release) + Android Gradle Plugin 9.4.0 + Gradle 9.6.0 + JDK 17, subject to direct Capacitor/native-plugin integration testing. For the web build, Vite 8 is a candidate and its published Node floor is satisfied by Node 24. React + TypeScript remains the planned UI choice.

This is a candidate set, not a statement that these components have already been proven together. Do not write lockfiles or Gradle files from this document alone.

## 2. Official evidence reviewed

| Component | Published requirement/evidence | Candidate implication | Evidence status |
|---|---|---|---|
| Capacitor 9 | Node 24 minimum; Android 8/API 26 minimum; Android Studio 2026.1.4 minimum | Node 24 and Android Studio 2026.1.4 are the starting candidate; POC Android minSdk must not be below API 26 if Capacitor 9 is selected | Official requirements reviewed; project not tested |
| Vite 8 | Node 20.19+ or 22.12+ | Node 24 satisfies the stated Node floor | Official requirement reviewed; project not tested |
| Android Gradle Plugin 9.4.0 | Requires Gradle 9.6.0; JDK 17; SDK Build Tools 36.0.0; supports up to API 37 | AGP 9.4.0 / Gradle 9.6.0 / JDK 17 is a coherent published AGP baseline | Official AGP release notes reviewed; Capacitor integration not tested |
| Android Studio 2026.1.4 | Official AGP compatibility table lists AGP 7.1–9.4 | Studio 2026.1.4 can host the proposed AGP 9.4 line | Published compatibility range reviewed |
| Gradle runtime | Gradle compatibility guide lists Java runtime support for JVM 17–27 for the current documented Gradle line | JDK 17 meets the documented Gradle runtime floor for this candidate | General Gradle compatibility reviewed |
| FastAPI | Current package metadata states Python >=3.11 | Keep Python 3.11+ as a candidate floor; choose an exact Python minor only after dependency and runner tests | Package metadata reviewed; backend stack not tested |
| React + TypeScript | Existing architecture candidate; Vite publishes a React + TypeScript starter template | Retain as the preferred client direction for the POC | Architectural fit only; not an end-to-end validation |
| PostgreSQL / SQLite / IndexedDB | Existing architecture candidates | Retain pending schema, migration, transaction, quota, offline and recovery experiments | Not validated in this research pass |

## 3. Candidate comparison

| Candidate | Web runtime | Capacitor / Android Studio | Android build chain | Advantages | Risks / follow-up |
|---|---|---|---|---|---|
| A — current-generation | Node 24; Vite 8 candidate | Capacitor 9; Studio 2026.1.4 minimum | AGP 9.4.0 / Gradle 9.6.0 / JDK 17 candidate | Single Node runtime satisfies the published Capacitor 9 and Vite 8 floors; current Android toolchain line | Must test Capacitor 9 against AGP 9.4, Gradle 9.6, JDK 17 and every selected native plugin; recent major versions may expose migration/plugin gaps |
| B — previous supported line | Node 22; Vite 8 candidate | Capacitor 8; Studio 2025.2.1 minimum | Requires a separately validated AGP/Gradle/JDK tuple | Potentially broader plugin maturity and lower migration pressure | Node 22 must be checked against exact Vite 8 patch/runtime policy; Android chain still needs a pinned, tested tuple |
| C — conservative fallback | Node 20.19+; Vite 8 candidate | Capacitor 7; Studio 2024.2.1 minimum | Requires a separately validated AGP/Gradle/JDK tuple | May help if a required plugin has not caught up to newer Capacitor | Older platform line; support lifecycle and plugin maintenance must be checked before choosing |

Candidate A is the preferred first spike, not a final decision. If any required Capacitor plugin is incompatible with AGP 9.4 or Capacitor 9, record the incompatibility and test Candidate B rather than silently downgrading or bypassing checks.

## 4. Required compatibility experiments before P-04 can close

| Experiment | Required action | Pass evidence | Current state |
|---|---|---|---|
| TOOL-01 | Create a disposable minimal web/Capacitor host using the candidate package versions | Clean dependency install, lockfile consistency and production web build | Not run |
| TOOL-02 | Generate Android host using the selected Capacitor Android package | Native project generation and sync complete without unsupported configuration | Not run |
| TOOL-03 | Build with AGP 9.4.0, Gradle 9.6.0 and JDK 17 | Clean Gradle configuration and debug APK from clean checkout | Not run |
| TOOL-04 | Audit every required native plugin | Explicit compatibility evidence, no unresolved peer/AGP/Kotlin/Gradle conflict | Not run |
| TOOL-05 | Install on selected physical Android targets | Install, launch, resume, restart and basic WebView rendering evidence | Not run |
| TOOL-06 | Verify Node 24 / Vite 8 / TypeScript / React dependency set | Reproducible install, type check, test and production build | Not run |
| TOOL-07 | Verify Python and FastAPI dependency set | Locked environment, API smoke tests and reproducible runner setup | Not run |
| TOOL-08 | Verify PostgreSQL migrations and local storage adapters | Migration/transaction tests; SQLite outbox restart test; IndexedDB quota/recovery test | Not run |
| TOOL-09 | Reproduce the complete toolchain on the proposed CI runner | Same commit builds with recorded environment and artifact metadata | Not run |

A candidate passes only when the actual integrated project succeeds. Documentation compatibility tables alone do not prove a working build.

## 5. Decisions that remain deliberately unpinned

Do not fill these with guessed values:

- exact Capacitor core, CLI, Android platform and plugin patch versions;
- exact Vite, React, TypeScript, package manager and lockfile versions;
- exact Android Studio patch, AGP, Gradle wrapper distribution/checksum and SDK platform/build-tools;
- Kotlin Gradle plugin and Kotlin language versions, if Kotlin plugins/native code are used;
- Python minor version, FastAPI/Pydantic/driver versions and dependency lock tool;
- PostgreSQL server version and migration tool;
- SQLite library/driver, encryption decision and IndexedDB schema/version strategy;
- CI runner image and installed SDK/JDK/Node toolchain;
- min/target/compile SDK policy beyond the Capacitor 9 published minimum constraint.

The published AGP/Gradle/JDK tuple is only one compatibility edge. Capacitor's generated native project, Kotlin plugins, third-party plugins and selected Android Studio must all be validated together.

## 6. Proposed disposition for the architecture decision register

- Web: retain React + TypeScript + Vite as the preferred POC candidate.
- JavaScript runtime: use Node 24 as the first candidate because it satisfies the published Capacitor 9 and Vite 8 minimums.
- Android bridge: evaluate Capacitor 9 first; use API 26 as its documented minimum Android platform floor.
- Android build: evaluate AGP 9.4.0 + Gradle 9.6.0 + JDK 17 in the same disposable project; do not assert integration compatibility until TOOL-01–TOOL-05 pass.
- Backend: retain Python + FastAPI; use Python >=3.11 as the current package metadata floor, then pin after backend dependency tests.
- Database and local persistence: retain PostgreSQL, SQLite and IndexedDB as architectural candidates; no version lock is recommended by this document.
- CI: do not create GitHub Actions YAML until the authorised project has a reproducible clean-checkout local debug APK and the CI runner can reproduce it.

**P-04 disposition remains Open.** This research provides a preferred candidate for the next authorised compatibility spike. It does not close P-01, P-02, P-03, P-05, P-06 or P-07.

## 7. Source references

All sources below are official vendor/project documentation or package metadata, consulted 2026-12-26:

1. Capacitor support policy: https://capacitorjs.com/docs/main/reference/support-policy
2. Capacitor Android environment setup: https://capacitorjs.com/docs/android
3. Capacitor v8 environment setup (comparison line): https://capacitorjs.com/docs/v8/getting-started/environment-setup
4. Vite 8 announcement and Node requirements: https://vite.dev/blog/announcing-vite8
5. Android Gradle Plugin 9.4.0 release notes and compatibility: https://developer.android.com/build/releases/agp-9-4-0-release-notes
6. Android Studio / AGP compatibility and required Gradle versions: https://developer.android.com/build/releases/about-agp
7. Android build JDK guidance: https://developer.android.com/build/jdks
8. Gradle JVM compatibility: https://docs.gradle.org/current/userguide/compatibility.html
9. FastAPI package metadata: https://pypi.org/project/fastapi/

## 8. Status and handoff

- Research-backed candidate comparison: Complete.
- Preferred candidate tuple: Proposed for compatibility spike only.
- Integrated compatibility tests: Not run.
- P-04 architecture approval: Open.
- P-01–P-03 and P-05–P-07: Open.
- Android source project / Gradle wrapper: Not created.
- GitHub Actions YAML: Not created.
- APK: Not built or verified.

**Disposition:** This document advances technical decision preparation with current official compatibility evidence. It is not implementation approval, a final stack lock, a successful build or an APK claim.
