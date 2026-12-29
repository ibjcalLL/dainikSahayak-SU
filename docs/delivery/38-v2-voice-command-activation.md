# v2.0.0 Speech and Voice Command Activation

- Product: Dainik Sahayak Supreme Ultra - Daily Helper
- Feature: Dainik Sahayak AI Mitra speech and voice-command experience
- Target release: v2.0.0
- Accountable product owner: Dr. Patitpaban Pal
- Status: Approved implementation target; platform integration and acceptance pending
- Architecture: Unified-First, Modular-Underneath

## 1. Decision

The application owner's release split is: basic, working speech and safe read-only voice commands belong in v1.0.0; this v2.0.0 document covers the advanced expansion only. v2.0.0 adds richer contextual conversation, broader cross-module voice-to-action orchestration, automatic spoken-language detection, explicit continuous-conversation sessions, stronger code-switching and offline speech where verified. It must not defer or replace the v1.0.0 minimum speech requirements. Neither release may claim voice functionality as complete until its own implementation and acceptance evidence passes.

The repository already contains an AI Mitra browser speech-recognition / speech-synthesis path, a native Android Capacitor bridge using Android SpeechRecognizer and TextToSpeech, just-in-time microphone permission, Android speech-service package visibility, locale-specific recognition requests, transcript bounding, Indic speech helpers and focused source-contract tests. The current Android recognizer and AI Mitra UI perform a single user-invoked utterance using the currently selected UI language. Automatic language detection and continuous multi-turn conversation are not implemented by this baseline. Device/provider availability and physical-device behaviour remain unverified.

## 2. v2.0.0 advanced user-facing scope

The v1.0.0 minimum is maintained in the all-140 release-scope document and includes user-invoked speech input, spoken replies where supported, transcript review/correction/cancellation, safe read-only navigation/search commands, visible listening state, microphone permission/disclosure and text fallback. This v2.0.0 scope extends those basics rather than moving them out of v1.0.0.

## 3. Advanced user-facing scope

AI Mitra will provide:
- Voice input and spoken replies alongside full text and manual alternatives; all three modes share the same account, assistant context, permissions, services, records and activity history.
- Two voice interaction styles: short, single-turn commands and an explicit continuous-conversation session with repeated conversational turns, turn-taking, interruption and user-controlled stop.
- Automatic spoken-language detection for each utterance, including confidence-aware handling of Bengali (bn-IN), Hindi (hi-IN) and English (en-IN), plus Bengali/English and Hindi/English code-switching. The currently selected language remains a user override/fallback, not a prerequisite for automatic detection.
- Bengali, Banglish, Hindi, Hinglish and English experiences. Banglish and Hinglish are transliterated/code-switched interaction styles, not separate speech-engine language packs.
- Tap-to-microphone as the default and initial activation method. Optional wake-word activation is a later, separately gated opt-in feature; it is not required for initial voice delivery.
- A sleep mode as a user-controlled quiet-hours experience: reduce non-urgent interruptions and apply user-selected notification/visual quiet preferences; preserve explicitly configured alarms or urgent alerts according to user settings. Sleep mode is not sleep tracking, health monitoring or permission for ambient recording. Microphone capture and wake-word detection are off in sleep mode by default.
- Visible microphone/listening state, transcript preview, correction, stop/cancel, retry and delete controls.
- Spoken response controls, including repeat, interruption and adjustable rate where supported.
- Navigation and low-risk workflow assistance through authenticated module contracts.
- Progressive onboarding that explains permissions, network use, local versus provider processing, limitations and how to stop or correct speech input.
- A limited, explicitly enumerated offline command set only after on-device language/model availability is verified.

## 4. Shared capability traceability

- Capability 01: Multilingual voice assistant.
- Capability 02: Bengali, Banglish, Hindi, Hinglish and English interface.
- Capability 03: Offline and online operating modes.
- Capability 04: AI-powered question-answering assistant.
- Capability 07: Speech-to-text and text-to-speech.
- Capability 09: Daily reminders and intelligent notifications (sleep-mode quiet-hours preferences must respect configured reminder rules).
- Capability 29: Voice Command Workflow Engine.
- AI-02: Voice-to-Action.
- SR-04 module mod_52: Voice Typing & Dictation.

