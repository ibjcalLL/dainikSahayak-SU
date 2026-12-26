# WP-08 — Android Project Bootstrap and First Debug-Build Checklist

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Implementation readiness and delivery transition
- Revision: 01
- Date: 2026-12-26
- Status: Bootstrap specification prepared; source implementation and POC authorisation remain pending
- Scope: Minimal synthetic-data technical POC host only; not a Stable Release application shell

## 1. Purpose and boundary

Define the smallest Android project foundation needed to package the already-described synthetic-data vertical slice after its entry gates are approved. This is a build specification and acceptance checklist, not an Android source implementation.

The first Android host must do only the following:
- install and launch a clearly labelled POC debug application;
- load the built shared web client from packaged local assets;
- display a synthetic-POC environment banner;
- expose a minimal health/status and language-selection shell;
- make no production network calls or request unnecessary device permissions;
- preserve the separation between web application logic and Android-specific adapters.

Do not add the full Dainik Sahayak dashboard, all 102 service modules, live AI integrations, payments, government adapters, user onboarding or production account flows in this bootstrap step. The task workflow and backend are separate dependent work units in the vertical-slice sequence.

## 2. Preconditions

Do not create or run the project until the required POC entry gates P-01–P-07 in the vertical-slice implementation package have been satisfied and recorded. In particular:
- synthetic-only scope and exclusions are approved;
- engineering, QA, security/privacy and architecture owners are named;
- Android device and browser targets are selected;
- the Capacitor/native packaging decision and compatible toolchain are recorded;
- application ID/package namespace is authorised;
- threat review, data handling and evidence plan are accepted;
- execution authorisation is complete.

The exact toolchain version set must come from the compatibility matrix and an evidence-backed ADR. This document intentionally does not pin versions.

## 3. Minimal project layout

Subject to the approved workspace decision, the Android host is expected under:

```text
apps/
  web/
    package.json
    src/
    public/
  android/
    package.json
    capacitor.config.*
    android/
      gradlew
      gradlew.bat
      gradle/wrapper/
      settings.gradle[.kts]
      build.gradle[.kts]
      app/
        build.gradle[.kts]
        src/main/
          AndroidManifest.xml
          java-or-kotlin/
          res/
packages/
  ui/
  i18n/
  contracts/
```

This is a logical target layout, not a claim that these files currently exist. Actual filenames and workspace configuration must match the selected Capacitor version and generated native project. Do not hand-write wrapper binaries or invent Gradle wrapper checksums.

## 4. Project identity and Android configuration

| Configuration | Requirement | Approval/evidence |
|---|---|---|
| Application ID | Unique reverse-DNS identifier reserved for this POC; visibly distinct from any future production package | Project authority decision |
| Namespace | Consistent Android namespace, aligned with source package conventions | Android engineering review |
| App label | Explicitly identify this as a Dainik Sahayak POC/debug build | UX/product review |
| Version name/code | Documented POC version and monotonic code policy | Engineering owner |
| Build variants | Debug first; no production release variant or signing workflow in this step | Engineering review |
| Min SDK | Select from chosen device coverage and required Capacitor/plugins | Compatibility evidence |
| Compile/target SDK | Select compatible tested SDK values and current platform policy | Compatibility evidence |
| Java/Kotlin | Use versions supported by selected AGP, Gradle and plugins | Toolchain ADR |
| Network security | HTTPS for shared test endpoints; local development exceptions isolated and never shipped as release defaults | Security review |
| Backup/data | Explicitly decide debug test-data backup and cleanup behaviour | Security/privacy review |
| Permissions | Request none at bootstrap unless a demonstrated POC feature requires one | Permission inventory |

Never commit signing keys, keystores, passwords, tokens or real provider credentials. Debug signing must use the standard development mechanism unless an explicitly approved test arrangement requires otherwise.

## 5. Capacitor integration sequence

1. Create the minimal web shell and prove its production asset build.
2. Add the Capacitor dependencies at versions approved in the toolchain ADR.
3. Configure the web asset output directory and app identity using the selected Capacitor configuration format.
4. Generate/add the Android platform using the documented Capacitor command for that version.
5. Inspect the generated Android project and record plugin/native dependencies.
6. Build the web assets and synchronise them into the Android project with the documented command.
7. Open/build the native project using the committed Gradle wrapper.
8. Verify the installed Android application loads local assets without relying on a development server.
9. Confirm no unnecessary microphone, camera, contacts, location, storage or notification permissions are declared.
10. Record exact commands, tool versions, commit SHA and resulting artifact checksum.

