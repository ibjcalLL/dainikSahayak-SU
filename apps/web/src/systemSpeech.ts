import { registerPlugin, Capacitor } from "@capacitor/core";

type SpeechResult = { transcript: string; language: string; engine: string };
type SpeakResult = { spoken: boolean; reason?: string; engine?: string; language?: string };

type NativeSpeechPlugin = {
  listen(options: { language: string }): Promise<SpeechResult>;
  stopListening(): Promise<void>;
  speak(options: { text: string; language: string }): Promise<SpeakResult>;
  stopSpeaking(): Promise<void>;
};

const nativeSpeech = registerPlugin<NativeSpeechPlugin>("SystemSpeechEngine");

export function hasNativeSystemSpeech(): boolean {
  return Capacitor.isNativePlatform();
}

export async function nativeListen(language: string): Promise<string> {
  const result = await nativeSpeech.listen({ language });
  return result.transcript;
}

export async function nativeStopListening(): Promise<void> {
  await nativeSpeech.stopListening();
}

export async function nativeSpeak(text: string, language: string): Promise<boolean> {
  const result = await nativeSpeech.speak({ text, language });
  return result.spoken;
}

export async function nativeStopSpeaking(): Promise<void> {
  await nativeSpeech.stopSpeaking();
}
