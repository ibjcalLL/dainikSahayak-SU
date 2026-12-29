import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { DEFAULT_DASHBOARD_PREFERENCES, readDashboardPreferences, validateDashboardPreferences, writeDashboardPreferences } from "../src/dashboardPreferences.ts";
const defaults = { ...DEFAULT_DASHBOARD_PREFERENCES };
assert.deepEqual(validateDashboardPreferences(null), defaults);
assert.deepEqual(validateDashboardPreferences([]), defaults);
assert.deepEqual(validateDashboardPreferences({ language: "বাংলা", textScale: 1.26 }), { language: "বাংলা", textScale: 1.3 });
assert.deepEqual(validateDashboardPreferences({ language: "English", textScale: 1.96 }), { language: "English", textScale: 2.0 });
assert.deepEqual(validateDashboardPreferences({ language: "English", textScale: 2.5 }), { language: "English", textScale: 2.0 });
assert.deepEqual(validateDashboardPreferences({ language: "unknown", textScale: 0.1 }), { language: "English", textScale: 0.9 });
assert.deepEqual(validateDashboardPreferences({ language: "हिन्दी", textScale: Number.NaN }), { language: "हिन्दी", textScale: 1 });
let getterCalls = 0;
const accessor = Object.defineProperty({}, "language", { enumerable: true, get() { getterCalls += 1; return "বাংলা"; } });
assert.deepEqual(validateDashboardPreferences(accessor), defaults);
assert.equal(getterCalls, 0, "preference validation must not invoke getters");
const inherited = Object.create({ language: "বাংলা" }); inherited.textScale = 1.2;
assert.deepEqual(validateDashboardPreferences(inherited), defaults);
assert.deepEqual(validateDashboardPreferences({ language: "English", textScale: 1, unexpected: true }), defaults);
const symbolDecorated = { language: "English", textScale: 1, [Symbol("extra")]: true };
assert.deepEqual(validateDashboardPreferences(symbolDecorated), defaults);
const throwingProxy = new Proxy({}, { ownKeys() { throw new Error("hostile proxy"); } });
assert.deepEqual(validateDashboardPreferences(throwingProxy), defaults);
const storageValues = new Map();
Object.defineProperty(globalThis, "localStorage", { configurable: true, value: {
  getItem(key) { return storageValues.get(key) ?? null; },
  setItem(key, value) { storageValues.set(key, value); }
}});
assert.equal(writeDashboardPreferences({ language: "Banglish", textScale: 1.14 }), true);
assert.deepEqual(readDashboardPreferences(), { language: "Banglish", textScale: 1.1 });
storageValues.set("dainik-sahayak-dashboard-preferences", "{bad json");
assert.deepEqual(readDashboardPreferences(), defaults);
delete globalThis.localStorage;
console.log("Dashboard preferences: hostile-input and persistence assertions passed.");

assert.equal(writeDashboardPreferences(defaults), false,
  "preference writes must report failure when browser storage is unavailable");
console.log("PASS: dashboard preference writes report unavailable storage accurately");
assert.match(readFileSync(new URL("../src/App.tsx", import.meta.url), "utf8"), /Math\.min\(2\.0, Math\.round\(\(value \+ 0\.1\) \* 10\) \/ 10\)/, "accessible text-size control must allow 200 percent scaling");
