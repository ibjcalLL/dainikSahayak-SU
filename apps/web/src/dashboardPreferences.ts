export type DashboardLanguage = "English" | "বাংলা" | "Banglish" | "हिन्दी" | "Hinglish";

export type DashboardPreferences = {
  language: DashboardLanguage;
  textScale: number;
};

const STORAGE_KEY = "dainik-sahayak-dashboard-preferences";
const LANGUAGES: DashboardLanguage[] = ["English", "বাংলা", "Banglish", "हिन्दी", "Hinglish"];

export const DEFAULT_DASHBOARD_PREFERENCES: DashboardPreferences = {
  language: "English",
  textScale: 1
};

export function validateDashboardPreferences(value: unknown): DashboardPreferences {
  if (!value || typeof value !== "object" || Array.isArray(value)) {
    return { ...DEFAULT_DASHBOARD_PREFERENCES };
  }
  const candidate = value as Record<string, unknown>;
  const language = LANGUAGES.includes(candidate.language as DashboardLanguage)
    ? candidate.language as DashboardLanguage
    : DEFAULT_DASHBOARD_PREFERENCES.language;
  const rawScale = candidate.textScale;
  const textScale = typeof rawScale === "number" && Number.isFinite(rawScale)
    ? Math.min(1.3, Math.max(0.9, Math.round(rawScale * 10) / 10))
    : DEFAULT_DASHBOARD_PREFERENCES.textScale;
  return { language, textScale };
}

export function readDashboardPreferences(): DashboardPreferences {
  try {
    const raw = globalThis.localStorage?.getItem(STORAGE_KEY);
    if (!raw) return { ...DEFAULT_DASHBOARD_PREFERENCES };
    return validateDashboardPreferences(JSON.parse(raw));
  } catch {
    return { ...DEFAULT_DASHBOARD_PREFERENCES };
  }
}

export function writeDashboardPreferences(value: DashboardPreferences): boolean {
  try {
    const safe = validateDashboardPreferences(value);
    globalThis.localStorage?.setItem(STORAGE_KEY, JSON.stringify(safe));
    return true;
  } catch {
    return false;
  }
}
