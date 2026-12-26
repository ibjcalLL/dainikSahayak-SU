# WP-07 — Module-to-Capability Traceability, Batch 04

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — 102 × 38 capability traceability
- Batch: 04
- Module scope: mod_31–mod_40
- Source: canonical 38-capability register, current module specifications and WP-03 capability-to-module matrix
- Status: Proposed mapping for product/domain and architecture review; not approved

## 1. Classification rules

Each capability is classified exactly once per module:
- **R — Required:** needed for the specified baseline workflow or a platform-wide mandatory non-functional control.
- **O — Optional:** user-selected enhancement that does not block the core workflow.
- **C — Conditional:** applies only if a separately specified feature, source, provider, permission or approval gate is enabled.
- **N — Not applicable:** no module-specific consumption is justified by the current draft.

Capability 05 (document creation/export) is distinct from capability 33 (structured data import/export). Capability 09 (reminder scheduling) is distinct from capability 27 (remote notification delivery). Capabilities 21–25 are separate form, authenticity, eSign, government and DigiLocker adapters; none is enabled merely because a draft or checklist exists. Capability 11 (UPI payment experience) is distinct from capability 26 (technical UPI adapter).

## 2. Compact 38-capability mapping

| Module | Required (R) | Optional (O) | Conditional (C) | Not applicable (N) |
|---|---|---|---|---|
| mod_31 Vehicle Sale NOC & RC Helper | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 |  | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_32 Old Age / Widow Pension Application | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 09, 27 | 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 33, 35, 38 |
| mod_33 Small Shop / Udyam MSME Helper | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 |  | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_34 Shop Offer & Festival WhatsApp Banner | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 33 | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 35, 38 |
| mod_35 LPG Gas & Water Connection Helper | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 |  | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_36 Income & Scholarship Certificate Draft | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 09, 27, 33 | 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 35, 38 |
| mod_37 Family Budget & Expense Manager | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32, 09, 30 | 08, 33 | 06, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 35, 38 |
| mod_38 Medicine & Health Reminder | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37, 09 | 01, 04, 07, 13, 19, 29, 31, 32 | 06, 08, 27 | 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 33, 35, 38 |
| mod_39 Grocery & Household Shopping Manager | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32, 08, 09 | 11, 12, 33 | 06, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 35, 38 |
| mod_40 Family Calendar & Reminder Centre | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37, 08, 09 | 01, 04, 07, 13, 19, 29, 31, 32 | 12, 27, 33 | 06, 11, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 35, 38 |

## 3. Module-specific rationale and conditions

### mod_31 — Vehicle Sale NOC & RC Helper
Vehicle sale records, checklists and private drafts are local-first. The current workflow does not consume local reminders, form autofill, authenticity adapters, government/RTO gateway, DigiLocker, remote notification delivery or fraud scoring. No ownership transfer, NOC issuance, title verification, lender clearance or official RC update is implied.

### mod_32 — Old Age / Widow Pension Application
Sensitive welfare application preparation needs current scheme sources and strict minimisation. OCR, reminders, form mapping, evidence verification, government gateway, DigiLocker and remote delivery are conditional; no eligibility adjudication or benefit guarantee.

### mod_33 — Small Shop / Udyam MSME Helper
Registration guidance, source-linked checklists and business-record preparation remain user-reviewed. The current scope does not consume OCR, form autofill, authenticity, government gateway, DigiLocker, structured import/export or fraud scoring; no enterprise registration, tax filing, statutory eligibility decision or MSME certification is claimed.

### mod_34 — Shop Offer & Festival WhatsApp Banner
The core output is a locally prepared promotional banner. Structured product/catalogue import-export is conditional; voice/AI/search/dashboard/feedback are optional enhancements. WhatsApp delivery is not assumed; no message is sent without a separately approved channel and confirmation.

### mod_35 — LPG Gas & Water Connection Helper
Connection guidance, checklists and user-reviewed drafts do not consume OCR, reminder scheduling, form autofill, authenticity verification, government/provider gateway, DigiLocker or remote notification delivery in the current scope; these are classified Not applicable rather than merely gated. Fraud/risk detection is also Not applicable because no such workflow is specified. Capability 05 supports user-requested document output. Emergency gas-leak guidance must direct users to official emergency/provider channels, never DIY repair.

### mod_36 — Income & Scholarship Certificate Draft
The module prepares evidence checklists and user-reviewed drafts only. OCR, deadline reminders, form mapping, authenticity checks, government/DigiLocker adapters, remote notifications and structured data exchange are conditional. No certificate issuance, income verification or scholarship adjudication.

### mod_37 — Family Budget & Expense Manager
Household budgeting requires granular family access and structured import/export only when a user selects a supported format. Reminders, dashboard insights, explainable recommendations and feedback are optional; no payment initiation, bank access or investment advice is implied.

### mod_38 — Medicine & Health Reminder
Reminder scheduling is core. OCR of user-selected prescription labels, caregiver sharing and remote delivery are conditional and require consent/privacy controls. A reminder is not clinical advice, proof of taking medicine or a guaranteed alert; no dosage inference.

### mod_39 — Grocery & Household Shopping Manager
Shared lists and local estimates are primary. Store discovery, checkout/payment and structured retailer/list import-export are conditional future integrations; no live stock/price or purchase claim without provider confirmation.

### mod_40 — Family Calendar & Reminder Centre
Family sharing and reminder scheduling are core, with private-by-default records and revocable per-event access. Location-aware event discovery, remote notification delivery and external calendar import/export are conditional; device scheduling is not proof of delivery or response.

## 4. Platform-wide controls and interpretation

Required baseline platform controls for this batch are 02 multilingual interface, 03 offline/online policy, 10 secure local data primitives, 16 accessibility, 17 privacy/export/deletion, 18 modular boundaries, 34 low-bandwidth behaviour, 36 backup/recovery and 37 privacy-safe monitoring. Each module remains responsible for domain-specific data, retention, permission, offline semantics and acceptance tests. Additional Required classifications for mod_38 and mod_40 reflect their defining reminder and family-sharing workflows.

Capability 38 is platform operations only, not a module dependency. Capabilities 21–25 remain separate gated adapters and must never be treated as a single “government integration” entitlement. A conditional classification is not approval to connect a provider or perform an external action.

## 5. Review and approval gates

- Product/domain owner review: Pending.
- Architecture/platform owner review: Pending.
- Security/privacy review: Pending according to module risk.
- Specialist review: Pending for vehicle/RTO, welfare, MSME, gas/water safety, income/scholarship, household finance and medicine/health domains.
- API/event contracts and test evidence: Pending.
- All mappings are proposals, not approved implementation dependencies.

## 6. Acceptance checklist

- [x] All 38 capability IDs classified once for each of the 10 modules (proposed).
- [x] Required, Optional, Conditional and Not applicable meanings retained.
- [x] Document export separated from structured data import/export.
- [x] Reminder scheduling separated from remote notification delivery.
- [x] External government, identity, evidence and payment adapters remain gated.
- [ ] Product/domain owners review each mapping.
- [ ] Architecture owners approve capability contracts and ownership.
- [ ] Security/privacy and specialist reviewers approve relevant data flows.
- [ ] API/event schemas, offline tests and acceptance evidence completed.

**Disposition:** Batch 04 is a complete proposed classification for mod_31–mod_40 only. It does not complete the 102 × 38 matrix, approve any capability, authorise external integrations, select Stable Release scope or establish implementation readiness.
