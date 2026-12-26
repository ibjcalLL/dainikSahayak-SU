# WP-07 — Module-to-Capability Traceability, Batch 03

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — 102 × 38 capability traceability
- Batch: 03
- Module scope: mod_21–mod_30
- Source: canonical 38-capability register, current module specifications and WP-03 capability-to-module matrix
- Status: Proposed mapping for product/domain and architecture review; not approved

## 1. Classification rules

Each capability is classified exactly once per module:
- **R — Required:** needed for the specified baseline workflow or a platform-wide mandatory non-functional control.
- **O — Optional:** user-selected enhancement that does not block the core workflow.
- **C — Conditional:** applies only if a separately specified feature, source, provider, permission or approval gate is enabled.
- **N — Not applicable:** no module-specific consumption is justified by the current draft.

Capability 05 (document generation/export) is distinct from capability 33 (structured data import/export). Capability 09 (reminder scheduling) is distinct from capability 27 (remote notification delivery). Capabilities 21–25 are separate form, authenticity, eSign, government and DigiLocker adapters; none is enabled merely because a draft or checklist exists.

## 2. Compact 38-capability mapping

| Module | Required (R) | Optional (O) | Conditional (C) | Not applicable (N) |
|---|---|---|---|---|
| mod_21 Name / Spelling Correction Affidavit Draft | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_22 School Transfer Certificate (TC) Request | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 09, 21, 27 | 06, 08, 11, 12, 14, 15, 20, 22, 23, 24, 25, 26, 28, 30, 33, 35, 38 |
| mod_23 School / College Fee Concession Application | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_24 Medical Leave Application | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 09, 21, 27 | 06, 08, 11, 12, 14, 15, 20, 22, 23, 24, 25, 26, 28, 30, 33, 35, 38 |
| mod_25 Employer No Objection Certificate (NOC) | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 09, 21, 27 | 06, 08, 11, 12, 14, 15, 20, 22, 23, 24, 25, 26, 28, 30, 33, 35, 38 |
| mod_26 Job Resignation Letter | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 09, 27 | 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 33, 35, 38 |
| mod_27 Traditional Marriage Biodata Formatter | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_28 Money Recovery / Cheque Bounce Reminder | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 09, 27 | 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 33, 35, 38 |
| mod_29 Aadhaar / PAN / Voter ID Helper | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | — | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_30 Land Unit Converter & Mutation Draft | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |

## 3. Module-specific rationale and conditions

### mod_21 — Name / Spelling Correction Affidavit Draft
- R05 creates an editable affidavit/request draft and export; it does not notarise, publish in a gazette or change identity records.
- C21 is only user-reviewed field mapping if an official form is selected; C22 document authenticity and C23 eSign are separate future adapters requiring authority/provider and legal approval.
- No identity verification, automated submission or legal advice.

### mod_22 — School Transfer Certificate (TC) Request
- R05 supports the school request draft and checklist; it does not issue a TC or change school records.
- C09 covers user-selected follow-up reminders; C27 is only remote delivery if a channel is separately enabled and consented.
- C21 is optional form mapping only for a verified school form. No school-system API or automatic submission.

### mod_23 — School / College Fee Concession Application
- R05 supports an editable application and document checklist; no eligibility determination or award prediction.
- C09 supports optional deadline/reminder scheduling; C27 applies only to separately approved remote notification delivery.
- C21 may map user-confirmed values into an official form if that workflow is later approved; no income verification, scholarship adjudication or portal submission.

### mod_24 — Medical Leave Application
- R05 supports a user-reviewed leave request; it does not diagnose, certify illness or create a medical certificate.
- C09 and C27 are optional reminder/remote-notification paths only; they must not disclose medical details in notification previews.
- No health-record, clinical provider or eSign integration is required for baseline.

