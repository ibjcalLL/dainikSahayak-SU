# SC-01 — Multilingual voice assistant

- Programme: Dainik Sahayak Supreme Ultra
- Capability: SR-03 / 01
- Status: Draft engineering specification; owner and specialist review pending
- Baseline: `main` at `8a992c8815388243e5d9fc6cd179ea848e341c1f` (matrix blob SHA)
- Scope boundary: shared voice interaction only; this document does not claim a speech provider, production AI service, or completed module workflow.

## 1. Purpose

Provide an accessible, consent-driven voice input and spoken-response layer that works with the approved interface languages and routes user requests through the same validated search and module contracts as typed input. Voice must not bypass authentication, authorization, consent, validation, or module-specific confirmation.

## 2. Current repository evidence

The current web prototype contains:
- `apps/web/src/AiMitra.tsx`: browser SpeechRecognition / webkitSpeechRecognition and browser speech synthesis, plus Android native speech adapter calls.
- `apps/web/src/indicSpeech.ts`: Indic locale mapping, script detection, grapheme segmentation, and limited Bengali/Hindi phoneme preview.
- `apps/web/src/speechTranscript.ts`: bounded transcript accumulation and grapheme-safe truncation.
- `apps/web/src/systemSpeech.ts`: native system speech adapter (implementation requires separate platform/device validation).
- `apps/web/scripts/indic-speech-test.mjs` and `apps/web/scripts/speech-transcript-test.mjs`: source-level tests.

These are prototype/source-level foundations. They do not establish complete speech coverage, provider authorization, stable browser/device support, speech quality, privacy acceptance, or full voice-driven module workflows.

## 3. Functional requirements

1. Voice input is initiated only by an explicit user action. The UI must expose listening, stopped, unavailable, permission-denied, timeout, and error states accessibly.
2. The user-selected interface language controls the requested recognition and synthesis locale. The initial approved UI locales are English (`en-IN`), Bengali (`bn-IN`), Banglish (Bengali locale), Hindi (`hi-IN`), and Hinglish (Hindi locale). Additional Indic locale codes in helper tables are not a claim of UI or device support.
3. Interim recognition is preview-only. Only a final transcript may populate the query field; stopping, errors, language changes, unmount, and cancellation must stop active recognition and clear transient preview.
4. Transcript length is bounded to the receiving query field's documented limit without splitting grapheme clusters, Indic conjuncts, or emoji sequences.
5. Speech synthesis must use the selected locale where the device exposes a matching voice. Missing voice data must produce a clear fallback or unavailable state, not a false success.
6. Voice-originated requests use the same query normalization, sensitive-disclosure checks, catalogue/API contracts, permission checks, and confirmation steps as typed requests.
7. Voice must not initiate payments, submit forms, sign documents, access accounts, or perform other consequential actions without the same explicit confirmation and authorization required by the corresponding module.
8. The user can stop listening and cancel speech. Language changes and component teardown must release active recognition/synthesis resources.
9. No transcript is persisted by default. Any future server/provider processing must be separately disclosed, consented, minimized, secured, and covered by a reviewed retention policy.

## 4. Non-functional and safety requirements

- Keyboard and screen-reader operability; visible focus; status announcements that do not continuously flood assistive technology.
- No microphone activation on page load or without a user gesture.
- Do not log raw transcripts, microphone data, authentication material, OTPs, PINs, or payment secrets.
- Do not claim that script detection can distinguish languages that share a writing system (for example Bengali and Assamese) without language-specific lexical or user-selected locale evidence.
- Browser and native speech engines are platform dependencies; the app must report unsupported or unavailable behavior honestly.
- Avoid sending speech audio or transcript to an external service unless the service, data flow, authorization, jurisdiction, and user consent have been approved.

## 5. Verification plan and acceptance gates

| Gate | Required evidence |
|---|---|
| Unit | Locale mapping, transcript accumulation, final/interim handling, malformed event handling, grapheme-safe bounds, cancellation and error-state tests |
| Web runtime | Supported browser/version matrix; microphone permission grant/deny/revoke; no-mic-device behavior; language switching; repeated start/stop; screen-reader and keyboard checks |
| Android runtime | Physical-device tests on the approved Android baseline and target handset; native plugin permission lifecycle; speech engine/voice-data availability; background/foreground and interruption behavior |
| Integration | Voice query follows the same validated search/workflow contracts as typed query; no permission or confirmation bypass |
| Privacy/security | Data-flow review, transcript retention/logging review, dependency review, threat model and independent security/privacy approval |
| Language quality | Native-speaker review for each claimed language, dialect limitations and voice quality; unsupported locales remain explicitly unavailable |
| Acceptance | Capability owner and required specialist reviewers approve the evidence; matrix status changes only after all applicable gates pass |

## 6. Known gaps at this draft

- No approved supported-browser/device/version matrix or physical-device evidence is attached to this capability.
- Browser speech recognition availability and quality vary by platform; the source does not establish a provider SLA.
- Native adapter and actual Android permission/voice-data behavior require device verification.
- No independent linguistic, accessibility, privacy, or security acceptance is recorded.
- No evidence yet proves end-to-end voice execution of authenticated module workflows.

## 7. Status discipline

This document is a draft acceptance contract, not an implementation or verification claim. Capability 01 remains `partial_evidence_only`, integration/runtime/security statuses remain unverified, and formal acceptance remains `not_accepted` until the evidence gates above are independently satisfied.
