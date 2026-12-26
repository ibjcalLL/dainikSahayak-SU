# WP-08 — POC Target Device and Toolchain Compatibility Matrix

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Implementation readiness and delivery transition
- Revision: 01
- Date: 2026-12-26
- Status: Primary physical Android device and required browser families selected by project owner; exact OS/build and browser versions plus compatibility evidence pending
- Scope: Synthetic-data technical POC only; not a Stable Release support commitment

## 1. Purpose

This document converts the existing POC target and environment requirements into a controlled compatibility matrix. It identifies the minimum target classes, exact information to capture, validation order and evidence needed before pinning tool versions.

No device, OS, browser, SDK, JDK, Gradle, Node, Capacitor or plugin version is declared tested or approved here. Version choices must be selected together and verified from a clean checkout. The matrix is deliberately not a promise of support for every Android device or browser.

## 2. Selected POC target coverage

The project owner has selected **Redmi 13C 5G** as the physical Android test device and the following required browser families: **Google Chrome, Safari, Mozilla Firefox and Microsoft Edge**. These are target selections, not tested compatibility claims. Capture the exact device variant, Android version/build, browser versions and host OS before execution. Safari testing must identify whether the target is macOS Safari, iOS Safari or both; do not silently treat Safari as a Chromium browser. Browser coverage should include Chromium (Chrome and Edge), Gecko (Firefox) and WebKit (Safari) engines.

| Target ID | Selected target | Required capture before testing | Status |
|---|---|---|---|
| AND-01 | Redmi 13C 5G physical handset | RAM/storage variant, Android version/build/API level, chipset/ABI, available storage, display and security patch | Device selected; environment capture pending |
| WEB-01 | Google Chrome | Exact version, channel, OS/version and device class | Browser selected; version/OS pending |
| WEB-02 | Mozilla Firefox | Exact version, channel, OS/version and device class | Browser selected; version/OS pending |
| WEB-03 | Microsoft Edge | Exact version, channel, OS/version and device class | Browser selected; version/OS pending |
| WEB-04 | Safari | Exact Safari version and macOS/iOS version/device; state whether macOS, iOS or both | Browser selected; platform/version pending |
| CI-01 | GitHub-hosted or approved runner | Exact runner image/OS and available toolchain | Not selected |

The Redmi 13C 5G is the required physical Android validation target. Emulators may supplement coverage but do not replace this handset. A second physical Android device is not a prerequisite for the initial POC unless risk review or test results establish a material compatibility gap.

## 2A. Compatibility coverage and engine distinctions

Chrome and Edge provide Chromium-family coverage; Firefox provides Gecko-family coverage; Safari provides WebKit coverage. Validate each named browser independently because browser-specific storage, lifecycle, permission, rendering and offline behaviour can differ even within an engine family. For responsive/mobile Safari, use an actual supported Apple device or an explicitly documented remote test environment; desktop Safari alone does not establish iOS Safari compatibility.

## 2B. Legacy minimum target classes (reconciled)

| Target ID | Platform class | Minimum selection requirement | Required validation | Selection status |
|---|---|---|---|---|
| AND-01 | Representative lower-resource Android phone | Exact manufacturer/model, RAM/storage class, Android version/API level, screen resolution | Install, launch, navigation, task create/edit, restart, offline persistence, reconnect, permission denial, text scaling | Not selected |
| AND-02 | Second Android compatibility target | Exact model and Android/API level materially different from AND-01; emulator may supplement but not replace physical-device testing | Install/upgrade, lifecycle, storage, network interruption, Bengali/Devanagari rendering | Not selected |
| WEB-01 | Chromium-family desktop browser | Exact browser version and desktop OS/version | Main journey, responsive layout, offline cache, accessibility and sync | Not selected |
| WEB-02 | Independent browser engine | Exact browser/version and OS/version; use a non-Chromium engine where available | Contract parity, IndexedDB behaviour, offline/reconnect, layout and accessibility | Not selected |
| WEB-03 | Mobile browser | Exact browser/version and physical device/OS | Responsive workflow, touch/focus, storage quota, lifecycle and reconnect | Not selected |
| CI-01 | GitHub-hosted or approved runner | Exact runner image/OS and available toolchain | Clean checkout, lockfile install, web/API tests, Android debug build and artifact inspection | Not selected |

