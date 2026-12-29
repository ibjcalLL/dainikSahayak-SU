# Native system speech engine

Date: 2026-12-29

## Runtime design
AI Mitra now prefers Android's installed system services through a small Capacitor bridge:
- Android `TextToSpeech` for speech output.
- Android `SpeechRecognizer` for speech input.
- The selected locale is passed through from AI Mitra (English India, Bengali India and Hindi India in the current UI).
- Browser Web Speech APIs remain the fallback for web builds and for Android devices where the system voice data is unavailable.

## Privacy and permission
- Microphone permission is requested only when the user starts speech recognition.
- Recognition is performed by the Android system recognition service; the app does not upload raw microphone audio to its own API.
- Android's configured recognition provider may have its own network, retention and privacy behavior. This integration does not claim offline recognition.
- Transcript text is returned to AI Mitra and follows its existing bounded query and sensitive-disclosure checks.
- Speech output uses the installed Android TTS service. No voice package is bundled or silently downloaded.

## Device and language support
Availability is device-dependent. Android may not have a voice or recognition model for every Indic locale. TTS checks `isLanguageAvailable`; STT requests the chosen BCP-47 locale and surfaces service errors. Bengali, Hindi and English are the currently selectable AI Mitra languages; broader Indic coverage requires UI language expansion and real-device validation.

## Verification boundary
A source-contract test checks native service use, permission request, plugin registration, locale propagation and browser fallback. This is not evidence of successful audio capture, transcription accuracy, voice quality, offline operation or compatibility across Android OEMs. Those require Android build/CI and physical-device tests with representative Indic utterances and installed language data.
