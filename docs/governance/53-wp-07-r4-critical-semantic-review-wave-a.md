# WP-07 — R4 Critical Semantic Review, Wave A

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — Capability traceability and specification reconciliation
- Review wave: R4 Critical, Wave A (five modules)
- Review date: 2026-12-26
- Status: First-pass semantic review and proposed mapping refinements recorded; independent approval pending
- Modules: mod_02, mod_03, mod_16, mod_19, mod_28

## 1. Scope and method

Reviewed the canonical module specifications, WP-07 R/O/C/N mapping rows, 38-capability register and R4 review rubric for the five listed modules. Checked whether each capability assignment has an explicit workflow, data, safety or operational justification in the current module scope. Distinguished current scope from possible future integrations. Updated proposed mapping classifications where the draft did not justify a capability, and reconciled stale specification wording that still described module-level capability mapping as pending.

This is a first-pass internal semantic review, not an independent specialist sign-off, legal opinion, bank/provider approval, implementation review or release decision.

## 2. Module dispositions

| Module | Main review result | Mapping change | Remaining specialist gates |
|---|---|---|---|
| mod_02 Bank KYC Update / Mobile Number Change | Strong credential and account-boundary safeguards; bank-specific requirements must remain sourced and dated. | Capability 35 changed Optional → Not applicable until an in-scope fraud-detection workflow is specified. | Banking-domain, security, privacy and source/legal review. |
| mod_03 Lost Cheque / ATM Card Block Request | Correctly treats urgent checklist and incident log as user preparation; must never imply card block or stop-payment completion. | Capability 35 changed Optional → Not applicable until a defined fraud-detection workflow is specified. | Banking-domain, security, privacy and urgent-contact/source validation. |
| mod_16 Kisan Credit Card (KCC) Application Draft | Correctly excludes credit decision, bank submission, land-record verification and credential capture. | Capabilities 23 (eSign) and 24 (Government Integration Gateway) changed Conditional → Not applicable for current draft scope; official signing/submission is excluded. | Agricultural-credit specialist, banking-domain, security/privacy, scheme-source and jurisdiction review. |
| mod_19 Birth / Death Certificate Late Registration Request | Correctly gates rules by jurisdiction and event date and excludes registration/issuance/legal determination. | Capabilities 22 (authenticity verification), 24 (Government Integration Gateway) and 25 (DigiLocker) changed Conditional → Not applicable because no such verification/retrieval/submission workflow is specified. | Civil-registration/legal specialist, privacy/security, jurisdiction and source-freshness review. |
| mod_28 Money Recovery / Cheque Bounce Reminder | Correctly limits outputs to factual, non-threatening drafts and user-entered evidence; no debt collection automation or legal notice issuance. | Capability 35 changed Optional → Not applicable until a concrete fraud-detection workflow is scoped. | Legal specialist, privacy/security, template and jurisdiction review. |

## 3. Cross-module findings and remediation

### WP07-R082 — Capability 35 lacks an in-scope module workflow

- Affected modules: mod_02, mod_03, mod_28.
- Issue: Advanced Fraud & Risk Detection was marked Optional, but the specifications describe risks to guard against rather than a user-facing fraud/risk-detection workflow or module contract.
- Proposed disposition: Capability 35 is Not applicable in the current scope. Reconsider only through a documented scope change with defined inputs, decision boundaries, false-positive handling, transparency, appeal/support route and human escalation. It must not silently block consequential user activity.
- Evidence: Updated WP-07 Batch 01 and Batch 03 rows; corresponding specification mapping notes.

### WP07-R083 — KCC draft scope does not justify eSign or government gateway

- Affected module: mod_16.
- Issue: Conditional assignments to capability 23 (Digital Signature & eSign Integration) and 24 (Government Integration Gateway) exceeded the current scope, which expressly excludes bank submission and official decisions.
- Proposed disposition: Both are Not applicable in the current draft. Reopen only if a separately approved workflow adds a specific user-authorised signing or government interaction, with provider/legal/security gates.
- Evidence: Updated WP-07 Batch 02 row and specification mapping note.

### WP07-R084 — Civil registration draft scope does not justify verification, gateway or DigiLocker adapters

- Affected module: mod_19.
- Issue: Conditional assignments to capabilities 22, 24 and 25 were not supported by a specified document-authenticity check, official registration action or DigiLocker retrieval workflow.
- Proposed disposition: All three are Not applicable in the current draft. Reopen only after an explicit user need, authorised source/provider, lawful purpose, consent, contract and safe fallback are documented.
- Evidence: Updated WP-07 Batch 02 row and specification mapping note.

## 4. Positive controls retained

- mod_02: no passwords, PINs, OTPs, CVVs, full card data or biometric templates; no remote account access or bank-side changes.
- mod_03: official contact routes require verification; urgent generic guidance remains offline; no claim that a card is blocked or a cheque stopped without provider evidence.
- mod_16: no credit eligibility decision, loan recommendation, land-record verification, guarantee of sanction or bank submission.
- mod_19: no certificate issuance, event verification, legal determination, registration or fabricated facts; jurisdiction and event date are decisive.
- mod_28: no threats, harassment, public shaming, fabricated evidence, legal deadline assertions without verified authority or automated debt collection.
- All five: explicit user control, privacy minimisation, source provenance, no false external-success claims, AI Mitra permission boundaries, and visible offline/sync/provider states remain required.

## 5. Specification and tracker reconciliation

Updated all five module specifications to replace stale statements that module-level capability mapping was still pending with references to the relevant WP-07 proposed mapping and its review limitations. Updated tracker status for these five modules to show first-pass semantic review complete while independent owner, security, privacy and specialist approval remains pending. Specification lifecycle status remains Draft; no module is marked approved, implemented or released.

## 6. Acceptance and closure conditions

- [x] Five R4 Critical module drafts and corresponding mapping rows reviewed.
- [x] Unsupported current-scope capability assignments identified and revised.
- [x] Updated mappings retain exactly 38 unique capability IDs per module.
- [x] Specification wording and tracker review state reconciled.
- [ ] Banking, agricultural-credit, civil-registration and legal specialists assigned and sign off.
- [ ] Independent security/privacy review and data-flow evidence accepted.
- [ ] Source/provider eligibility and jurisdiction evidence accepted where applicable.
- [ ] Synthetic test vectors, abuse tests and acceptance evidence approved.
- [ ] Residual risk owner and final risk tier confirmed.

**Disposition:** Wave A first-pass semantic review complete for five R4 Critical modules. WP07-R082–R084 are Open. WP07-R005 remains Open. This work does not constitute formal approval or implementation/release authorisation.
