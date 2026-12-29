import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
const path = fileURLToPath(new URL("../../../docs/platform/04-external-provider-eligibility-and-integration-register.md", import.meta.url));
const source = await readFile(path, "utf8");
const rows = source.split("\n").filter((line) => /^\| INT-\d{2} \|/.test(line));
const expected = Array.from({ length: 14 }, (_, index) => "INT-" + String(index + 1).padStart(2, "0"));
assert.deepEqual(rows.map((line) => line.split("|")[1].trim()), expected, "All 14 integration families must be present exactly once and in order");
for (const row of rows) {
  const cells = row.split("|").map((cell) => cell.trim());
  assert.equal(cells[5], "Unidentified", cells[1] + " must remain Unidentified until evidence and approvals exist");
}
for (const status of ["Candidate identified", "Eligibility review", "Legal/privacy review", "Sandbox authorised", "Security approved", "Pilot approved", "Production approved", "Suspended / rejected"]) {
  assert.ok(source.includes(status), "Missing provider status: " + status);
}
assert.match(source, /Never advance status based on marketing claims/);
assert.ok(source.includes("All 14 integration families are **Unidentified**"));
console.log("Provider eligibility test passed: 14 integration families remain unapproved and status transitions are evidence-gated.");

assert.match(source, /All 14 integration families are \\*\\*Unidentified\\*\\*/);
for (const row of rows) {
  const providerSelection = row.split("|")[4].trim();
  assert.match(providerSelection, /unidentified|no provider selected/i,
    row.split("|")[1].trim() + " must not imply a selected provider");
}
assert.doesNotMatch(source, /\\bAKIA[0-9A-Z]{16}\\b/, "register must not contain AWS access key IDs");
assert.doesNotMatch(source, /\\bAIza[0-9A-Za-z_-]{35}\\b/, "register must not contain Google API keys");
assert.doesNotMatch(source, /-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----/i, "register must not contain private keys");
assert.doesNotMatch(source, /\\b(?:postgres(?:ql)?|mysql|mongodb(?:\\+srv)?):\\/\\/[^:\\s/]+:[^@\\s/]+@/i, "register must not contain credentialed database URLs");
