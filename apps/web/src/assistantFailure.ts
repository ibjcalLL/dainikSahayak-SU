import { resolveOfflineAssistantReply, type OfflineAssistantLanguage } from "./offlineAssistant.ts";

export function resolveAssistantFailureReply(
  caught: unknown,
  query: string,
  language: OfflineAssistantLanguage,
  unavailableReply: string,
): string | null {
  if (caught instanceof Error && caught.name === "AbortError") return null;
  if (caught instanceof Error && caught.name === "TimeoutError" || caught instanceof TypeError) {
    return resolveOfflineAssistantReply(query, language);
  }
  return unavailableReply;
}