AND-01 should represent a lower-resource device relevant to the intended audience, not a flagship-only device. AND-02 should add meaningful OS/API or vendor variation. The project authority must select actual devices and record why the chosen pair is representative. Emulator coverage is supplementary.

## 3. Exact environment record — required fields

Complete one record for every selected target before execution.

| Field | Required value |
|---|---|
| Target ID | AND-01 / AND-02 / WEB-01 / WEB-02 / WEB-03 / CI-01 |
| Device or runner | Manufacturer, model, variant or runner image |
| OS | Exact edition, version, build and API level where applicable |
| Hardware | CPU architecture, RAM, available storage, screen size/density |
| Browser | Name, engine, exact version, channel and OS |
| Android toolchain | JDK vendor/version, Gradle wrapper, Android Gradle Plugin, SDK platform, build-tools, NDK if required |
| Web toolchain | Node version, package manager/version, lockfile format |
| Android bridge | Capacitor core/platform/plugin versions and native adapter list |
| Backend | Python/runtime, FastAPI and PostgreSQL versions, migration tool |
| Local storage | SQLite implementation/version and IndexedDB/browser support notes |
| Source identity | Repository, branch, commit SHA and dependency lockfile hashes |
| Network | Online/offline/latency/loss profile and how it is reproduced |
| Locale/accessibility | Locale, font availability, screen reader, text scaling and input method |
| Owner and approval | Named operator, reviewer, date and decision |
| Evidence | Build/test logs, redacted screenshots, report links and artifact checksum |

Do not include secret values, access tokens, personal data or unrestricted environment dumps.

## 4. Toolchain compatibility chain

Validate in dependency order; do not independently pick latest versions for each component.

| Order | Compatibility relationship | Required proof | Stop condition |
|---:|---|---|---|
| 1 | Capacitor major version ↔ Node/package manager ↔ supported Android host requirements | Official compatibility documentation captured and clean install | Unsupported runtime or plugin peer dependency |
| 2 | Android Gradle Plugin ↔ Gradle wrapper ↔ JDK | Toolchain compatibility table and clean Gradle configuration/build | Unsupported JDK/Gradle/AGP combination |
| 3 | Android SDK platform/build-tools ↔ AGP ↔ target device API | Compile/install/launch smoke test on selected devices | SDK mismatch, install failure or unsupported API |
| 4 | Capacitor Android platform ↔ AGP/Gradle/JDK ↔ native plugins | Native project sync and plugin smoke tests | Required plugin incompatible or unmaintained without accepted alternative |
| 5 | Node ↔ Vite/TypeScript/dependencies ↔ package manager lockfile | Reproducible dependency install and web production build | Lockfile drift or non-reproducible build |
| 6 | Python ↔ FastAPI/dependencies ↔ PostgreSQL driver/migrations | Reproducible environment, migration and API tests | Runtime or migration incompatibility |
| 7 | SQLite adapter ↔ Android lifecycle ↔ encryption/storage decision | Transaction, migration, restart and account-isolation tests | Data loss, cross-account exposure or unapproved storage risk |
| 8 | IndexedDB implementation ↔ target browser engines | Transaction, quota and offline recovery tests | Required workflow fails on a selected supported browser |
| 9 | Complete lockfile set ↔ CI runner image | Clean runner build from exact commit | Local-only success or missing toolchain dependency |

Version numbers must be recorded only after this chain is tested. Any version change after the baseline requires compatibility revalidation and an updated evidence record.

## 5. Proposed POC acceptance matrix

