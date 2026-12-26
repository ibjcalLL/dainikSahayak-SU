# WP-07 — R4 Critical Semantic Review, Wave B

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — Capability traceability and specification reconciliation
- Review wave: R4 Critical, Wave B (five modules)
- Review date: 2026-12-26
- Status: First-pass semantic review and proposed mapping refinements recorded; independent approval pending
- Modules: mod_29, mod_32, mod_36, mod_55, mod_63

## 1. Scope and method

Reviewed the five canonical module specifications, their WP-07 R/O/C/N mapping rows, the 38-capability register and the current scope/exclusion, data, consent, offline, external-source and safety provisions. Tested whether each conditional or optional capability is supported by an explicit workflow in the current draft, rather than assuming an integration merely because the platform offers an adapter. Refined unsupported assignments, updated specification mapping sections and reconciled tracker status.

This is first-pass internal semantic review only. It is not independent specialist sign-off, legal advice, security certification, provider approval, implementation validation or release authorisation.

## 2. Module dispositions

| Module | Review result | Proposed mapping refinements | Remaining gates |
|---|---|---|---|
| mod_29 Aadhaar / PAN / Voter ID Helper | Scope is public guidance and user checklist only; expressly excludes identity verification, portal login, submission, document image storage and KYC. | Capabilities 21, 22, 24 and 25 moved to N; capability 35 moved to N. | Identity/privacy/legal review; official source allowlist and freshness evidence; secret-input rejection tests. |
| mod_32 Old Age / Widow Pension Application | Preparation only; no eligibility adjudication, pension approval, government submission or legal determination. | Capabilities 06, 21, 22, 24 and 25 moved to N; capability 35 moved to N. Capabilities 09 and 27 remain conditional on user-enabled reminders and approved delivery channels. | Welfare-scheme/jurisdiction review; sensitive bereavement and household data safeguards; accessibility and source freshness. |
| mod_36 Income & Scholarship Certificate Draft | User-reviewed request and scholarship checklist; no income certification, certificate issuance, eligibility decision or submission. | Capabilities 06, 21, 22, 24 and 25 moved to N; capability 35 moved to N. Capabilities 09, 27 and 33 remain conditional on reminder preferences and explicit import/export contracts. | Finance/welfare and education specialist review; minor/guardian controls; data minimisation and jurisdictional source review. |
| mod_55 Crop Disease Identification Assistant | Image-based assessment is distinct from OCR; model/provider is not selected or approved, and diagnostic suggestions must abstain outside validated crop-region coverage. | Capabilities 06, 27 and 35 moved to N. Capabilities 05 and 33 remain conditional for user-requested export/import only. | Agronomist/plant-pathologist review; model validation and dataset provenance; image consent, retention and security review. |
| mod_63 Family Document Vault | Explicit grants, encryption, audit, export/deletion and user-reviewed OCR metadata are in scope; no authenticity-verification or DigiLocker retrieval workflow. | Capabilities 22 and 25 moved to N. Capabilities 05, 06, 27 and 33 remain conditional with stated boundaries. | Independent security architecture, cryptographic/key lifecycle and recovery review; privacy/legal, child-data and accessibility review; penetration and restore evidence. |

## 3. Findings added to the remediation register

### WP07-R085 — Identity helper capability overreach (mod_29)

- Current scope: source-linked guidance, non-secret checklist, independently opened official links.
- Issue: universal form autofill, authenticity verification, government gateway, DigiLocker and advanced fraud detection were not supported by specified workflows; identity/KYC operations are expressly excluded.
- Proposed disposition: capabilities 21, 22, 24, 25 and 35 are Not applicable in the current scope.
- Reopen only after a reviewed scope change, documented user need, lawful basis, explicit consent, provider eligibility, security/privacy controls and specialist approval.

### WP07-R086 — Pension preparation capability overreach (mod_32)

- Issue: OCR, autofill, authenticity verification, eSign, government gateway, DigiLocker and fraud detection are not specified in the preparation-only workflow.
- Proposed disposition: capabilities 06, 21, 22, 24, 25 and 35 are Not applicable. Capabilities 09 and 27 remain Conditional only for user-enabled reminders and approved delivery channels.
- Welfare eligibility and benefit decisions remain with the competent authority; no external submission or status claim is implied.

