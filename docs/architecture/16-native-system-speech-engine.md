# Native system speech engine

Date: 2026-12-29

## Runtime design

AI Mitra prefers Android's installed system services through a small Capacitor bridge:
- Android `TextToSpeech` for speech output.
- Android `SpeechRecognizer` for speech input.
- The current UI passes a selected locale (English India, Bengali India or Hindi India); it does not yet automatically detect the spoken language.
- The native recognizer currently handles one user-invoked utterance per session. The AI Mitra UI offers tap-to-microphone activation and a one-shot transcript; a continuous multi-turn conversation session is not yet implemented.
- Browser Web Speech APIs remain the fallback for web builds and for Android devices where the system voice data is unavailable.

## Privacy and permission

- Microphone permission is requested only when the user starts speech recognition.
- The Android manifest declares `RECORD_AUDIO` and package visibility queries for speech-recognition and TTS services.
- Recognition is performed by the Android system recognition service; the app does not upload raw microphone audio to its own API.
- Android's configured recognition provider may have its own network, retention and privacy behavior. This integration does not claim offline recognition.
- Transcript text is returned to AI Mitra and follows its existing bounded query and sensitive-disclosure checks.
- Speech output uses the installed Android TTS service. No voice package is bundled or silently downloaded.

## Device and language support

Availability is device-dependent. Android may not have a voice or recognition model for every Indic locale. TTS checks `isLanguageAvailable`; STT requests the chosen BCP-47 locale and surfaces service errors. Bengali, Hindi and English are the currently selectable AI Mitra languages; broader Indic coverage requires UI language expansion and real-device validation. Banglish and Hinglish are code-switch/transliteration interaction styles, not independent speech engines.

## Planned interaction upgrades

The approved advanced voice target is documented in `docs/delivery/38-v2-voice-command-activation.md`:
- Short commands plus explicit, user-controlled continuous multi-turn conversation.
- Automatic per-utterance language detection with confidence-aware fallback and user override.
- Tap-to-microphone as the initial activation method; optional wake-word activation only as a later opt-in feature after separate privacy, OS and battery gates.
- Sleep mode as quiet-hours behaviour; microphone capture and wake-word detection remain off by default in sleep mode.

These are planned upgrades, not capabilities of the current bridge. The bridge must not be described as always-on, continuous, offline or multilingual-auto-detect until the relevant implementation and device evidence exists.

## Verification boundary

A source-contract test checks native service use, permission request, plugin registration, locale propagation and browser fallback. This is not evidence of successful audio capture, transcription accuracy, voice quality, automatic language detection, continuous-conversation behaviour, offline operation or compatibility across Android OEMs. Those require Android build/CI and physical-device tests with representative Indic utterances and installed language data.