| Test ID | Target(s) | Acceptance evidence | Current result |
|---|---|---|---|
| COMP-01 | AND-01, AND-02, CI-01 | Clean debug build and APK metadata inspection | Not run |
| COMP-02 | AND-01, AND-02 | Install, cold launch, resume and process-restart smoke test | Not run |
| COMP-03 | AND-01 | Lower-resource performance and memory observation under agreed workload | Not run |
| COMP-04 | AND-01, AND-02 | Offline task mutation survives process restart and is labelled local-pending | Not run |
| COMP-05 | AND-01, AND-02, WEB-01, WEB-02 | Cross-client sync, duplicate retry and conflict resolution | Not run |
| COMP-06 | WEB-01, WEB-02, WEB-03 | Browser storage, quota and offline/reconnect behaviour | Not run |
| COMP-07 | AND-01, AND-02, WEB-01, WEB-02, WEB-03 | Bengali, Banglish, Hindi, Hinglish and English rendering; human terminology review | Not run |
| COMP-08 | AND-01, AND-02, WEB-01, WEB-02 | Accessibility, keyboard/touch, screen reader and text scaling | Not run |
| COMP-09 | AND-01, AND-02 | Microphone/file permission deny and revoke behaviour where those adapters are present | Not run |
| COMP-10 | CI-01 | Reproducible dependency install, tests, web build and Android debug APK | Not run |
| COMP-11 | CI-01 | Artifact commit SHA, package ID, version, variant and checksum verified | Not run |
| COMP-12 | All selected | Evidence tied to exact source commit and environment record | Not run |

Numerical performance thresholds are intentionally not invented. Engineering and QA must define measurable startup, memory, bundle, save and sync budgets before testing, record measurement methods and obtain approval. A result without a threshold is observational evidence, not a pass.

## 6. Android package and artifact identity

Before CI is enabled, record and verify:
- reverse-DNS application ID and namespace, checked for ownership/uniqueness within the project;
- debug application label clearly identifying the POC/test build;
- version name and monotonically managed version code policy;
- min/target/compile SDK values and rationale;
- debug signing behaviour (no production key);
- APK output path, package metadata and SHA-256 checksum;
- source commit and lockfile identity;
- clean-install and upgrade-install test result.

The POC application ID must not impersonate a production package or imply public release. Production application ID, signing, Play distribution and release channels require separate approval.

## 7. Toolchain pinning and reproducibility procedure

1. Record candidate versions and official compatibility references in the environment inventory.
2. Build the smallest empty Android host and web shell from a clean checkout.
3. Run Gradle wrapper validation and dependency resolution; commit wrapper files and lockfiles as appropriate.
4. Build web assets and synchronise them into the Android host using the documented command.
5. Build the debug APK locally on a clean machine or disposable runner.
6. Install on AND-01 and AND-02; record launch and basic lifecycle evidence.
7. Re-run the same commit on CI-01 and compare build metadata and dependency resolution.
8. Investigate non-reproducibility; do not waive unexplained version drift.
9. Freeze the tested version set in an ADR and environment inventory.
10. Only then author the GitHub Actions YAML using the proven commands and exact toolchain.

## 8. Open selections and accountable roles

| Decision | Required owner | Current status |
|---|---|---|
| Redmi 13C 5G exact variant and Android OS/API build capture | Engineering + QA | Device selected; exact environment pending |
| Chrome, Firefox, Edge and Safari exact versions/OS targets | Engineering + QA | Browser families selected; exact versions/OS pending |
| Numerical performance budgets | Engineering + QA + product authority | Pending |
| Accessibility tools and language reviewers | UX/accessibility + language reviewers | Pending |
| JDK/Gradle/AGP/SDK/Capacitor compatible set | Android engineering + architecture authority | Pending |
| Node/package manager and frontend versions | Client engineering + architecture authority | Pending |
| Backend/database/runtime versions | Backend engineering + architecture authority | Pending |
| CI runner and artifact retention/access | CI owner + security/privacy | Pending |

## 9. Exit criteria for the matrix

- [ ] Redmi 13C 5G exact variant, Android build/API and physical availability are recorded.
- [ ] Chrome, Firefox, Edge and Safari exact versions and OS/device combinations are recorded; Safari platform (macOS/iOS/both) is explicit.
- [ ] CI-01 runner image is selected.
- [ ] Numerical performance and acceptance thresholds are approved.
- [ ] Full compatible toolchain set is recorded with official references.
- [ ] Clean local web and Android debug builds succeed from a clean checkout.
- [ ] Device/browser compatibility tests have results and evidence.
- [ ] Android package identity and artifact metadata are recorded.
- [ ] Security/privacy and QA review the environment and evidence plan.
- [ ] ADR records the accepted, rejected and deferred technology choices.

**Disposition:** Redmi 13C 5G and Chrome, Firefox, Edge and Safari have been selected as target families by the project owner. Exact hardware/OS/browser versions, runner, toolchain, thresholds, owners and results remain pending or Not run. This selection does not authorise POC execution or prove that an APK can currently be built.
