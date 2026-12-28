import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";

const path = fileURLToPath(new URL("../../../docs/platform/03-shared-api-and-event-contract-standards.md", import.meta.url));
const source = await readFile(path, "utf8");
assert.match(source, /Status: Proposed standards for architecture review; not an implementation specification/);
for (const heading of [
  "## 1. Purpose and governing rules",
  "## 2. Contract inventory",
  "## 3. REST/JSON conventions",
  "## 4. Command, idempotency and confirmation contract",
  "## 5. Event contract conventions",
  "## 6. Capability responsibility resolutions",
  "## 7. AI Mitra tool contract",
  "## 8. Contract lifecycle and approval",
  "## 9. Minimum test suite",
  "## 10. Open decisions"
]) assert.ok(source.includes(heading), "Missing contract governance section: " + heading);
for (const field of [
  "Contract ID", "Producer / owner", "Consumers", "Interface", "Version", "Schema",
  "Data classification", "Permission scopes", "Side effects", "Idempotency",
  "Offline behaviour", "Failure semantics", "Audit", "SLO / owner", "Deprecation"
]) assert.ok(source.includes("| " + field + " |"), "Missing required contract registry field: " + field);
for (const invariant of [
  "reuse with a different payload is rejected",
  "Provider timeout produces",
  "Model-generated arguments are untrusted",
  "The server validates every argument and independently re-checks permissions",
  "at-least-once, not exactly-once"
]) assert.ok(source.includes(invariant), "Missing safety invariant: " + invariant);
assert.match(source, /No runtime API, event broker, provider adapter or automated contract test is implemented by this document/);
console.log("Shared contract governance test passed: contract inventory, idempotency, event delivery and AI tool safety requirements are present.");
