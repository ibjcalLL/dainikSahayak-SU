# WP-07 — R3 High Semantic Review, Wave A

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — Capability traceability and specification reconciliation
- Review wave: R3 High, Wave A (five modules)
- Review date: 2026-12-26
- Status: First-pass semantic review and proposed mapping refinements recorded; independent approval pending
- Modules: mod_87, mod_91, mod_92, mod_94, mod_95

## 1. Scope and method

Reviewed each current module specification against its actual scope, exclusions, functional requirements, data/consent model, external-source boundaries and corresponding proposed R/O/C/N row. The review removed capability assignments that were inferred from broad platform possibilities rather than a defined workflow. Each updated row was checked for one classification of every capability ID 01–38.

This is an internal first-pass semantic review. It is not domain-specialist sign-off, legal advice, security certification, provider approval, implementation validation or release authorisation.

## 2. Module dispositions

| Module | Proposed refinements | Principal boundary / remaining gate |
|---|---|---|
| mod_87 Farm Land & Crop Planning Manager | Capability 35 moved C → N. | Crop-planning and agronomy recommendations are not fraud detection. Region/season/source validation and agronomy specialist review remain mandatory. |
| mod_91 Farmer Cooperative & Group Manager | Capabilities 11 and 35 moved C → N. | Internal contribution/distribution ledgers are not payment processing; audit and unusual-export monitoring are not an advanced fraud-detection workflow. |
| mod_92 Government Application Status Tracker | Capabilities 06 and 35 moved C → N. | Manual masked references/status entries do not define OCR; source provenance and phishing controls do not constitute fraud scoring. Capability 24 remains conditional for an authorised agency API only. |
| mod_94 Consumer Rights & Complaint Assistant | Capabilities 06, 11, 22, 24, 25, 33 and 35 moved C → N. | Evidence attachment is not OCR or authenticity verification; source-linked guidance is not a government gateway or DigiLocker retrieval; document export is not structured data exchange; no payment or fraud-scoring workflow exists. |
| mod_95 Legal Notice & Reply Draft Assistant | Capabilities 06, 09, 11, 22, 23, 24, 25 and 33 moved C → N. | Preliminary drafting and PDF export do not imply OCR, reminders, payments, authenticity verification, eSign, government filing, DigiLocker or structured import/export. Capability 27 remains conditional only for a separately approved, user-confirmed lawyer-share channel. |

## 3. Findings added to the consolidated remediation register

### WP07-R100 — Crop planning does not justify advanced fraud detection (mod_87)

- The current module scope covers plot records, crop plans, calendars, estimates and sourced local information.
- No fraud/risk scoring, suspicious-transaction or fraud-case workflow is defined.
- Proposed N for capability 35. Preserve source provenance, role controls, audit and human review as separate controls.
- Agronomy, crop/region coverage, source freshness and unsafe-advice abstention require specialist review.

### WP07-R101 — Cooperative ledgers do not imply payment processing or fraud scoring (mod_91)

- The baseline explicitly excludes autonomous money collection/distribution and payment processing.
- Internal ledger correction/dispute controls and audit monitoring do not constitute capability 11 or 35 workflows.
- Proposed N for capabilities 11 and 35. Member-approved sharing, reminders and structured exports remain separately bounded.
- Cooperative governance, member rights, financial-ledger semantics and leader-abuse controls require specialist review.

### WP07-R102 — Manual application tracking does not imply OCR or fraud detection (mod_92)

- The defined baseline stores masked references and user-entered status updates; provider-confirmed status is conditional on an authorised API.
- No document-image/OCR workflow or fraud-scoring workflow is specified.
- Proposed N for capabilities 06 and 35. Capability 24 remains C only for agency-specific written authorisation, consent and tested provider integration.
- No scraping, portal login, credential/OTP capture or unsupported official-status claim.

### WP07-R103 — Consumer evidence preparation does not imply verification, payment or gateway services (mod_94)

- Evidence attachment, chronology and factual complaint drafting do not define OCR, document authenticity verification, UPI payment, government gateway or DigiLocker retrieval.
- PDF/document export is distinct from structured data import/export; no fraud-scoring workflow is specified.
- Proposed N for capabilities 06, 11, 22, 24, 25, 33 and 35. Keep only local reminders and remote delivery conditional on explicit user choice and approved channels.
- No chargeback, refund execution, adjudication, guaranteed remedy or unapproved complaint submission.

### WP07-R104 — Preliminary legal drafting does not imply external legal adapters (mod_95)

- Current scope is user-fact intake, editable preliminary drafts, evidence checklists and qualified legal review.
- No OCR, reminder scheduler, payment, authenticity-verification, eSign, government gateway, DigiLocker or structured import/export workflow is defined.
- Proposed N for capabilities 06, 09, 11, 22, 23, 24, 25 and 33. Capability 27 remains C only for a future approved lawyer-share channel with exact recipient/content preview and explicit confirmation.
- No legal representation, legal-validity certification, signing, serving, filing or deadline guarantee.

## 4. Positive controls retained

- mod_87: source/effective dates, region/season/crop context, unit provenance, advisory uncertainty and no unverified chemical prescription.
- mod_91: invitation acceptance, least-privilege group roles, immutable correction history, member-visible disputes and no blanket access.
- mod_92: masked references, user/provider provenance, agency-specific authorisation, explicit consent and manual fallback.
- mod_94: fact/opinion separation, original evidence preservation, payment-secret rejection, verified channel links and explicit sharing confirmation.
- mod_95: verified legal-source provenance, placeholders for unknown facts, preliminary-draft warnings, confidential matter controls and qualified counsel review.
- All five: offline/sync truthfulness, consent, least privilege, audit, privacy-safe telemetry and no false external-success claims.

## 5. Artefact and tracker reconciliation

- Updated five module specification capability sections.
- Updated five mapping rows in WP-07 Batches 09 and 10; each row retains all 38 unique capability IDs exactly once.
- Updated tracker rows to record first-pass R3 High Wave A semantic review complete; specification status remains Draft and release decisions remain Open.
- Updated the capability-to-module matrix and documentation index.
- Added WP07-R100–R104 to the consolidated remediation register; all remain Open.

## 6. Acceptance and closure conditions

- [x] Five R3 High module drafts and mapping rows reviewed against actual scope.
- [x] Unsupported capability assignments refined with explicit rationale.
- [x] All five mapping rows retain 38 unique capability IDs with no overlap or omission.
- [x] Specifications, tracker and traceability artefacts reconciled.
- [ ] Product/domain and engineering owners assigned.
- [ ] Independent security/privacy and relevant legal, public-service, cooperative and agronomy specialists sign off.
- [ ] Jurisdiction/source/provider evidence and API/data contracts approved where applicable.
- [ ] Synthetic tests, abuse tests, localisation/accessibility and recovery evidence accepted.
- [ ] Residual risk owners and final risk tiers confirmed.

**Disposition:** First-pass R3 High semantic review complete for mod_87, mod_91, mod_92, mod_94 and mod_95. WP07-R100–R104 are Open. WP07-R005 remains Open. No module is approved, implemented, tested or released by this review.
