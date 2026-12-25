# Android Application Architecture

- Status: Proposed Android-first client architecture
- Candidate delivery: shared TypeScript application with Capacitor, plus native Android adapters where required

## 1. Goals

Deliver a reliable, accessible Android experience with offline-capable workflows, native device integrations and a shared domain/API foundation that can also serve the web client.

## 2. Client layers

| Layer | Responsibility |
|---|---|
| Presentation | Screens, navigation, design system, accessibility and language |
| Feature/workflow | User journeys, view state and module entry points |
| Domain | Typed business rules and use cases shared where appropriate |
| Data | API clients, repositories, local database and sync |
| Platform adapters | Camera, microphone, files, notifications, location and secure storage |
| Observability | Crash reporting, performance and privacy-safe diagnostics |

Keep UI components independent from provider SDKs and device-specific implementations.

## 3. Navigation and experience

- Primary navigation: Home, Services, AI Mitra, Family and Profile.
- Service screens should be deep-linkable internally and preserve navigation state.
- Support large touch targets, scalable text, screen readers and reduced-motion preferences.
- Provide text alternatives for voice tasks.
- Use the selected premium design baseline as a design reference, not a substitute for usability validation.

## 4. Offline-first client

- Use SQLite as the current candidate local database.
- Persist eligible user actions before reporting them as locally saved.
- Display offline, pending sync, synced, failed and conflict states.
- Queue commands with stable IDs and idempotency keys.
- Do not queue an online-only action as if it were completed.
- Encrypt sensitive local data and evaluate OS backup exclusions.
- Define local retention and logout behaviour.

## 5. Native capability adapters

Request permissions just in time and explain purpose:
- Camera and media/file picker for document and product capture.
- Microphone for voice commands and dictation.
- Notifications for reminders and alerts.
- Location only for location-dependent features.
- Secure storage for refresh tokens or cryptographic references.

Permission denial must not make unrelated app functions unusable.

## 6. AI Mitra on Android

- Provide push-to-talk and text entry; consider wake-word only after privacy and battery review.
- Show speech recognition text for correction before sensitive use.
- Support interruption, cancellation, replay and slower speech.
- Distinguish on-device basic commands from network-dependent generative responses.
- Never treat voice recognition as confirmation for high-impact actions without a clear review step.

## 7. Build and release

- Separate debug, internal test, beta and production configurations.
- Protect signing keys outside source control.
- Prefer Android App Bundle for Play distribution; use controlled APKs for direct testing where appropriate.
- Apply dependency, permissions and release artifact checks.
- Maintain crash monitoring, staged rollout and rollback procedures.

## 8. Validation

Prototype startup performance, local database reliability, sync, camera/file access, Bengali and Devanagari rendering, voice permissions, low-memory behaviour and accessibility on representative lower-cost Android devices before finalising the framework.
