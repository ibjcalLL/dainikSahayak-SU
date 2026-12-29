export type DashboardLanguage = "English" | "বাংলা" | "Banglish" | "हिन्दी" | "Hinglish";
export type DashboardPreferences = { language: DashboardLanguage; textScale: number; };
const STORAGE_KEY = "dainik-sahayak-dashboard-preferences";
const LANGUAGES: DashboardLanguage[] = ["English", "বাংলা", "Banglish", "हिन्दी", "Hinglish"];
const ALLOWED_KEYS = new Set(["language", "textScale"]);
export const DEFAULT_DASHBOARD_PREFERENCES: DashboardPreferences = { language: "English", textScale: 1 };

function readPlainDataRecord(value: unknown): Record<string, unknown> | null {
  if (!value || typeof value !== "object" || Array.isArray(value)) return null;
  try {
    const prototype = Object.getPrototypeOf(value);
    if (prototype !== Object.prototype && prototype !== null) return null;
    const keys = Reflect.ownKeys(value);
    if (keys.some((key) => typeof key !== "string" || !ALLOWED_KEYS.has(key))) return null;
    const result: Record<string, unknown> = Object.create(null);
    for (const key of keys as string[]) {
      const descriptor = Object.getOwnPropertyDescriptor(value, key);
      if (!descriptor || !descriptor.enumerable || !("value" in descriptor)) return null;
      result[key] = descriptor.value;
    }
    return result;
  } catch { return null; }
}

export function validateDashboardPreferences(value: unknown): DashboardPreferences {
  const candidate = readPlainDataRecord(value);
  if (!candidate) return { ...DEFAULT_DASHBOARD_PREFERENCES };
  const language = LANGUAGES.includes(candidate.language as DashboardLanguage)
    ? candidate.language as DashboardLanguage : DEFAULT_DASHBOARD_PREFERENCES.language;
  const rawScale = candidate.textScale;
  const textScale = typeof rawScale === "number" && Number.isFinite(rawScale)
    ? Math.min(2.0, Math.max(0.9, Math.round(rawScale * 10) / 10))
    : DEFAULT_DASHBOARD_PREFERENCES.textScale;
  return { language, textScale };
}
export function readDashboardPreferences(): DashboardPreferences {
  try {
    const raw = globalThis.localStorage?.getItem(STORAGE_KEY);
    if (!raw) return { ...DEFAULT_DASHBOARD_PREFERENCES };
    return validateDashboardPreferences(JSON.parse(raw));
  } catch { return { ...DEFAULT_DASHBOARD_PREFERENCES }; }
}
export function writeDashboardPreferences(value: DashboardPreferences): boolean {
  try {
    const storage = globalThis.localStorage;
    if (!storage || typeof storage.setItem !== "function") return false;
    const safe = validateDashboardPreferences(value);
    storage.setItem(STORAGE_KEY, JSON.stringify(safe));
    return true;
  } catch { return false; }
}
