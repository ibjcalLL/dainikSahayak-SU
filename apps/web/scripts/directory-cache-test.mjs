import assert from "node:assert/strict";
import { DIRECTORY_CACHE_KEY, DIRECTORY_CACHE_MAX_AGE_MS, readDirectoryCache, writeDirectoryCache } from "../src/directoryCache.ts";

class MemoryStorage {
  values = new Map();
  getItem(key) { return this.values.get(key) ?? null; }
  setItem(key, value) { this.values.set(key, value); }
}

const modules = [{ module_code: "mod_06", display_name: "Resume Builder", lifecycle_status: "in_development" }];
const capabilities = [{ capability_id: "13", display_name: "Search across services", lifecycle_status: "in_development" }];
const storage = new MemoryStorage();
assert.equal(writeDirectoryCache(storage, modules, capabilities, 1000), true);
const fresh = readDirectoryCache(storage, 2000);
assert.deepEqual(fresh?.modules, modules);
assert.deepEqual(fresh?.capabilities, capabilities);
assert.equal(fresh?.stale, true);
assert.equal(readDirectoryCache(storage, 1000 + DIRECTORY_CACHE_MAX_AGE_MS + 1), null);
assert.equal(writeDirectoryCache(storage, [{ ...modules[0], module_code: "invalid" }], capabilities, 1000), false);
assert.equal(readDirectoryCache({ getItem: () => "{bad json}", setItem() {} }, 2000), null);
assert.equal(readDirectoryCache({ getItem: () => JSON.stringify({ version: 2, fetchedAt: 1000, modules, capabilities }), setItem() {} }, 2000), null);
assert.equal(readDirectoryCache({ getItem: () => JSON.stringify({ version: 1, fetchedAt: 9999999, modules, capabilities }), setItem() {} }, 2000), null);
assert.equal(readDirectoryCache({ getItem: () => "x".repeat(262145), setItem() {} }, 2000), null);
assert.equal(writeDirectoryCache({ getItem: () => null, setItem() { throw new Error("quota"); } }, modules, capabilities, 1000), false);
assert.equal(readDirectoryCache({ getItem() { throw new Error("blocked"); }, setItem() {} }, 2000), null);
assert.equal(readDirectoryCache(storage, -1), null);
assert.equal(storage.getItem(DIRECTORY_CACHE_KEY) !== null, true);

console.log("PASS: 12 offline directory cache validation and resilience checks");
