# Trust-First Android Experience and Permission Policy

- **Status:** Adopted product and architecture requirements; implementation and device acceptance remain separate.
- **Client baseline:** Existing React + TypeScript + Vite application packaged for Android with Capacitor.
- **Minimum supported Android:** Android 12 (API 31), inclusive.
- **Product principle:** Attractive through clarity, consistency and polish; trustworthy through least privilege, predictable behaviour and honest status.

## 1. Architecture decision

Retain the existing Capacitor-based Android client and shared web application. Do not undertake a wholesale Kotlin/Jetpack Compose migration as a prerequisite for the planned 140 capabilities. Use the existing shared UI/domain/API foundation and add native Android adapters only where a capability requires platform integration, performance, accessibility or lifecycle behaviour that cannot be delivered reliably through the current stack.

Kotlin, Jetpack Compose and Material 3 remain valid options for a separately justified native feature or a future evidence-backed migration decision. They are not a mandate to rewrite the current application. Do not introduce Hilt, WorkManager, Room or CameraX solely to match a proposed stack; adopt a native dependency only when its concrete feature and operational need are approved and tested.

## 2. User experience and visual design

- Keep one unified home and navigation model for the platform, with clear Home, Services, AI Mitra, Family and Profile entry points.
- Do not put all 140 planned capabilities on the first screen. Use meaningful categories, search, recent/favourite services, contextual recommendations and progressive disclosure.
- Give each module a purpose-built workflow and dashboard where appropriate, while sharing design tokens, typography, spacing, controls, terminology and interaction patterns.
- Use clear page titles, concise descriptions, readable status labels, consistent icons, large touch targets and predictable back/navigation behaviour.
- Prioritise fast first render, low-memory operation, responsive layouts and graceful behaviour on low-cost devices and weak networks.
- Respect system font scaling, screen readers, keyboard/switch navigation, contrast and reduced-motion preferences. Support Bengali, Hindi and English scripts and the approved transliteration/code-switching experience.
- Use motion sparingly for feedback and orientation; avoid decorative animation that delays tasks, drains battery or obscures status.
- Keep voice, text and manual entry as equivalent routes to supported workflows. Voice must never be the only way to complete a task.
- Manual mode should use validated service workflows directly; it must not require a conversational AI round-trip for routine structured actions.

## 3. Android platform compatibility

- Set `minSdkVersion = 31` (Android 12) as the minimum supported OS.
- Keep `compileSdk` and `targetSdk` independently maintained at the current approved Android toolchain level; do not treat them as substitutes for minSdk.
- Validate runtime permissions, notification behaviour, photo/document selection, speech services, app lifecycle, backup and network behaviour on Android 12 and newer supported OS versions.
- Test at least one representative Android 12 device/emulator and current supported Android release, plus a constrained-memory/low-cost profile.
- Any future minSdk increase requires a documented compatibility and user-impact review.

## 4. Least-privilege permission policy

Ask for access only when the user starts a feature that needs it. Before the system prompt, show a short in-context explanation of the feature and why the permission is needed. A denial must not disable unrelated services; offer an alternative or a clear settings path without repeatedly prompting.

| Permission | Intended feature | Adoption rule |
|---|---|---|
| `INTERNET` | Backend and online services | Declare as a normal manifest permission; use HTTPS, authenticated APIs and server-side authorisation. It does not require a runtime prompt. |
| `RECORD_AUDIO` | Voice input and dictation | Already declared in the current manifest. Request runtime access only when the user starts voice input. No ambient or always-on recording by default. |
| `POST_NOTIFICATIONS` | Reminders and alerts | Add/request only when user-visible notification delivery is implemented. Explain reminder value first; provide channel/category controls and quiet hours. |
| `CAMERA` | In-app document/photo capture | Add only when an actual capture workflow requires it. Request when scanning starts; capture only after an explicit user action. |
| `READ_MEDIA_IMAGES` | Broad image-library access | Avoid by default. Prefer Android Photo Picker or the Storage Access Framework for user-selected images/documents. Add broad access only if a reviewed feature proves it is essential and offers no narrower alternative. |

Do not pre-request permissions during onboarding. Do not request location, contacts, phone state, SMS, broad storage, accessibility-service, overlay, package-install or background-location permissions for general convenience. Add any such permission only for a named module with a documented necessity, data-flow assessment, user benefit, security/privacy review and tests.

Permission state must be rechecked when a feature is invoked and after returning from Android Settings. Handle denied, permanently denied, revoked, unavailable hardware, offline and provider-error states without data loss or misleading success messages.

## 5. Voice, sleep and notification privacy

- Start voice with a visible tap-to-talk control. Show the recognised transcript and allow correction before sensitive use.
- Continuous multi-turn voice sessions must be explicit, visibly active, cancellable and time-bounded or user-ended.
- Automatic language detection may suggest a language; provide a clear user override and a fallback when confidence is low.
- Optional wake-word activation is a later, separate opt-in feature requiring battery, privacy, indicator and platform-policy review. It must not silently enable ambient recording.
- Sleep mode means quiet hours and notification preferences. It does not mean sleep tracking, microphone monitoring or ambient recording. Microphone capture and wake-word detection remain off by default.
- Notifications must be relevant, user-controlled and privacy-conscious on lock screens. Avoid exposing sensitive document, financial or family details in notification previews by default.

## 6. Data protection and trust controls

- Use Android Keystore-backed cryptographic key protection for secrets; encrypt sensitive local records and files with modern authenticated encryption.
- Never store OTPs, passwords, access tokens or provider secrets in ordinary preferences, source code, analytics or logs. Keep provider credentials server-side.
- Define explicit retention, logout, account-switch, export, deletion and backup/restore behaviour for every sensitive data class.
- Exclude authentication secrets and sensitive local databases/files from inappropriate device/cloud backups; do not disable all user backup indiscriminately without a data-class review.
- Use TLS for network transport, short-lived access tokens, refresh-token rotation/revocation, server-side resource authorisation, rate limits and auditable sensitive actions.
- Collect the minimum telemetry required. Redact personal data, tokens, document contents, transcripts and payment data from logs and crash reports.
- Explain whether a voice transcript, image or scanned document is processed locally or sent to a backend/provider, and obtain any required consent before transmission.
- Show honest states such as draft, pending, submitted, provider-confirmed, failed and needs attention. Never infer a payment or government-service success from a client-side response alone.

## 7. Offline and reliability experience

- Clearly distinguish available offline features from online-required provider actions.
- Preserve user drafts locally where supported; show pending sync, sync failure and conflict states.
- Use stable operation IDs/idempotency for retryable commands. Never queue a payment or official submission as if it were completed.
- Provide retry, cancellation and recovery paths that do not duplicate sensitive actions.
- Do not require AI or network connectivity for local calculators, manual data entry and other deterministic workflows that can safely operate offline.

## 8. Adoption and implementation gates

These are adopted architecture/product requirements, not claims of implementation. Before marking a permission or experience complete, provide:
1. The relevant manifest/configuration and feature implementation.
2. Contextual rationale and denial/revocation handling.
3. Automated tests for permission state and failure paths.
4. Android 12+ build and representative device/emulator evidence.
5. Privacy/data-flow review for captured or transmitted data.
6. Independent acceptance against the owning capability/module.

The current manifest contains `RECORD_AUDIO` and `INTERNET`; this document does not add unused camera, media or notification permissions. The current Gradle variables already set minSdk 31, compileSdk 36 and targetSdk 36. These facts are configuration evidence only, not full device compatibility acceptance.
