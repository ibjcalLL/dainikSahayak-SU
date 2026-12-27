import { parseCapabilityDirectoryPayload, parseModuleDirectoryPayload, type DirectoryCapability, type DirectoryModule } from "./directoryPayload.ts";

export const DIRECTORY_CACHE_KEY = "dainik-sahayak-directory-v1";
export const DIRECTORY_CACHE_MAX_AGE_MS = 30 * 24 * 60 * 60 * 1000;

export type DirectorySnapshot = {
  modules: DirectoryModule[];
  capabilities: DirectoryCapability[];
  fetchedAt: number;
  stale: boolean;
};

type StorageLike = Pick<Storage, "getItem" | "setItem">;

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

/** Read a validated public catalogue snapshot for offline directory browsing. */
export function readDirectoryCache(
  storage: StorageLike,
  now = Date.now(),
): DirectorySnapshot | null {
  if (!Number.isSafeInteger(now) || now < 0 || now > 8640000000000000) return null;
  let raw: string | null;
  try { raw = storage.getItem(DIRECTORY_CACHE_KEY); } catch { return null; }
  if (!raw || raw.length > 262144) return null;
  try {
    const value: unknown = JSON.parse(raw);
    if (!isRecord(value)
      || Object.keys(value).some(key => !["version", "fetchedAt", "modules", "capabilities"].includes(key))
      || value.version !== 1
      || !Number.isSafeInteger(value.fetchedAt)
      || Number(value.fetchedAt) < 0
      || Number(value.fetchedAt) > now + 300000
      || now - Number(value.fetchedAt) > DIRECTORY_CACHE_MAX_AGE_MS) return null;
    const modules = parseModuleDirectoryPayload({ modules: value.modules });
    const capabilities = parseCapabilityDirectoryPayload({ capabilities: value.capabilities });
    return { modules, capabilities, fetchedAt: Number(value.fetchedAt), stale: true };
  } catch {
    return null;
  }
}

/** Persist only schema-validated public catalogue data; never cache personal records. */
export function writeDirectoryCache(
  storage: StorageLike,
  modules: unknown,
  capabilities: unknown,
  now = Date.now(),
): boolean {
  if (!Number.isSafeInteger(now) || now < 0 || now > 8640000000000000) return false;
  try {
    const safeModules = parseModuleDirectoryPayload({ modules });
    const safeCapabilities = parseCapabilityDirectoryPayload({ capabilities });
    const envelope = JSON.stringify({ version: 1, fetchedAt: now, modules: safeModules, capabilities: safeCapabilities });
    if (envelope.length > 262144) return false;
    storage.setItem(DIRECTORY_CACHE_KEY, envelope);
    return true;
  } catch {
    return false;
  }
}
