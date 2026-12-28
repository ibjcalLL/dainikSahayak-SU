# Signed Android v1.0.0 release pipeline

Status: **pipeline prepared; stable release not authorized or published**.

Product display name: **Dainik Sahayak Supreme Ultra - Daily Helper**.
Approved permanent Android application ID and namespace: **`in.dainiksahayak.supremeultra`**.

## What this pipeline does

The manually dispatched `.github/workflows/android-signed-release.yml` workflow is a production-signing candidate pipeline. It:

1. Requires explicit workflow inputs confirming that the v1.0.0 feature scope and approved permanent application ID have been confirmed.
2. Requires four protected GitHub Actions secrets and reconstructs the signing keystore only in the ephemeral runner's temporary directory.
3. Runs the web source verification suite and production web build.
4. Synchronizes Capacitor, verifies Android project policy, and runs release unit tests.
5. Builds both a signed APK and signed Android App Bundle (AAB).
6. Verifies the APK signature with `apksigner` and the AAB signature with `jarsigner`.
7. Publishes only a 90-day workflow artifact named as a **release candidate**, with SHA-256 checksums. It does not create a public GitHub Release or distribute the app.
8. Removes the temporary keystore file even when a later step fails.

The existing Android debug workflow remains a development-only workflow. Its unsigned debug APK must never be described or distributed as a stable release.

## Required protected Actions secrets

Configure these in the repository's protected release environment (or repository Actions secrets, with suitable access controls):

- `ANDROID_RELEASE_KEYSTORE_BASE64`: base64 encoding of the production upload/release keystore.
- `ANDROID_RELEASE_STORE_PASSWORD`: keystore password.
- `ANDROID_RELEASE_KEY_ALIAS`: signing key alias.
- `ANDROID_RELEASE_KEY_PASSWORD`: signing key password.

Never commit a keystore, passwords, signing properties, or decoded key material. Restrict access to the release environment and back up the keystore securely outside GitHub; loss of the signing key can prevent future updates under the same Android identity.

## v1.0.0 basic speech and safe voice-command requirement

The approved all-140 v1.0.0 scope includes basic, working AI Mitra speech and safe voice commands. The minimum release evidence must cover user-invoked microphone permission, speech-to-text and text-to-speech on supported devices/locales, transcript review/correction/cancellation, visible listening state, graceful text fallback, safe read-only navigation/search intents, privacy disclosures, and negative authorization tests. Speech recognition alone must never authorize consequential actions. Advanced contextual and cross-module voice orchestration, broader code-switching and verified offline speech-model capabilities are v2.0.0 expansion work; they do not replace or defer the basic v1.0.0 requirement.

## Remaining mandatory blockers

- **Release scope is approved as all 140 items.** The v1.0.0 target includes all 38 SR-03 shared capabilities and all 102 SR-04 modules. This is a scope commitment, not a claim of implementation or acceptance. Every item must pass its own measurable implementation, test, integration, security/privacy/domain-review and release-evidence gates before a signed candidate can be treated as release-ready.
- **Signing secrets are not configured by this code change.** They must be added securely by an authorized repository/environment administrator.
- **Release QA is outstanding.** Complete physical-device installation/upgrade testing, supported Android matrix, accessibility/localisation, privacy/security, data migration/backup/restore, crash/monitoring, operational support and release-note checks.
- **Public distribution remains a separate approval.** A successful workflow artifact is a signed release candidate, not an automatically published or store-approved release.

## Versioning and package identity

Android `namespace`, `applicationId`, Capacitor `appId`, and the MainActivity package are set to `in.dainiksahayak.supremeultra`. The Java activity source path and package declaration are aligned with that namespace. `versionName` is `1.0.0`; `versionCode` remains `1` for the initial release candidate. Increment versionCode for every subsequent Play-distributed build. Treat this application ID as immutable after first public distribution.

## Formal acceptance is independent

SR-03 has 38 capabilities and SR-04 has 102 modules. Maintain their implementation, integration, specialist review, evidence and formal acceptance states separately. A signed APK/AAB, passing build, application-owner approval, or release workflow success does not accept any of the 140 items. Do not mark an item accepted until its measurable criteria and evidence pass on the exact commit under review.
