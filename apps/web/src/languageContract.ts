export const SUPPORTED_INTERFACE_LANGUAGES = [
  "English",
  "বাংলা",
  "Banglish",
  "हिन्दी",
  "Hinglish"
] as const;

export type SupportedInterfaceLanguage = (typeof SUPPORTED_INTERFACE_LANGUAGES)[number];

type LanguageContract = {
  interfaceLocale: string;
  speechRecognitionLocale: string;
};

const languageContracts: Record<SupportedInterfaceLanguage, LanguageContract> = {
  English: { interfaceLocale: "en", speechRecognitionLocale: "en-IN" },
  "বাংলা": { interfaceLocale: "bn", speechRecognitionLocale: "bn-IN" },
  Banglish: { interfaceLocale: "en", speechRecognitionLocale: "bn-IN" },
  "हिन्दी": { interfaceLocale: "hi", speechRecognitionLocale: "hi-IN" },
  Hinglish: { interfaceLocale: "en", speechRecognitionLocale: "hi-IN" }
};

export function getInterfaceLocale(language: string): string {
  return languageContracts[language as SupportedInterfaceLanguage]?.interfaceLocale ?? "en";
}

export function getSpeechRecognitionLocale(language: string): string {
  return languageContracts[language as SupportedInterfaceLanguage]?.speechRecognitionLocale ?? "en-IN";
}
