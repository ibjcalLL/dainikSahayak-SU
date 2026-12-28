import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";

const registerPath = fileURLToPath(new URL("../../../docs/architecture/02-architecture-decision-register.md", import.meta.url));
const source = await readFile(registerPath, "utf8");
const entries = [...source.matchAll(/^## (ADR-(\d{3}) — .+)$/gm)];
const expected = Array.from({ length: 14 }, (_, index) => String(index + 1).padStart(3, "0"));
assert.deepEqual(entries.map((entry) => entry[2]), expected, "ADR register must contain ADR-001 through ADR-014 exactly once and in order");
assert.equal(new Set(entries.map((entry) => entry[2])).size, 14, "ADR identifiers must be unique");

const allowedStatuses = new Set([
  "Approved",
  "Approved as a product requirement",
  "Approved for planning; subject to detailed review",
  "Approved as delivery principle",
  "Proposed; not locked",
  "Proposed; architecture review required",
  "Proposed; product and architecture review required",
  "Proposed governance requirement",
  "Proposed; architecture and engineering review required",
  "Proposed; product, engineering, security and architecture approval required"
]);

for (let index = 0; index < entries.length; index += 1) {
  const start = entries[index].index;
  const end = entries[index + 1]?.index ?? source.length;
  const block = source.slice(start, end);
  const id = entries[index][1];
  const status = block.match(/^- \*\*Status:\*\* (.+)$/m)?.[1]?.trim();
  assert.ok(status, id + " must declare a status");
  assert.ok(allowedStatuses.has(status), id + " has an unrecognised status: " + status);
  for (const field of ["Decision", "Rationale", "Consequences"]) {
    assert.ok(block.includes("- **" + field + ":**") || (field === "Decision" && block.includes("- **Decision under evaluation:**")), id + " must include " + field);
  }
}
assert.match(source, /ADR-008 — Candidate technology stack/);
assert.match(source, /ADR-013 — Evidence-gated technical stack approval/);
assert.match(source, /ADR-014 — Bounded technical POC scope and execution authorisation/);
console.log("Architecture decision register test passed: 14 ordered, uniquely identified ADRs with explicit status and decision rationale fields.");
