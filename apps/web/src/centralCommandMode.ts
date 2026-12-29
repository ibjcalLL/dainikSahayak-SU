export type CentralCommandMode = "voice" | "text" | "manual";
const STORAGE_KEY = "dainik-sahayak-central-command-mode";
export const DEFAULT_CENTRAL_COMMAND_MODE: CentralCommandMode = "voice";
export function validateCentralCommandMode(value: unknown): CentralCommandMode {
  return value === "voice" || value === "text" || value === "manual" ? value : DEFAULT_CENTRAL_COMMAND_MODE;
}
export function readCentralCommandMode(): CentralCommandMode {
  try { return validateCentralCommandMode(globalThis.localStorage?.getItem(STORAGE_KEY)); }
  catch { return DEFAULT_CENTRAL_COMMAND_MODE; }
}
export function writeCentralCommandMode(value: unknown): boolean {
  try {
    const storage = globalThis.localStorage;
    if (!storage || typeof storage.setItem !== "function") return false;
    storage.setItem(STORAGE_KEY, validateCentralCommandMode(value));
    return true;
  } catch { return false; }
}