Traceability is not acceptance. Each capability/module retains its own implementation, integration, evidence and formal acceptance status.

## 5. Architecture and delivery stages

### Stage A — Android speech foundation (existing partial implementation; acceptance pending)
- Verify Capacitor/WebView microphone permission lifecycle and the exact runtime permission prompt behaviour on supported Android versions.
- Maintain the narrowly scoped native Android speech bridge using Android SpeechRecognizer and TextToSpeech where Web Speech APIs are unavailable or unreliable.
- Request RECORD_AUDIO only after the user explicitly invokes voice input; support denial, revocation and permanent denial without blocking text use.
- Retain Android speech-recognition and TTS service package visibility where required.
- Prefer on-device recognition when supported and selected; clearly disclose when recognition may send audio to a remote recognition service.
- Stop capture promptly, destroy recognizer resources, and never run hidden or background listening.

### Stage B — Short commands and continuous conversation
- Keep short commands as the default one-shot interaction.
- Add an explicit foreground conversation session with a visible active state, clear start/stop controls, bounded per-turn recognition, configurable inactivity timeout, interruption and recovery after recognition errors.
- Do not implement continuous raw-audio streaming as an assumption: Android SpeechRecognizer implementations may terminate after a phrase and default providers may send audio remotely. Use repeated, separately bounded recognition turns or a separately reviewed streaming provider contract.
- Never continue listening after the user stops, leaves the session, revokes permission, enters sleep mode or the app loses the permitted foreground state.
- Every recognized turn returns to the same central assistant and typed intent/action safety pipeline used by text and manual modes.

### Stage C — Automatic language detection and multilingual speech
- Detect language per utterance through a replaceable detector/provider contract; return detected BCP-47 language, confidence and detection provenance.
- Prefer the detected language when confidence meets the tested threshold; when confidence is low or languages are mixed, ask the user to repeat or choose a language rather than silently guessing.
- Preserve an explicit user language override and remember it only according to the user's preference.
- Define tested BCP-47 locale mapping for bn-IN, hi-IN and en-IN; Banglish/Hinglish remain transliterated/code-switched interaction modes and must not be falsely represented as separate speech engines.
- Validate installed language packs and device/provider coverage before advertising offline recognition.
- Test Bengali script, Devanagari, Roman transliteration, mixed scripts, names, numerals, accents, noise, interruptions and low bandwidth.
- Preserve partial and final transcript distinction; cap input length safely and allow user correction.

### Stage D — Activation and sleep mode
- Tap-to-microphone is the default activation path and requires a clear user action and just-in-time permission.
- Optional wake-word activation is a future opt-in feature only after a threat model, platform feasibility review, on-device detection design, foreground/OS disclosure, battery testing, false-activation tests and an immediate disable control are approved. Do not upload ambient audio before an explicit wake event; do not promise wake-word availability when Android background-execution policy or the device cannot support it.
- Sleep mode is a quiet-hours preference state, not an audio-monitoring state. It may suppress non-urgent notifications and reduce visual interruption while preserving user-configured alarms and urgent alerts.
- Sleep mode disables microphone capture, continuous conversation and wake-word detection by default. Any future exception requires a separate explicit opt-in and privacy review.
- Sleep mode must not infer sleep, collect ambient sound, record snoring, monitor biometrics or claim health outcomes.

### Stage E — Voice command workflow
- Parse speech into a typed intent proposal; do not execute actions directly from raw transcripts.
- Allow safe read-only intents (help, search, open a named dashboard) only after intent resolution and authorization.
- Present exact details and obtain explicit confirmation for writes, sharing, reminders, financial actions, submissions, signatures, cancellations and other consequential operations.
- Voice recognition is never sufficient confirmation for a high-impact action.
- Enforce module-level authentication, authorization, validation, idempotency, audit and provider status contracts.
- Treat transcripts and all retrieved content as untrusted input; defend against prompt injection and accidental command activation.
- Report only verified outcomes; distinguish draft, pending, failed and provider-confirmed states.

