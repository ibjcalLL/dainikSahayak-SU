# WP-07 — Canonical Specification Migration, Wave B

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-07 — Consolidated remediation and architecture readiness
- Batch: 03 — Canonical specification migration, Wave B
- Date: 2026-12-26
- Status: Structural migration committed; domain and specialist approvals pending
- Source audit: `docs/governance/43-wp-07-structural-audit-batch-02.md`

## 1. Scope

Migrated five legacy 11-section specifications to the canonical 17-section template:

| Module | Exact catalogue name | Previous | New | Provisional risk |
|---|---|---:|---:|---|
| mod_01 | Leave Application (School / Office) | 11 | 17 | R1 Standard |
| mod_07 | Cash Memo / GST-Ready Retail Bill | 11 | 17 | R3 High |
| mod_18 | Ration Card Member Add / Name Correction | 11 | 17 | R3 High |
| mod_29 | Aadhaar / PAN / Voter ID Helper | 11 | 17 | R4 Critical |
| mod_42 | Government Scheme Discovery Assistant | 11 | 17 | R3 High |

## 2. Module-specific migration notes

### mod_01 — Leave Application (School / Office)
- Preserved draft-only scope, date validation, edit/version recovery and user-controlled export.
- Added explicit separation between export, share handoff, delivery and approval.
- Added guardian/child privacy, no invented medical facts and no automatic sending.
- Defined offline draft and no-auto-send sync behaviour.

### mod_07 — Cash Memo / GST-Ready Retail Bill
- Preserved the distinction between basic cash memo and legally compliant GST tax invoice.
- Added deterministic decimal calculation, versioned tax rules, immutable issued snapshots, linked correction/void records and offline invoice-number collision controls.
- GST registration, rates, HSN/SAC and compliance claims require Indian tax/accounting review and source evidence.
- Statutory filing/e-invoice/e-way bill integrations remain excluded unless separately approved.

### mod_18 — Ration Card Member Add / Name Correction
- Kept add-member and name-correction journeys separate.
- Added jurisdiction/source freshness, authority/representative safeguards, identity minimisation and no eligibility decision.
- Official handoff is not represented as submission or approval.
- West Bengal and other state-specific rules require current official-source review.

### mod_29 — Aadhaar / PAN / Voter ID Helper
- Preserved checklist/guidance-only baseline.
- Explicitly prohibits full identity number, OTP, PIN, password, biometric and token collection/storage.
- No Aadhaar authentication, KYC, database lookup, portal scraping or official submission.
- Added source verification, safe-link, secret-input and unauthorised representative tests.
- R4 Critical security/privacy/legal review remains mandatory.

### mod_42 — Government Scheme Discovery Assistant
- Preserved possible-relevance guidance without eligibility adjudication or benefit guarantees.
- Added source evidence, effective dates, stale/withdrawn suppression, editorial author/reviewer separation and minimised optional criteria.
- Sensitive-trait inference is excluded.
- Scheme content requires jurisdiction-specific public-source ownership and review cadence.

## 3. Files changed

- `docs/modules/specifications/mod_01-leave-application-school-office.md`
- `docs/modules/specifications/mod_07-cash-memo-gst-ready-retail-bill.md`
- `docs/modules/specifications/mod_18-ration-card-member-add-name-correction.md`
- `docs/modules/specifications/mod_29-aadhaar-pan-voter-id-helper.md`
- `docs/modules/specifications/mod_42-government-scheme-discovery-assistant.md`

## 4. Verification

All five changed specifications were fetched from the main branch after commit and checked for 17 sequential numbered sections. Module-specific safeguards, exclusions and acceptance tests are included in the migrated files.

## 5. Outstanding work

- [ ] Assign domain, tax/legal, security/privacy, accessibility and QA reviewers.
- [ ] Complete substantive review and attach evidence.
- [ ] Reconcile exact shared-capability IDs and API contracts.
- [ ] Verify all official sources, jurisdiction, effective dates and content owners.
- [ ] Build calculation golden vectors for mod_07 and specialist review.
- [ ] Run a repository-wide structural and metadata audit after Wave C.
- [ ] Close remediation findings only after evidence and independent acceptance.

**Disposition:** Five structural migrations committed. All remain Draft; no module is approved for implementation or release by this migration. Structural conformance does not close domain, tax, legal, privacy or security findings.
