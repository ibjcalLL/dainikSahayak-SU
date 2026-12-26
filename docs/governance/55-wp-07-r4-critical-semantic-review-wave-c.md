# WP-07 — R4 Critical Semantic Review, Wave C

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — Capability traceability and specification reconciliation
- Review wave: R4 Critical, Wave C (ten modules)
- Review date: 2026-12-26
- Status: First-pass semantic review and proposed mapping refinements recorded; independent approval pending
- Modules: mod_70, mod_72, mod_81, mod_82, mod_83, mod_84, mod_85, mod_90, mod_100, mod_102

## 1. Scope and method

Reviewed the ten canonical module specifications, their proposed R/O/C/N rows, the 38-capability register and module-specific scope, exclusions, data, consent, external-source, offline and safety provisions. Removed assignments that relied only on generic platform capability lists or implied unapproved providers. Retained conditional assignments only where a bounded user workflow exists and an explicit provider, consent or delivery gate is recorded. Reconciled specification sections and tracker review states.

This is a first-pass internal semantic review, not specialist sign-off, legal advice, security certification, provider approval, implementation validation or release authorisation.

## 2. Module dispositions

| Module | Proposed mapping refinement | Principal boundary / remaining gate |
|---|---|---|
| mod_70 Personal Loan & Debt Manager | Capabilities 11, 26 and 35 moved to N; 27 and 33 remain C. | No automatic payments, UPI processing or fraud scoring. Financial calculations, import provenance, privacy and any future financial adapter require review. |
| mod_72 Personal Income & Tax Record Manager | Capabilities 21 and 35 moved to N; 05, 27 and 33 remain C. | Recordkeeping/checklists are not universal autofill, tax filing or fraud detection. Tax year/jurisdiction and specialist review required. |
| mod_81 Student Attendance & Academic Record Manager | Capability 08 moved C → R; 35 moved C → N. | Guardian-scoped access is foundational for child records; institutional authority, child privacy and retention need specialist review. |
| mod_82 Doctor Appointment & Visit Manager | Capability 35 moved C → N; 08, 27 and 33 remain C. | Appointment reminders and optional family delegation do not constitute fraud detection or an approved booking connector. No diagnosis/triage. |
| mod_83 Health Record & Medical Report Vault | Capabilities 22 and 25 moved C → N; 05, 06, 27 and 33 remain C. | OCR does not verify authenticity or clinical correctness; no DigiLocker/hospital interoperability assumed. Independent cryptographic/key/recovery review mandatory. |
| mod_84 Family Health & Vaccination Tracker | Capabilities 22, 25 and 35 moved C → N; 05, 06, 27 and 33 remain C. | Document references are not authenticity verification; no DigiLocker integration or fraud workflow. No vaccine eligibility/schedule determination. |
| mod_85 Health Insurance & Claim Assistant | Capabilities 22, 24, 25 and 35 moved C → N; 05, 06, 09, 27 and 33 remain C. | Claim preparation is not document verification, government submission, DigiLocker retrieval or fraud scoring. Insurer/TPA adapters unapproved. |
| mod_90 Agricultural Insurance & Claim Assistant | Capabilities 22, 24, 25 and 35 moved C → N; 05, 06, 09, 27 and 33 remain C. | Evidence preservation is not authenticity verification or claim certification; no government gateway/DigiLocker or fraud workflow. Insurer/scheme sources unapproved. |
| mod_100 Password & Digital Account Safety Manager | Capabilities 06, 33 and 35 moved C → N; 27 remains C. | Baseline remains a non-secret Digital Account Safety Assistant, not a password vault, OCR scanner, breach lookup or fraud-scoring engine. |
| mod_102 Village-Specific Products & Artisan Marketplace | Capabilities 21, 23, 24 and 25 moved C → N. | No universal autofill, eSign, government gateway or DigiLocker workflow. Domestic commerce remains phase/provider gated; international phases disabled pending separate approval. |

## 3. Findings added to the remediation register

### WP07-R090 — Payment and fraud-engine scope overreach (mod_70)

- UPI payment integration (11), UPI gateway adapter (26) and advanced fraud/risk detection (35) are not justified by a personal loan/debt recordkeeping module that excludes automatic payment and debt collection.
- Proposed N for 11, 26 and 35. Keep 27 conditional on user-enabled reminder delivery and 33 conditional on a defined, user-authorised import/export contract.
- No bank-data or payment provider is approved.

### WP07-R091 — Tax recordkeeping does not imply autofill or fraud scoring (mod_72)

- Universal form autofill (21) and advanced fraud/risk detection (35) are not part of the current recordkeeping and preparation-checklist scope.
- Proposed N for 21 and 35. Capability 05 remains conditional for user-requested preparation-summary exports; 27/33 require explicit delivery/import-export contracts.
- Tax authority, bank and accounting integrations remain unapproved.

### WP07-R092 — Guardian-scoped child records are a core requirement (mod_81)

- The student module includes an authorised guardian link and critical child-data safeguards; treating family-profile permissions (08) as merely conditional understates the baseline access-control requirement.
- Proposed R for capability 08. Capability 35 is N because no fraud-scoring workflow is specified.
- Institutional authority, guardian scope, correction, audit, retention and anti-profiling controls need independent review.

### WP07-R093 — Appointment management does not imply fraud detection (mod_82)

- No fraud/risk-detection workflow is specified. Capability 35 is proposed N.
- Capabilities 08, 27 and 33 remain conditional for separately authorised family delegation, approved discreet notification delivery and explicit import/export of user-entered visit notes.
- No provider booking adapter is approved; provider evidence is required before a booking is called confirmed.

