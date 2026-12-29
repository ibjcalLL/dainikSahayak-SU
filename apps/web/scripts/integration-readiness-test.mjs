import assert from "node:assert/strict";
import { parseIntegrationReadinessPayload } from "../src/integrationReadiness.ts";

const source = {
  integration_count: 2,
  integrations: [
    { integration_id: "INT-01", family: "UPI payments", provider: null, status: "unidentified",
      external_calls_enabled: false, safe_fallback: "Manual payment instructions only." },
    { integration_id: "INT-02", family: "Government portals", provider: "Approved sandbox", status: "sandbox",
      external_calls_enabled: true, safe_fallback: "User completes submission." },
  ],
};
const parsed = parseIntegrationReadinessPayload(source);
assert.equal(parsed.integrations.length, 2);
assert.equal(parsed.providerSelectedCount, 1);
assert.equal(parsed.externallyEnabledCount, 1);
assert.equal(parsed.externalCallsEnabled, false);
assert.equal(parsed.integrations[0].provider, null);
assert.equal(parsed.integrations[0].externalCallsEnabled, false);
assert.throws(() => parseIntegrationReadinessPayload({ integrations: [{ ...source.integrations[0], integration_id: "INT-1" }] }));
assert.throws(() => parseIntegrationReadinessPayload({ integrations: [source.integrations[0], source.integrations[0]] }));
assert.throws(() => parseIntegrationReadinessPayload({ integrations: [{ ...source.integrations[0], external_calls_enabled: "true" }] }));
assert.throws(() => parseIntegrationReadinessPayload({ integrations: [{ ...source.integrations[0], safe_fallback: "" }] }));
assert.throws(() => parseIntegrationReadinessPayload({ integrations: new Array(51).fill(source.integrations[0]) }));
console.log("PASS: integration readiness parser validates records, rejects duplicates and malformed data, and derives fail-closed counts");
