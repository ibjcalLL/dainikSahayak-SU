import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const tracker = JSON.parse(readFileSync("../../docs/delivery/43-140-item-reconciliation-and-cross-workstream-tracker.json", "utf8"));
const requirements = {
  "WS-PKG": {
    status: "planned_not_implemented_or_verified",
    scope: ["Server-side entitlement enforcement", "Upgrade/downgrade/cancel/refund/receipt lifecycle"],
    acceptance_gates: ["client cannot self-grant entitlements", "failure/refund/cancellation tests", "pricing assumptions"],
    evidence_required: ["Payment sandbox traces with synthetic accounts"]
  },
  "WS-SEG": {
    status: "planned_partial_foundations_not_accepted",
    scope: ["Senior mode: scalable typography, plain language, simplified choices", "Trusted-contact assistance with explicit, revocable consent", "Family profiles, role-scoped sharing and privacy"],
    acceptance_gates: ["never grants default family access", "consent, revocation and authorization", "older-adult participants"],
    evidence_required: ["Screen-reader/magnification/large-text"]
  },
  "WS-BIZ": {
    status: "planned_partial_module_foundations_not_accepted",
    scope: ["Billing/invoice, customer credit ledger and reminders", "Stock, supplier/vendor and customer CRM"],
    acceptance_gates: ["estimates or drafts unless verified", "persistence, concurrency and audit tests", "Pilot businesses validate workflows"],
    evidence_required: ["Ledger reconciliation and inventory consistency tests"]
  },
  "WS-INTL": {
    status: "planned_not_implemented_or_verified",
    scope: ["Country-by-country rollout criteria", "RTL and language QA", "Currency, number, date, timezone and calendar conventions"],
    acceptance_gates: ["country readiness dossier", "RTL test corpus", "tax, timezones and formats", "Legal/privacy/data transfer/payment/provider approvals"],
    evidence_required: ["Country tax/payment/legal assessments"]
  }
};
for (const [id, expected] of Object.entries(requirements)) {
  const item = tracker.workstreams.find(workstream => workstream.id === id);
  assert.ok(item, id + " must exist");
  assert.equal(item.status, expected.status, id + " status");
  for (const field of ["scope", "acceptance_gates", "evidence_required"]) {
    for (const phrase of expected[field]) {
      assert.ok(item[field].some(value => value.includes(phrase)), id + " missing " + field + ": " + phrase);
    }
  }
}
console.log("four cross-cutting workstream acceptance gates: passed");
