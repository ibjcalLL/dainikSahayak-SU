# WP-07 — Module-to-Capability Traceability, Batch 02

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — 102 × 38 capability traceability
- Batch: 02
- Module scope: mod_11–mod_20
- Source: canonical 38-capability register, current module specifications and WP-03 capability-to-module matrix
- Status: Proposed mapping for product/domain and architecture review; not approved

## 1. Classification rules

Each of the 38 shared capabilities is classified exactly once for each module:
- **R — Required:** needed for the specified baseline workflow or a platform-wide mandatory non-functional control.
- **O — Optional:** a user-selected enhancement that does not block the core workflow.
- **C — Conditional:** applies only if a separately specified feature, source, provider, permission or approval gate is enabled.
- **N — Not applicable:** no module-specific consumption is justified by the current draft.

The canonical capability register remains authoritative for exact names and platform owners. PDF/document generation (05) is distinct from structured data import/export (33). Government gateway (24), document authenticity (22), DigiLocker (25), eSign (23) and form autofill (21) are separate gated adapters; none is implied to be available because a module prepares an application.

## 2. Compact 38-capability mapping

| Module | Required (R) | Optional (O) | Conditional (C) | Not applicable (N) |
|---|---|---|---|---|
| mod_11 Post Office RD / SIP Savings Estimator | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_12 GST Tax & Shop Profit Margin Calculator | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_13 Gold Loan Value & Interest Estimator | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_14 Crop Fertilizer & Seed Cost Calculator | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 33 | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 35, 38 |
| mod_15 Mandi Harvest Profit & Transport Calculator | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_16 Kisan Credit Card (KCC) Application Draft | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 21, 33 | 06, 08, 09, 11, 12, 14, 15, 20, 22, 23, 24, 25, 26, 27, 28, 30, 35, 38 |
| mod_17 Electricity Bill / Meter Complaint Draft | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 21, 24 | 06, 08, 09, 11, 12, 14, 15, 20, 22, 23, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_18 Ration Card Member Add / Name Correction | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_19 Birth / Death Certificate Late Registration Request | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 21 | 06, 08, 09, 11, 12, 14, 15, 20, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_20 Character / Domicile Certificate Application | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |

## 3. Module-specific rationale and conditions

### mod_11 — Post Office RD / SIP Savings Estimator
- R05 supports estimate/report export; calculation remains deterministic and user-assumption driven.
- C33 is limited to optional structured scenario import/export if later defined; it is not an investment account connection.
- O01/O04/O07/O29 provide optional AI Mitra explanation/voice access; no recommendation or transaction.
- Government scheme rates and market-return assumptions remain source/date-labelled; no live provider feed is approved.

### mod_12 — GST Tax & Shop Profit Margin Calculator
- R05 supports itemised calculation reports; C33 applies only to structured product/transaction import/export with preview and provenance.
- Tax classifications, rates and statutory interpretation remain user-supplied or specialist-reviewed, versioned and dated; no tax filing/payment adapter.
- No UPI/payment capability is required for arithmetic. Tax calculation must not be represented as compliance certification.

### mod_13 — Gold Loan Value & Interest Estimator
- R05 supports scenario export; C33 is optional structured scenario import/export only.
- No gold authenticity, lender valuation, credit scoring, lender matching, loan application, bank access or transaction.
- All gold price, purity, LTV and lender terms are user-supplied assumptions or dated reference values; no unverified recommendation.

### mod_14 — Crop Fertilizer & Seed Cost Calculator
- R05 supports a printable estimate; C33 is optional structured farm-input scenario import/export.
- The module calculates user-defined quantities and costs; it does not prescribe agronomic rates or chemical dosage.
- No location-based provider discovery or marketplace purchase is part of the baseline. Any future source must be local, dated and specialist-reviewed.