### Stage F — Web parity and accessibility
- Keep a text-first and manual alternative for every voice workflow.
- Provide keyboard and screen-reader access, large controls, visible listening indicators, transcript review, stop/cancel and repeat controls.
- Add responsive web speech support through shared contracts after Android behaviour is stable.
- Do not rely on audio alone for status or critical information.

## 6. Privacy and safety requirements

- Just-in-time microphone permission; no hidden, continuous or background recording.
- Separate disclosure and retention rules for raw audio, temporary buffers, transcripts and derived assistant content.
- No raw audio or transcript in analytics, diagnostics or ordinary application logs.
- No model-training reuse by default.
- Explicit user choice before any audio upload or remote transcription; show provider, processing mode and retention policy when known.
- Clear deletion and expiry behaviour for temporary audio and transcripts.
- Voice commands cannot bypass module permissions or user confirmation.
- Ambiguous names, dates, amounts, account references and destinations must be repeated in readable text for confirmation.
- Continuous-conversation sessions must show a persistent, unambiguous listening indicator and provide immediate stop/cancel.
- Sleep mode must not enable microphone capture or wake-word detection by default.
- No voice biometrics, speaker identification, call recording or covert listening in this scope.

## 7. Acceptance gates

The v2.0.0 voice feature is not accepted until evidence on exact commits demonstrates:
1. Android runtime permission grant, deny, revoke and retry paths on supported API levels.
2. Speech recognition availability and graceful fallback when unavailable.
3. Speech synthesis availability, interruption and cleanup.
4. Short-command and multi-turn conversation tests, including stop, timeout, interruption, app backgrounding and permission revocation.
5. Automatic language detection with measured precision/recall and confidence thresholds for Bengali, Hindi, English and supported code-switch cases; low-confidence fallback and explicit override tests.
6. Locale coverage and measured recognition quality for all five interaction styles, with Banglish/Hinglish code-switch tests.
7. Transcript bounds, grapheme integrity, correction, cancellation and deletion.
8. On-device versus remote processing disclosure and network-transfer verification.
9. No background capture, no audio leakage to logs, and no unapproved retention.
10. Sleep-mode schedule, quiet notification, alarm/urgent-alert exceptions, and proof that microphone/wake-word capture remains off.
11. Wake-word feature, if later implemented, passes separate opt-in, on-device processing, false-activation, battery, foreground disclosure, disable and privacy tests.
12. Authorization and negative tests proving transcripts cannot invoke protected actions.
13. Explicit confirmation for all consequential actions, including changed-payload re-confirmation.
14. Unit, integration, Android instrumentation, accessibility, security/privacy, regression and physical-device evidence.
15. Voice/text/manual parity and truthful failure/provider-status reporting.

## 8. Explicit non-goals

- Default always-on wake-word listening or hidden ambient listening.
- Sleep tracking, snoring detection, biometric sleep monitoring or medical claims.
- Voice identity or biometric authentication.
- Call recording or ambient recording.
- Automatic payments, submissions, signatures, purchases or external messages from speech alone.
- Claiming offline speech support without installed model and device evidence.
- Claiming all languages or accents are supported based solely on locale labels.

## 9. Release and acceptance status

This document establishes the advanced v2.0.0 implementation target only. Basic v1.0.0 speech and safe voice-command requirements remain separately tracked in the all-140 release scope. This document does not grant formal acceptance to capabilities 01, 02, 03, 04, 07 or 29, AI-02, or mod_52. It does not authorize a provider integration, production audio processing, or public release. Record each item independently in the authoritative matrices after evidence passes. Existing native STT/TTS source and source-contract tests remain partial evidence only; automatic language detection, continuous conversation, wake-word activation and sleep mode are not accepted or claimed implemented by this specification update.

## 10. Technical reference

Android SpeechRecognizer requires RECORD_AUDIO, must be used on the main application thread, and must be destroyed when no longer needed. The default recognition implementation may stream audio to remote servers; it is not suitable for continuous recognition. On-device recognition availability must be checked and handled explicitly.

Reference: https://developer.android.com/reference/android/speech/SpeechRecognizer
