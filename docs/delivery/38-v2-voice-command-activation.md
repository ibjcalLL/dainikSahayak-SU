# v2.0.0 Speech and Voice Command Activation

- Product: Dainik Sahayak Supreme Ultra - Daily Helper
- Feature: Dainik Sahayak AI Mitra speech and voice-command experience
- Target release: v2.0.0
- Accountable product owner: Dr. Patitpaban Pal
- Status: Approved implementation target; platform integration and acceptance pending
- Architecture: Unified-First, Modular-Underneath

## 1. Decision

Activate the v2.0.0 speech and voice-command programme as a first-class AI Mitra capability. This is a v2.0.0 target and does not silently change the v1.0.0 release acceptance baseline or imply that speech, native Android microphone integration, or voice-to-action is already production-ready.

Existing source includes an AI Mitra browser speech-recognition / speech-synthesis path, language-specific recognition locales, transcript bounding, Indic speech helpers and focused transcript tests. The current Android manifest declares INTERNET but does not declare RECORD_AUDIO or speech-recognition service package visibility. Therefore browser/WebView voice behaviour on Android is not yet established by repository evidence.

## 2. User-facing scope

AI Mitra will provide:
- Voice input and spoken replies alongside full text alternatives.
- Bengali (bn-IN), Banglish, Hindi (hi-IN), Hinglish and English (en-IN), with user-selectable language and explicit handling of code-switching.
- Visible microphone/listening state, transcript preview, correction, stop/cancel, retry and delete controls.
- Spoken response controls, including repeat and adjustable rate where supported.
- Navigation and low-risk workflow assistance through authenticated module contracts.
- Progressive onboarding that explains permissions, network use, local versus provider processing, limitations and how to stop or correct speech input.
- A limited, explicitly enumerated offline command set only after on-device language/model availability is verified.

## 3. Shared capability traceability

- Capability 01: Multilingual voice assistant.
- Capability 02: Bengali, Banglish, Hindi, Hinglish and English interface.
- Capability 03: Offline and online operating modes.
- Capability 04: AI-powered question-answering assistant.
- Capability 07: Speech-to-text and text-to-speech.
- Capability 29: Voice Command Workflow Engine.
- AI-02: Voice-to-Action.
- SR-04 module mod_52: Voice Typing & Dictation.

Traceability is not acceptance. Each capability/module retains its own implementation, integration, evidence and formal acceptance status.

## 4. Architecture and delivery stages

### Stage A — Android speech foundation
- Verify Capacitor/WebView microphone permission lifecycle and the exact runtime permission prompt behaviour on supported Android versions.
- Implement a narrowly scoped native Android speech bridge using Android SpeechRecognizer and TextToSpeech where Web Speech APIs are unavailable or unreliable.
- Request RECORD_AUDIO only after the user explicitly invokes voice input; support denial, revocation and permanent denial without blocking text use.
- Add Android 11+ speech-recognition service package visibility only where required.
- Prefer on-device recognition when supported and selected; clearly disclose when recognition may send audio to a remote recognition service.
- Stop capture promptly, destroy recognizer resources, and never run always-on or background listening.

### Stage B — Multilingual speech
- Define tested BCP-47 locale mapping for bn-IN, hi-IN and en-IN; Banglish/Hinglish remain transliterated/code-switched interaction modes and must not be falsely represented as separate speech engines.
- Validate installed language packs and device/provider coverage before advertising offline recognition.
- Test Bengali script, Devanagari, Roman transliteration, mixed scripts, names, numerals, accents, noise, interruptions and low bandwidth.
- Preserve partial and final transcript distinction; cap input length safely and allow user correction.

### Stage C — Voice command workflow
- Parse speech into a typed intent proposal; do not execute actions directly from raw transcripts.
- Allow safe read-only intents (help, search, open a named dashboard) only after intent resolution and authorization.
- Present exact details and obtain explicit confirmation for writes, sharing, reminders, financial actions, submissions, signatures, cancellations and other consequential operations.
- Voice recognition is never sufficient confirmation for a high-impact action.
- Enforce module-level authentication, authorization, validation, idempotency, audit and provider status contracts.
- Treat transcripts and all retrieved content as untrusted input; defend against prompt injection and accidental command activation.
- Report only verified outcomes; distinguish draft, pending, failed and provider-confirmed states.

### Stage D — Web parity and accessibility
- Keep a text-first alternative for every voice workflow.
- Provide keyboard and screen-reader access, large controls, visible listening indicators, transcript review, stop/cancel and repeat controls.
- Add responsive web speech support through shared contracts after Android behaviour is stable.
- Do not rely on audio alone for status or critical information.

## 5. Privacy and safety requirements

- Just-in-time microphone permission; no hidden, continuous or background recording.
- Separate disclosure and retention rules for raw audio, temporary buffers, transcripts and derived assistant content.
- No raw audio or transcript in analytics, diagnostics or ordinary application logs.
- No model-training reuse by default.
- Explicit user choice before any audio upload or remote transcription; show provider, processing mode and retention policy when known.
- Clear deletion and expiry behaviour for temporary audio and transcripts.
- Voice commands cannot bypass module permissions or user confirmation.
- Ambiguous names, dates, amounts, account references and destinations must be repeated in readable text for confirmation.
- No voice biometrics, speaker identification, call recording or covert listening in this scope.

## 6. Acceptance gates

The v2.0.0 voice feature is not accepted until evidence on exact commits demonstrates:
1. Android runtime permission grant, deny, revoke and retry paths on supported API levels.
2. Speech recognition availability and graceful fallback when unavailable.
3. Speech synthesis availability, interruption and cleanup.
4. Locale coverage and measured recognition quality for all five interaction modes, with Banglish/Hinglish code-switch tests.
5. Transcript bounds, grapheme integrity, correction, cancellation and deletion.
6. On-device versus remote processing disclosure and network-transfer verification.
7. No background capture, no audio leakage to logs, and no unapproved retention.
8. Authorization and negative tests proving transcripts cannot invoke protected actions.
9. Explicit confirmation for all consequential actions, including changed-payload re-confirmation.
10. Unit, integration, Android instrumentation, accessibility, security/privacy, regression and physical-device evidence.
11. Voice/text parity and truthful failure/provider-status reporting.

## 7. Explicit non-goals

- Always-on wake-word listening.
- Voice identity or biometric authentication.
- Call recording or ambient recording.
- Automatic payments, submissions, signatures, purchases or external messages from speech alone.
- Claiming offline speech support without installed model and device evidence.
- Claiming all languages or accents are supported based solely on locale labels.

## 8. Release and acceptance status

This document establishes the v2.0.0 implementation target only. It does not grant formal acceptance to capabilities 01, 02, 03, 04, 07 or 29, AI-02, or mod_52. It does not authorize a provider integration, production audio processing, or public release. Record each item independently in the authoritative matrices after evidence passes.

## 9. Technical reference

Android SpeechRecognizer requires RECORD_AUDIO, must be used on the main application thread, and must be destroyed when no longer needed. The default recognition implementation may stream audio to remote servers; it is not suitable for continuous recognition. On-device recognition availability must be checked and handled explicitly.

Reference: https://developer.android.com/reference/android/speech/SpeechRecognizer
