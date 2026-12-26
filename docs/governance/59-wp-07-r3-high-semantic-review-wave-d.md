# WP-07 — R3 High Semantic Review, Wave D

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — Capability traceability and specification reconciliation
- Review wave: R3 High, Wave D (five modules)
- Review date: 2026-12-26
- Status: First-pass semantic review and proposed mapping refinements recorded; independent approval pending
- Modules: mod_20, mod_21, mod_23, mod_27 and mod_30

## 1. Scope and method

Reviewed the five current module specifications against their stated workflows, exclusions, data model, integration boundaries and proposed 38-capability R/O/C/N rows. Removed assignments that inferred external platform services from a document draft, checklist, local formatter or conversion utility.

This is an internal first-pass semantic review. It does not constitute legal advice, land-title/survey validation, government authorisation, education eligibility determination, identity verification, security certification, provider approval, implementation validation or release authorisation.

## 2. Module dispositions

| Module | Proposed refinements | Principal boundary / remaining gate |
|---|---|---|
| mod_20 Character / Domicile Certificate Application | Capabilities 21, 22, 24 and 25 moved C → N. | Checklist, factual application draft and official-link guidance do not implement form autofill, authenticity verification, an authorised government API gateway or DigiLocker retrieval. |
| mod_21 Name / Spelling Correction Affidavit Draft | Capabilities 21, 22 and 23 moved C → N. | User-entered names, discrepancy table and affidavit/request draft do not provide form autofill, document authenticity verification or digital signature/eSign. |
| mod_23 School / College Fee Concession Application | Capabilities 09, 21 and 27 moved C → N. | Draft/checklist scope has no reminder scheduling or delivery, form-autofill contract or notification dispatch. Student/minor and household financial data require strict minimisation and guardian-authority controls. |
| mod_27 Traditional Marriage Biodata Formatter | Capability 33 moved C → N. | Formatting and exporting a user-authored biodata document is document generation/export, not structured data import/export. No matchmaking, ranking or public distribution. |
| mod_30 Land Unit Converter & Mutation Draft | Capabilities 21, 22, 23, 24 and 25 moved C → N; capability 35 moved O → N. | Unit conversion and a factual mutation draft do not imply form autofill, verification, eSign, government API, DigiLocker or fraud scoring. No survey, title verification, mutation approval or record change. |

## 3. Findings added to the consolidated remediation register

### WP07-R115 — Certificate preparation does not imply four external adapters (mod_20)

- Scope is applicant-entered information, a jurisdiction-specific checklist, factual draft, appointment/status notes and user-initiated official-channel guidance.
- Capabilities 21 (form autofill), 22 (document authenticity), 24 (government integration gateway) and 25 (DigiLocker) are proposed N.
- No police clearance, domicile/legal status determination, certificate issuance, identity verification or automatic submission.
- Jurisdiction, competent authority, fees, evidence and deadlines require dated official source validation and specialist review.

### WP07-R116 — Affidavit drafting does not imply autofill, authenticity or eSign (mod_21)

- Scope is user-entered current/desired spelling, discrepancy table, supporting-document checklist and editable affidavit/request draft.
- Capabilities 21, 22 and 23 are proposed N; document export remains capability 05.
- No identity verification, notarisation, gazette publication, official record change, submission or acceptance guarantee.
- Preserve exact user-confirmed names; mask document references; do not invent facts or infer legal requirements.

### WP07-R117 — Fee-concession drafting does not imply notifications or autofill (mod_23)

- Scope is institution/course/fee details, user-stated circumstances, supporting-document categories, draft and checklist.
- Capabilities 09 (reminders), 21 (form autofill) and 27 (notification delivery) are proposed N because no scheduling, dispatch or autofill workflow is specified.
- Do not determine eligibility, verify household income, promise an award or submit an application.
- Require guardian/authority controls where minors are involved; minimise household financial data; show institution-specific rules with source/effective dates.

### WP07-R118 — Biodata document export is not structured data exchange (mod_27)

- Scope is optional user-provided profile fields, templates, language/layout formatting and user-requested export.
- Capability 33 is proposed N; document generation/export is capability 05.
- No compatibility scoring, caste/religion-based ranking, sensitive-trait inference, matchmaking guarantee or default public distribution.
- Use field-level opt-in, adult-only profile creation, photo optionality, audience confirmation and deletion controls.

### WP07-R119 — Land conversion/draft does not justify external adapters or fraud scoring (mod_30)

- Scope is transparent unit conversion using sourced region-specific factors and a factual mutation-request draft/checklist.
- Capabilities 21, 22, 23, 24 and 25 are proposed N; capability 35 is proposed N because no fraud-signal workflow exists.
- No survey, boundary determination, title search, ownership verification, mutation approval, official record alteration or submission.
- Preserve original values and units, show factor provenance/geography/effective date, and distinguish user claims from verified records. Official rules and land-record procedures need jurisdiction-specific legal/revenue review.

## 4. Positive controls retained

- mod_20: distinguish character and domicile process context; no eligibility adjudication or police-clearance claim; no credential/OTP capture; official-link handoff is not submission.
- mod_21: preserve exact spellings and user-confirmed facts; document discrepancy provenance; no legal advice or guarantee; sensitive identifiers masked.
- mod_23: separate user statements from verified evidence; no income verification or eligibility decision; guardian/minor authority and data minimisation.
- mod_27: optional fields and photo, no default public sharing, no discriminatory ranking, user-reviewed layout and recipient/audience confirmation.
- mod_30: preserve raw measurement and conversion factor; show locality and source dates; distinguish user-entered parcel data from verified land records; no automatic merge or official submission.
- All five: explicit confirmation for export/share/delete, least privilege, offline/sync integrity, accurate source freshness and no false provider-success claims.

## 5. Artefact and tracker reconciliation

- Updated five module specification capability sections and first-pass review status.
- Updated five mapping rows across WP-07 Batch 02 and Batch 03; each retains all 38 unique capability IDs exactly once.
- Updated tracker rows to record first-pass R3 High Wave D semantic review complete; specification status remains Draft and release decisions remain Open.
- Updated capability-to-module matrix consumer lists.
- Added WP07-R115–R119 to the consolidated remediation register; all remain Open.

## 6. Acceptance and closure conditions

- [x] Five R3 High module drafts and mapping rows reviewed against actual scope.
- [x] Unsupported capability assignments refined with explicit rationale.
- [x] All five mapping rows retain 38 unique capability IDs with no overlap or omission.
- [x] Specifications, tracker and traceability artefacts reconciled.
- [ ] Product/domain and engineering owners assigned.
- [ ] Independent public-service/legal, identity/legal, education/child-safety, privacy/security/accessibility, land/revenue and legal specialists sign off.
- [ ] Official jurisdiction-specific source evidence accepted.
- [ ] Golden vectors for unit conversions, negative tests, synthetic privacy tests, localisation/accessibility and recovery evidence accepted.
- [ ] Residual risk owners and final risk tiers confirmed.

**Disposition:** First-pass R3 High semantic review complete for mod_20, mod_21, mod_23, mod_27 and mod_30. WP07-R115–R119 are Open. WP07-R005 remains Open. No module is approved, implemented, tested or released by this review.
