import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
const path = fileURLToPath(new URL("../../../docs/architecture/01-master-system-architecture.md", import.meta.url));
const source = await readFile(path, "utf8");
for (const heading of [
  "## 1. Purpose", "## 2. Approved scope baseline", "## 3. Product and architecture principles",
  "## 4. Logical system context", "## 5. Proposed logical layers", "## 6. Dainik Sahayak AI Mitra",
  "## 7. Offline and synchronisation model", "## 8. Security, privacy and trust",
  "## 9. Proposed technology direction (not yet locked)", "## 10. Release strategy",
  "## 11. Village Products international rollout", "## 12. Architecture quality attributes",
  "## 13. Open architecture decisions", "## 14. Definition of architecture readiness"
]) assert.ok(source.includes(heading), "Missing architecture baseline section: " + heading);
for (const invariant of [
  "102 (mod_01–mod_102)", "38", "Bengali, Banglish, Hindi, Hinglish, English",
  "Android-first", "one app, one account", "Server-authoritative validation",
  "Explicit conflict detection and resolution rules", "Explicit confirmation for payments, submissions, sharing, deletion",
  "The stack is a proposal until a documented proof of concept"
]) assert.ok(source.includes(invariant), "Missing architecture invariant: " + invariant);
assert.match(source, /This document is a system-level baseline\. It is not a complete implementation specification/);
console.log("Master architecture baseline test passed: 14 sections and core product, security, offline and technology decision invariants are present.");