### mod_25 — Employer No Objection Certificate (NOC)
- R05 supports an employer-reviewable template/request; only the authorised employer may issue an NOC.
- C09/C27 may support user-selected reminders and remote notification delivery, not employer approval.
- No signature or eSign adapter is approved; a signatory placeholder is not a signature.

### mod_26 — Job Resignation Letter
- R05 supports a factual resignation draft and export; notice-period terms remain user/employer/contract sourced.
- C09 supports optional user-entered notice/handover reminders; C27 is conditional remote notification only.
- No employer HR connector, automated sending or legal interpretation of notice obligations.

### mod_27 — Traditional Marriage Biodata Formatter
- R05 is required for the formatted document; C33 applies only to optional structured profile import/export with preview and field-level user control.
- Sensitive fields and photographs remain optional; no compatibility scoring, sensitive-trait inference, discriminatory ranking or public distribution.
- O04/AI Mitra must preserve user-supplied facts and avoid inventing personal attributes.

### mod_28 — Money Recovery / Cheque Bounce Reminder
- R05 supports neutral reminder drafts and evidence summaries; it is not a legal notice, debt collection system or court filing.
- O35 may provide explainable suspicious-pattern signals for human review only; no accusation, coercive scoring or automated collection.
- C09/C27 are optional reminder and remote-delivery paths; no bulk harassment, auto-contact or payment action.

### mod_29 — Aadhaar / PAN / Voter ID Helper
- R05 supports a source-linked checklist and safe guidance; the baseline does not store identity documents or full identifiers.
- C21 form mapping, C22 authenticity verification, C24 government gateway and C25 DigiLocker are separate future adapters; none is approved or required for the baseline.
- No OCR/document scanning is mapped because the current baseline excludes identity-image storage/processing; reconsider only through explicit scope and privacy review.

### mod_30 — Land Unit Converter & Mutation Draft
- R05 supports a conversion report and factual mutation-request draft; it does not verify title, survey boundaries or mutate official land records.
- C21 form mapping, C22 document authenticity, C23 eSign, C24 government gateway and C25 DigiLocker are future, separately authorised adapters.
- O35 may surface explainable risk indicators for human review only; it cannot determine ownership, accuse a party or block a user's draft.
- Unit conversion factors require region/source provenance, versioning, rounding tests and clear uncertainty.

## 4. Platform-wide controls and interpretation

Required baseline platform controls for this batch are 02 multilingual interface, 03 offline/online policy, 10 secure local data primitives, 16 accessibility, 17 privacy/export/deletion, 18 modular boundaries, 34 low-bandwidth behaviour, 36 backup/recovery and 37 privacy-safe monitoring. Each module remains responsible for domain-specific data, retention, permission, offline semantics and acceptance tests.

Capability 38 is platform operations only, not a module dependency. Capabilities 21–25 remain separate gated adapters and must never be treated as a single “government integration” entitlement.

## 5. Review and approval gates

- Product/domain owner review: Pending.
- Architecture/platform owner review: Pending.
- Security/privacy review: Pending according to module risk.
- Specialist review: Pending for identity/legal, education/minor data, medical privacy, employment, debt correspondence and land-record domains.
- API/event contracts and test evidence: Pending.
- All mappings are proposals, not approved implementation dependencies.

## 6. Acceptance checklist

- [x] All 38 capability IDs classified once for each of the 10 modules (proposed).
- [x] Required, Optional, Conditional and Not applicable meanings retained.
- [x] Form, authenticity, eSign, government and DigiLocker adapters distinguished.
- [x] Document export separated from structured profile import/export.
- [ ] Product/domain owners review each mapping.
- [ ] Architecture owners approve capability contracts and ownership.
- [ ] Security/privacy and specialist reviewers approve relevant data flows.
- [ ] API/event schemas, offline tests and acceptance evidence completed.

**Disposition:** Batch 03 is a complete proposed classification for mod_21–mod_30 only. It does not complete the 102 × 38 matrix, approve any capability, authorise external integrations, select Stable Release scope or establish implementation readiness.