### mod_15 — Mandi Harvest Profit & Transport Calculator
- R05 supports a printable estimate; C33 is optional structured crop/price/transport record import/export.
- User-entered mandi prices, transport quotes and harvest assumptions remain distinct from verified live market data.
- No marketplace order, logistics booking, payment or live location tracking is implied.

### mod_16 — Kisan Credit Card (KCC) Application Draft
- R05 supports editable application drafts/checklists; C21 may assist with user-reviewed form field mapping only.
- C23 eSign and C24 government gateway are future, agency/provider-specific adapters requiring written eligibility, legal, security and consent approval; no submission is implied.
- C33 applies only to selected user-owned application data import/export with preview and field provenance.
- No credit decisioning, lender eligibility guarantee, account access or credential/OTP capture.

### mod_17 — Electricity Bill / Meter Complaint Draft
- R05 supports bill analysis and complaint draft export; C21 is conditional on user-reviewed form field mapping for a verified utility form.
- C24 is conditional only if an authorised utility/public-service gateway is later approved; manual official-channel handoff remains baseline.
- No electrical troubleshooting, meter tampering, hazardous repair, provider account access or complaint-submission guarantee.

### mod_18 — Ration Card Member Add / Name Correction
- R05 supports separate editable drafts/checklists; C21 form autofill is local/user-reviewed only.
- C22 document authenticity, C24 government gateway and C25 DigiLocker are separate future adapters; none is approved or required for the checklist-only baseline.
- No Aadhaar authentication, full identity-number storage, OTP capture, portal scraping or automatic submission.

### mod_19 — Birth / Death Certificate Late Registration Request
- R05 supports a source-dated request draft/checklist; C21 is limited to user-reviewed form mapping.
- C22 authenticity verification, C24 gateway and C25 DigiLocker require separate jurisdiction/provider authorisation and must not imply event verification or certificate issuance.
- Event date and jurisdiction-specific rules determine guidance; no legal determination, registration or submission is implied.

### mod_20 — Character / Domicile Certificate Application
- R05 supports a factual application draft/checklist; C21 is local and user-reviewed only.
- C22, C24 and C25 are gated future adapters; no background check, domicile adjudication, identity verification or certificate issuance.
- Minors' information, residence history and representative authority require purpose limitation and specialist privacy/legal review.

## 4. Platform-wide controls and interpretation

Required baseline platform controls for this batch are 02 multilingual interface, 03 offline/online policy, 10 secure local data primitives, 16 accessibility, 17 privacy/export/deletion, 18 modular boundaries, 34 low-bandwidth behaviour, 36 backup/recovery and 37 privacy-safe monitoring. Module owners remain responsible for domain data, retention, permissions, offline action semantics and tests.

Capability 38 is platform operations only, not a module dependency. Capabilities 21–25 are not blanket integrations; each adapter requires its own provider/agency, legal, security, consent and sandbox gate.

## 5. Review and approval gates

- Product/domain owner review: Pending.
- Architecture/platform owner review: Pending.
- Security/privacy review: Pending according to module risk.
- Specialist review: Pending for finance, tax, agronomy, banking/KCC, utility safety, public distribution, civil registration and certificate procedures.
- API/event contracts and test evidence: Pending.
- All mappings are proposals, not approved implementation dependencies.

## 6. Acceptance checklist

- [x] All 38 capability IDs classified once for each of the 10 modules (proposed).
- [x] Required, Optional, Conditional and Not applicable meanings retained.
- [x] Government, identity, eSign, DigiLocker and form adapters separated as gated capabilities.
- [x] PDF export separated from structured data import/export.
- [ ] Product/domain owners review each mapping.
- [ ] Architecture owners approve capability contracts and ownership.
- [ ] Security/privacy and specialist reviewers approve relevant data flows.
- [ ] API/event schemas, offline tests and acceptance evidence completed.

**Disposition:** Batch 02 is a complete proposed classification for mod_11–mod_20 only. It does not complete the 102 × 38 matrix, approve any capability, authorise external integrations, select Stable Release scope or establish implementation readiness.