### WP07-R087 — Income/scholarship draft capability overreach (mod_36)

- Issue: OCR, universal autofill, authenticity verification, eSign, government gateway, DigiLocker and fraud detection are not justified by the current user-reviewed draft scope.
- Proposed disposition: capabilities 06, 21, 22, 24, 25 and 35 are Not applicable. Capabilities 09, 27 and 33 remain Conditional for user-enabled reminders, approved delivery channels and explicit import/export contracts.
- Minor/student data, guardian authority and sensitive financial/household information require separate specialist and privacy review.

### WP07-R088 — Crop image inference must not be conflated with OCR (mod_55)

- Issue: capability 06 is OCR/document scanning, not crop-image inference. A candidate image model/provider is not selected, validated or approved. Notifications and fraud detection are not current module workflows.
- Proposed disposition: capabilities 06, 27 and 35 are Not applicable. Capabilities 05 and 33 remain Conditional for user-requested assessment export/import.
- No diagnosis, chemical prescription or model-backed assessment may be released without crop-region validation, provenance, abstention behaviour and local agronomist/plant-pathologist approval.

### WP07-R089 — Family vault authenticity and DigiLocker boundary (mod_63)

- Issue: the module stores user-provided documents and offers optional OCR metadata extraction; neither storage nor OCR establishes authenticity. No DigiLocker retrieval workflow is specified.
- Proposed disposition: capabilities 22 and 25 are Not applicable. Capabilities 05, 06, 27 and 33 remain Conditional under explicit export/OCR/reminder/import-export contracts.
- Health records remain separately governed by mod_83. A family relationship grants no automatic access; original documents must remain immutable through editor workflows. Cryptographic design, key recovery, backup restoration, revocation and cached-copy limitations require independent security review.

## 4. Positive controls retained

- mod_29: no full identity numbers, OTPs, PINs, passwords, biometrics, tokens, portal login, scraping or application submission; source-dated official links only.
- mod_32: no inferred widowhood/disability/category, no guaranteed eligibility/benefit, and no unverified official status.
- mod_36: no fabricated income/evidence, no income certification, and separately approved guardian safeguards for minors.
- mod_55: image upload requires explicit consent; no model training without separate informed opt-in; no definitive diagnosis or unapproved pesticide instructions; abstain when model/source coverage is inadequate.
- mod_63: per-document least-privilege grants, re-check permissions on access, encryption, audit, export/deletion, no public links by default, no unrelated AI training, no automatic family access, and no mutation of vault originals.
- All five: source provenance, privacy minimisation, transparent offline/sync/provider state, correction/deletion rights, user confirmation for consequential actions and no false external-success claims remain required.

## 5. Artefact and tracker reconciliation

- Updated the five WP-07 mapping rows; each still contains exactly 38 distinct capability IDs.
- Updated sections 10 in all five module specifications with explicit R/O/C/N partitions and rationale.
- Replaced stale pending-mapping language where applicable.
- Updated the tracker to show first-pass R4 Critical Wave B semantic review complete; independent approval remains pending.
- No module is marked approved, implemented, tested or released.

## 6. Acceptance and closure conditions

- [x] Five R4 Critical module drafts and mapping rows reviewed.
- [x] Unsupported capability assignments refined against current scope.
- [x] All five mapping rows retain exactly 38 unique capability IDs.
- [x] Module specifications and tracker review states reconciled.
- [ ] Identity/privacy/legal, welfare, education/finance and agricultural specialists assigned and sign off.
- [ ] mod_63 independent security architecture, key management, restore and penetration evidence accepted.
- [ ] Official source/provider eligibility and jurisdiction evidence accepted where applicable.
- [ ] Synthetic tests, abuse tests, localisation and accessibility evidence approved.
- [ ] Residual risk owners and final risk tiers confirmed.

**Disposition:** Wave B first-pass semantic review complete for five R4 Critical modules. WP07-R085–R089 are Open. WP07-R005 remains Open. Mapping completeness and first-pass review do not constitute formal approval or implementation/release authorisation.
