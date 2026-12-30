import { readFileSync } from "node:fs";
import assert from "node:assert/strict";

const app = readFileSync("src/App.tsx", "utf8");
const html = readFileSync("index.html", "utf8");
const network = readFileSync("src/networkProfile.ts", "utf8");
const serviceSearch = readFileSync("src/ServiceSearch.tsx", "utf8");
const aiMitra = readFileSync("src/AiMitra.tsx", "utf8");
const assistantQuery = readFileSync("src/assistantQuery.ts", "utf8");
const assistantFailure = readFileSync("src/assistantFailure.ts", "utf8");
const assistantFailureTest = readFileSync("scripts/assistant-failure-test.mjs", "utf8");
const boundedResponse = readFileSync("src/boundedResponse.ts", "utf8");
const schoolTransfer = readFileSync("src/SchoolTransferRequest.tsx", "utf8");
const cataloguePayload = readFileSync("src/cataloguePayload.ts", "utf8");
const brandMark = readFileSync("public/brand/dainik-sahayak-mark.svg", "utf8");
const brandWordmark = readFileSync("public/brand/dainik-sahayak-wordmark.svg", "utf8");
const taskStore = readFileSync("src/taskStore.ts", "utf8");
const taskStoreTest = readFileSync("scripts/task-store-validation-test.mjs", "utf8");
const dashboardPreferences = readFileSync("src/dashboardPreferences.ts", "utf8");
const dashboardPreferencesTest = readFileSync("scripts/dashboard-preferences-test.mjs", "utf8");
const checks = [
  ["dashboard preference validation uses own data descriptors and rejects accessors", dashboardPreferences.includes("Reflect.ownKeys(value)") && dashboardPreferences.includes("Object.getOwnPropertyDescriptor(value, key)") && dashboardPreferences.includes('!("value" in descriptor)')],
  ["dashboard preference validation has hostile-input and persistence regression coverage", dashboardPreferencesTest.includes("getterCalls") && dashboardPreferencesTest.includes("throwingProxy") && dashboardPreferencesTest.includes("readDashboardPreferences")],
  ["all five product language choices exist", ["English:", '"বাংলা":', "Banglish:", '"हिन्दी":', "Hinglish:"].every((token) => app.includes(token))],
  ["selected language updates document language", app.includes("document.documentElement.lang = languageTag[language]")],
  ["accessible text scaling has bounded increase and decrease controls", app.includes("setTextScale") && app.includes("Math.max(0.9") && app.includes("Math.min(2.0")],
  ["text scaling is exposed with accessible labels and live percentage", app.includes("Decrease text size") && app.includes("Increase text size") && app.includes('aria-live="polite"')],
  ["global dashboard hero and primary navigation landmarks exist", app.includes("global-hero") && app.includes("dashboard-nav")],
  ["approved lotus-and-human brand mark is used in the app header", app.includes('src="/brand/dainik-sahayak-mark.svg"') && app.includes("দৈনিক সহায়ক")],
  ["brand mark has accessible SVG title and description", brandMark.includes("<title") && brandMark.includes("<desc")],
  ["bilingual master wordmark includes Hindi and English brand names", brandWordmark.includes("दैनिक सहायक") && brandWordmark.includes("DAINIK") && brandWordmark.includes("DAILY HELPER")],
  ["master wordmark has accessible SVG title and description", brandWordmark.includes("<title") && brandWordmark.includes("<desc")],
  ["SVG brand favicon is declared in the HTML shell", html.includes('rel="icon" type="image/svg+xml" href="/brand/dainik-sahayak-mark.svg"')],
  ["low-bandwidth helper detects offline, save-data and slow connection hints", network.includes("navigatorLike.onLine === false") && network.includes("connection?.saveData === true") && network.includes('effectiveType === "slow-2g"') && network.includes('effectiveType === "2g"') && network.includes('effectiveType === "3g"')],
  ["dashboard reports the current network profile through the shared subscription", app.includes("subscribeNetworkProfile") && app.includes("networkProfile.label")],
  ["catalogue search receives live network profile", app.includes('<ServiceSearch networkProfile={networkProfile} language={languageTag[language] as "en"')],
  ["offline catalogue search is blocked with a clear message", serviceSearch.includes('networkProfile.label === "offline"') && serviceSearch.includes("Reconnect to search the live service catalogue")],
  ["unified catalogue request respects reduced-data policy", serviceSearch.includes("lowDataRequestInit(networkProfile)") && serviceSearch.includes("/api/v1/catalog/search")],
  ["catalogue search uses shared same-origin JSON request policy", serviceSearch.includes("lowDataRequestInit(networkProfile)") && network.includes('credentials: "same-origin"') && network.includes('Accept: "application/json"') && network.includes('cache: "default"')],
  ["unified catalogue API payloads are validated and bounded before rendering", serviceSearch.includes("parseUnifiedCataloguePayload(payload)") && cataloguePayload.includes("payload.results.length > 100") && cataloguePayload.includes("invalid pagination metadata")],
  ["catalogue search aborts in-flight requests when the query changes", serviceSearch.includes("activeRequest.current?.abort()") && serviceSearch.includes("function updateQuery(value: string)")],
  ["catalogue search aborts in-flight requests when the component unmounts", serviceSearch.includes("useEffect(() => () =>") && serviceSearch.includes("activeRequest.current?.abort()")],
  ["catalogue search ignores stale responses and suppresses abort errors", serviceSearch.includes("sequence !== requestSequence.current") && serviceSearch.includes("controller.signal.aborted")],
  ["catalogue search input has native search semantics and bounded accessible guidance", serviceSearch.includes('type="search"') && serviceSearch.includes("required minLength={2}") && serviceSearch.includes('aria-describedby="service-search-help"') && serviceSearch.includes("maxLength={100}")],
  ["catalogue search offers an accessible clear action that resets stale state", serviceSearch.includes("aria-label={copy.clear}") && serviceSearch.includes('onClick={() => updateQuery("")}')],
  ["catalogue search announces result counts after a successful search", serviceSearch.includes("{copy.resultCount} {results.length}") && serviceSearch.includes('aria-live="polite"')],
  ["service search English fallback contains no unresolved copy placeholders", !serviceSearch.match(/en:\s*\{[^}]*\{copy\./s)],
  ["service search supports all five approved interface languages", serviceSearch.includes('"bn-Latn"') && serviceSearch.includes('"hi-Latn"') && serviceSearch.includes("searchCopy[language]") && app.includes('language={languageTag[language] as "en" | "bn"')],
  ["catalogue search exposes busy and progress state accessibly", serviceSearch.includes("aria-busy={loading}") && serviceSearch.includes('role="status" aria-live="polite">{copy.progress}')],
  ["AI Mitra validates catalogue responses before rendering", aiMitra.includes("parseServiceSearchPayload(payload)")],
  ["AI Mitra bounds response bytes and handles malformed JSON safely", aiMitra.includes("readBoundedResponseText(response, 65536)") && boundedResponse.includes("bytesRead > maxBytes") && aiMitra.includes("JSON.parse(responseBody)") && aiMitra.includes("Catalogue response was not valid JSON")],
  ["AI Mitra cancels previous catalogue requests and on unmount", aiMitra.includes("activeRequest.current?.abort()") && aiMitra.includes("useEffect(() => () =>")],
  ["AI Mitra suppresses stale and aborted request results", aiMitra.includes("sequence !== requestSequence.current") && assistantFailure.includes('caught.name === "AbortError"') && assistantFailureTest.includes("user cancellation must remain silent")],
  ["AI Mitra query edits cancel pending requests and clear stale state", aiMitra.includes("function updateQuery(value: string)") && aiMitra.includes("setResults([])") && aiMitra.includes("onChange={event => updateQuery(event.target.value)}")],
  ["AI Mitra query input is bounded by grapheme-aware validation and has accessible guidance", aiMitra.includes("maxLength={1200} minLength={2} required") && aiMitra.includes('aria-describedby="ai-mitra-boundary"') && aiMitra.includes("aria-busy={busy}") && (aiMitra.includes("normalizeAssistantQuery(query)") || aiMitra.includes("normalizeAssistantQuery(commandOverride ?? query)")) && assistantQuery.includes("MAX_ASSISTANT_QUERY_LENGTH = 100") && assistantQuery.includes("segmentGraphemes(normalized).length")],
  ["AI Mitra catalogue requests have a bounded timeout", aiMitra.includes("AbortSignal.timeout(15000)") && aiMitra.includes("AbortSignal.any([controller.signal")],
  ["AI Mitra delegates cancellation, timeout and network failure handling to a tested failure resolver", aiMitra.includes("resolveAssistantFailureReply(caught, term, language, copy.unavailable)") && assistantFailure.includes('caught.name === "AbortError"') && assistantFailure.includes('caught.name === "TimeoutError"') && assistantFailure.includes("caught instanceof TypeError") && assistantFailureTest.includes("AbortError") && assistantFailureTest.includes("TimeoutError") && assistantFailureTest.includes("TypeError") && assistantFailureTest.includes("HTTP/API errors")],
  ["AI Mitra resets localized conversation status and aborts work on language change", aiMitra.includes("}, [language]);") && aiMitra.includes("setReply(messages[language].intro)") && aiMitra.includes('setResults([]);\n    setReply(messages[language].intro)') && aiMitra.includes("activeRequest.current?.abort()")],
  ["local task reads validate stored records before returning them", taskStore.includes("isValidLocalTaskCollection(saved)") && taskStore.includes("Saved local tasks are invalid or damaged")],
  ["local task writes enforce record and payload limits", taskStore.includes("MAX_TASKS = 500") && taskStore.includes("MAX_TITLE_LENGTH = 240") && taskStore.includes("validateTasks(tasks)")],
  ["local task records reject control characters before storage or display", taskStore.includes('"value" in title && title.enumerable') && taskStore.includes("!/[\\p{Cc}\\p{Cf}]/u.test(title.value)")],
  ["persisted sync failure messages reject control characters", taskStore.includes("item.lastError.length <= 240 && !/[\\p{Cc}\\p{Cf}]/u.test(item.lastError)")],
  ["offline task and outbox validators have direct regression coverage", taskStoreTest.includes("isValidLocalTaskCollection") && taskStoreTest.includes("sparse local task collections are rejected") && taskStoreTest.includes("isValidSyncQueue") && taskStoreTest.includes("control characters are rejected")],
  ["IndexedDB version changes close stale connections", taskStore.includes("database.onversionchange = () => database.close()")],
  ["IndexedDB blocked upgrades expose a recoverable error", taskStore.includes("request.onblocked")],
  ["offline sync outbox persists idempotency keys and bounded operations", taskStore.includes("OUTBOX_KEY") && taskStore.includes("crypto.randomUUID") && taskStore.includes("MAX_OUTBOX_ITEMS = 1000")],
  ["offline sync retries use capped exponential backoff", taskStore.includes("calculateSyncRetryDelay(attempts)") && taskStore.includes("export function calculateSyncRetryDelay") && taskStore.includes("2 ** Math.min(attempts - 1, 12)") && taskStore.includes("recordSyncFailure")],
  ["offline replay selects only due operations in stable order with a bounded batch", taskStore.includes("readDueSyncOperations") && taskStore.includes(".filter(operation => operation.deadLetteredAt == null && operation.nextAttemptAt <= now)") && taskStore.includes(".sort((left, right) => left.createdAt - right.createdAt") && taskStore.includes("left.idempotencyKey.localeCompare(right.idempotencyKey)") && taskStore.includes("limit > 1000")],
  ["sync operations are acknowledged only by explicit idempotency key", taskStore.includes("acknowledgeSyncOperation") && taskStore.includes("item.idempotencyKey !== idempotencyKey")],
  ["offline sync queue validates records before replay", taskStore.includes("readPendingSyncOperations") && taskStore.includes("isValidSyncQueue(saved)") && taskStore.includes("Reflect.ownKeys(value)") && taskStore.includes('Object.getOwnPropertyDescriptor(value, String(index))') && taskStore.includes("operations.push(descriptor.value)")],
  ["offline sync change batches validate array and record descriptors before reading fields", taskStore.includes("function normalizeTaskSyncChanges(value: unknown)") && taskStore.includes("Object.getOwnPropertyDescriptor(value, String(index))") && taskStore.includes("Object.getOwnPropertyDescriptors(record)") && taskStore.includes("const normalizedChanges = normalizeTaskSyncChanges(changes)")],
  ["offline sync change batch regression tests reject accessor, custom, symbol and inherited data without invoking getters", taskStoreTest.includes("accessor-backed change array slots are rejected") && taskStoreTest.includes("change batch validation never invokes array-slot getters") && taskStoreTest.includes("change batch validation never invokes record getters") && taskStoreTest.includes("custom change array properties are rejected") && taskStoreTest.includes("symbol-keyed change record fields are rejected") && taskStoreTest.includes("inherited change record fields are rejected")],
  ["MOD_22 school transfer request form is mounted in the dashboard", app.includes('import SchoolTransferRequest from "./SchoolTransferRequest"') && app.includes("<SchoolTransferRequest />")],
  ["MOD_22 school transfer request exposes accessible labels and editable output", schoolTransfer.includes('aria-labelledby="school-transfer-title"') && schoolTransfer.includes('aria-label="Editable school transfer request draft"') && schoolTransfer.includes('aria-live="polite"')],
  ["MOD_22 school transfer request clearly disclaims certificate issuance", schoolTransfer.includes("does not issue a Transfer Certificate") && schoolTransfer.includes("Not saved · Not submitted")],
  ["main application exposes selected language", app.includes('<main id="main-content" className="app-shell" lang={languageTag[language]}')],
  ["task input exposes selected language", app.includes('id="task-entry" lang={languageTag[language]}')],
  ["connection changes expose a polite live status", app.includes('role="status" aria-live="polite" aria-atomic="true"')],
  ["task completion summary exposes polite live updates", app.includes('<strong aria-live="polite" aria-atomic="true">{completedCount}')],
  ["admin profile remains inactive", app.includes("Not activated · No privileges") && app.includes('disabled aria-disabled="true"')],
  ["admin login is explicitly unavailable", app.includes("Admin login unavailable in prototype")],
  ["prototype uses synthetic demonstration label", app.includes("SYNTHETIC DEMO")],
  ["owner attribution is present", app.includes("App Owner: Dr. Patitpaban Pal") && app.includes("Developed by: Owner")],
  ["HTML declares UTF-8", html.includes('charset="UTF-8"')],
  ["HTML includes responsive viewport", html.includes('name="viewport"')],
  ["application root exists", html.includes('id="root"')]
];

let failures = 0;
for (const [name, passed] of checks) {
  if (passed) console.log(`PASS ${name}`);
  else {
    failures += 1;
    console.error(`FAIL ${name}`);
  }
}

assert.equal(failures, 0, `${failures} prototype integrity check(s) failed`);
console.log(`Result: ${checks.length}/${checks.length} prototype integrity checks passed.`);
console.log("NOTE: Static source checks only; they do not replace browser, security, accessibility, or Android runtime testing.");