### WP07-R094 — Health vault storage/OCR is not authenticity verification (mod_83)

- The module stores user-provided health documents and optional OCR text; neither establishes authenticity, clinical correctness or official interoperability.
- Proposed N for capability 22 and 25. Capability 06 remains conditional on explicit OCR use and review.
- Independent threat model, cryptographic/key lifecycle, fail-closed storage, recovery and penetration evidence are mandatory before implementation.

### WP07-R095 — Vaccination records do not imply authenticity, DigiLocker or fraud services (mod_84)

- User-entered vaccination records, source references and schedules do not specify authenticity verification, DigiLocker retrieval or fraud scoring.
- Proposed N for 22, 25 and 35. Keep 06/05/33 conditional for consented OCR and explicit import/export; 27 for approved discreet notification delivery.
- No diagnosis, vaccine eligibility decision, schedule prescription or unverified administration claim.

### WP07-R096 — Health claim preparation does not imply verification or gateway services (mod_85)

- Claim checklists and user-provided policy/bill documents do not specify document authenticity verification, government gateway, DigiLocker retrieval or fraud scoring.
- Proposed N for 22, 24, 25 and 35. OCR/import, document export, reminders and notifications remain conditional and consent-gated.
- No insurer/TPA adapter or automatic claim submission is approved; preserve originals and do not promise reimbursement.

### WP07-R097 — Agricultural claim evidence is not certification or fraud detection (mod_90)

- User observations, photos, policy records and claim preparation do not authenticate evidence, certify loss, submit claims or implement fraud scoring.
- Proposed N for 22, 24, 25 and 35. OCR, evidence export, reminders and notifications remain conditional on user consent and approved contracts.
- Preserve original evidence/timestamps and authoritative deadlines; no insurer/scheme provider is approved.

### WP07-R098 — Digital Account Safety Assistant must not drift into security scanning (mod_100)

- OCR (06), general import/export engine (33) and advanced fraud/risk engine (35) are not justified by non-secret checklists, education and provider-directed incident guidance.
- Proposed N for 06, 33 and 35; 27 remains conditional on user-enabled reminders.
- No password vault, breach lookup, email scanning, SMS interception, credential testing or device-security scan. Any future vault requires separate product approval and independent cryptographic/security gates.

### WP07-R099 — Marketplace must not inherit unrelated identity/signature/government adapters (mod_102)

- Universal form autofill (21), eSign (23), government gateway (24) and DigiLocker (25) are not specified in the domestic-first marketplace workflow.
- Proposed N for 21, 23, 24 and 25. Payment adapters, seller/document verification, notifications, admin console and regional discovery remain conditional on the approved operational phase and provider/legal/security gates.
- Fraud/risk capability 35 remains required in planning for seller/order signals with human review and appeal; it must not silently make consequential decisions. International phases remain disabled until separately approved.

## 4. Positive controls retained

- mod_70/mod_72: no third-party credentials; preserve source data and distinguish user-entered/imported/calculated/provider-confirmed values; no payment, filing or provider success claims.
- mod_81: guardian authority is verified and granular; no biometric surveillance, public ranking, profiling or automatic disciplinary decisions.
- mod_82: appointment requested/pending/confirmed states remain distinct; no medical diagnosis/triage or emergency-response substitution.
- mod_83: object-level authorisation, fail-closed encryption/key handling, no background model training, no family-wide access, original evidence preservation and explicit recipient-copy limitations.
- mod_84: source/effective dates, clinician boundary, child-data safeguards and discreet health notifications.
- mod_85/mod_90: preserve original evidence and provenance; no fabricated records, claim approval predictions, loss certification or automatic filing.
- mod_100: reject and do not persist/echo secrets; provider handoff only; no claim that an account is secure.
- mod_102: exact order confirmation, provider receipt, idempotency, seller verification and moderation/appeal; no holding funds or unsupported export/customs claims.
- All ten: explicit consent, least privilege, offline/sync truthfulness, no false external-success claims and specialist review remain required.

## 5. Artefact and tracker reconciliation

- Updated ten WP-07 mapping rows; each remains a complete 38-ID R/O/C/N partition.
- Updated section 10 in all ten module specifications with proposed classifications and rationale.
- Updated tracker review state to first-pass R4 Critical Wave C complete; independent approvals remain pending.
- No module is marked approved, implemented, tested or released.

## 6. Acceptance and closure conditions

- [x] Ten R4 Critical module drafts and mapping rows reviewed.
- [x] Unsupported current-scope capability assignments refined.
- [x] Guardian-scope requirement corrected for mod_81.
- [x] All ten mapping rows retain 38 unique capability IDs.
- [x] Specifications and tracker review states reconciled.
- [ ] Financial/tax, child/institutional, clinical, health-security, insurance, agricultural and marketplace specialists assigned and sign off.
- [ ] Independent security/privacy reviews and data-flow evidence accepted.
- [ ] Provider eligibility, legal basis, sandbox and operational evidence accepted where relevant.
- [ ] Synthetic tests, abuse tests, accessibility/localisation and recovery evidence approved.
- [ ] Residual risk owners and final risk tiers confirmed.

**Disposition:** Wave C first-pass semantic review complete for ten R4 Critical modules. WP07-R090–R099 are Open. WP07-R005 remains Open. First-pass review is not formal approval, implementation or release authorisation.