Do not assume Capacitor commands or configuration property names across major versions; use the official documentation matching the pinned version.

## 6. Gradle wrapper and reproducible build controls

- Generate the wrapper through the selected, verified Gradle distribution/tooling process.
- Commit wrapper scripts, wrapper JAR and wrapper properties as appropriate for the chosen Gradle version.
- Record the distribution URL and checksum verification policy.
- Ensure wrapper scripts are executable where required.
- Use dependency locking or dependency verification where supported and proportionate.
- Avoid dynamic dependency versions and unreviewed plugin repositories.
- Verify the Gradle/AGP/JDK/SDK combination from the compatibility matrix.
- Use a clean checkout and no machine-specific absolute paths.
- Document required Android SDK packages and licences; do not accept licences silently without an authorised environment setup.
- Keep local secrets and machine-specific configuration outside version control.

## 7. First local debug-build procedure

The exact commands are to be added only after the project and versions exist. The procedure must include:
1. Verify clean checkout and documented prerequisites.
2. Install JavaScript dependencies using the lockfile-enforced command.
3. Build the web client in production mode.
4. Synchronise web assets into the native Android host.
5. Run the Gradle wrapper clean/build task for the debug variant.
6. Locate the expected debug APK and fail if it is absent or empty.
7. Inspect package ID, version, variant and manifest permissions.
8. Calculate SHA-256 checksum and bind it to repository commit and toolchain inventory.
9. Install on selected AND-01 and AND-02 devices.
10. Launch, background/resume, force-stop/relaunch and inspect logs for errors or secrets.
11. Confirm the POC banner and local asset loading; verify no production endpoint is contacted.
12. Archive redacted build logs, test report, APK metadata and checksum.

No exact Gradle task name, output path or CLI command is asserted until the selected project generator and build files establish it.

## 8. Bootstrap acceptance checklist

| ID | Acceptance condition | Evidence | Status |
|---|---|---|---|
| AND-B01 | POC entry gates approved | Signed/recorded gate evidence | Blocked — pending |
| AND-B02 | Toolchain and Capacitor versions approved | ADR and compatibility inventory | Pending |
| AND-B03 | Application ID and namespace approved | Decision record | Pending |
| AND-B04 | Minimal web shell builds from clean checkout | Build log and commit | Not run |
| AND-B05 | Android host generated with committed wrapper | Tree and wrapper verification | Not run |
| AND-B06 | Wrapper checksum/distribution policy recorded | Wrapper properties and review | Not run |
| AND-B07 | Local web assets packaged; no dev-server dependency | Install/launch evidence | Not run |
| AND-B08 | Manifest contains only justified permissions | Manifest review | Not run |
| AND-B09 | Debug APK builds from clean checkout | Build log and artifact | Not run |
| AND-B10 | APK metadata and SHA-256 recorded | Metadata/checksum report | Not run |
| AND-B11 | Installs and launches on selected physical targets | Device test evidence | Not run |
| AND-B12 | No production endpoint, secrets or real personal data | Network/log/config review | Not run |

## 9. Failure handling and stop conditions

Stop and record a blocker if:
- toolchain compatibility is unknown or unsupported;
- the build requires an untracked local file or machine-specific path;
- the app loads only from a developer server;
- the manifest contains an unexplained permission;
- any production endpoint, credential or personal data is present;
- the APK package identity conflicts with an existing application;
- the build cannot be tied to a source commit and toolchain record;
- the app crashes, leaks test data across accounts or exposes sensitive content in logs.

Do not work around a failed gate by weakening security, disabling tests or claiming a successful build from an unverified artifact.

## 10. CI handoff

Only after AND-B01–AND-B12 are satisfied and a reproducible local debug APK exists:
- record the exact local build commands and environment versions;
- mirror those commands in GitHub Actions;
- use least-privilege workflow permissions and reviewed/pinned actions;
- build only the debug POC variant;
- upload APK, checksum and test reports with commit metadata;
- verify the workflow run and downloadable artifact;
- keep production signing and store publication out of this workflow.

## 11. Current disposition

This checklist is documentation only. The repository has not yet received the Android source project, Gradle wrapper, Capacitor configuration or Android build files. No Android build or device test has run. POC approval, target selection, named owners and stack disposition remain pending.

**Exit:** The Android bootstrap specification is ready for gated implementation. It does not constitute POC authorisation, an implemented application, a successful build, a GitHub Actions workflow or an APK.
