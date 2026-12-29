import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const java = await readFile(new URL("../android/app/src/main/java/in/dainiksahayak/supremeultra/SystemSpeechEnginePlugin.java", import.meta.url), "utf8");
const activity = await readFile(new URL("../android/app/src/main/java/in/dainiksahayak/supremeultra/MainActivity.java", import.meta.url), "utf8");
const manifest = await readFile(new URL("../android/app/src/main/AndroidManifest.xml", import.meta.url), "utf8");
const bridge = await readFile(new URL("../src/systemSpeech.ts", import.meta.url), "utf8");
const mitra = await readFile(new URL("../src/AiMitra.tsx", import.meta.url), "utf8");

assert.match(java, /TextToSpeech/);
assert.match(java, /SpeechRecognizer/);
assert.match(java, /requestPermissionForAlias\("microphone"/);
assert.match(java, /RecognizerIntent\.EXTRA_LANGUAGE/);
assert.match(java, /isLanguageAvailable/);
assert.match(java, /MAX|12000/);
assert.match(activity, /registerPlugin\(SystemSpeechEnginePlugin\.class\)/);
assert.match(manifest, /android\.permission\.RECORD_AUDIO/);
assert.match(bridge, /registerPlugin<NativeSpeechPlugin>\("SystemSpeechEngine"\)/);
assert.match(mitra, /hasNativeSystemSpeech\(\)/);\nassert.match(mitra, /getInterfaceLocale\(language\)/);\nassert.match(mitra, /getSpeechRecognitionLocale\(language\)/);
assert.match(mitra, /nativeListen\(getSpeechRecognitionLocale\(language\)\)/);
assert.match(mitra, /nativeSpeak\(reply, getSpeechRecognitionLocale\(language\)\)/);
console.log("PASS: Android TextToSpeech/SpeechRecognizer bridge, runtime registration, microphone permission and AI Mitra native-first fallback contract.");
