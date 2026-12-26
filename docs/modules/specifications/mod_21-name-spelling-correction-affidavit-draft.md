# Name / Spelling Correction Affidavit Draft — Detailed Module Specification

- Module ID: mod_21
- Exact catalogue name: Name / Spelling Correction Affidavit Draft
- Specification version: 0.1
- Status: Draft — first-pass WP-07 R3 High Wave D semantic review complete; independent legal/identity-security/privacy approval pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and outcomes

**Domain:** Identity-document correction preparation.

Prepare a factual, editable affidavit/request draft and checklist for a user seeking correction of a name or spelling mismatch.

The module provides user-controlled document preparation. It does not issue an official document, make a legal/medical/education/employment determination or imply that an external party has accepted a request.

## 2. Scope and exclusions

### In scope
User-entered current and desired spelling, document discrepancy table, supporting-document checklist, draft generation and export.

### Explicitly out of scope
Legal advice, identity verification, guarantee of acceptance, notarisation, gazette publication, official record change or submission.

## 3. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-001 | The module explains its purpose, limits, data use and offline status before collecting information. | Must |
| FR-002 | The user can review, correct and remove all entered values before generating an output. | Must |
| FR-003 | The module preserves provenance and distinguishes user-reported facts from verified external status. | Must |
| FR-004 | The module provides a clear draft/preview/export flow and never performs an unauthorised external action. | Must |
| FR-005 | Prepare a factual, editable affidavit/request draft and checklist for a user seeking correction of a name or spelling mismatch. | Must |
| FR-006 | User-entered current and desired spelling, document discrepancy table, supporting-document checklist, draft generation and export. | Must |

## 4. User journey and states

1. User chooses the relevant document/request type and sees limitations.
2. User enters only the minimum information needed; optional sensitive fields remain optional.
3. The module validates completeness and flags uncertainty without inventing facts.
4. User reviews the full draft, including names, dates, recipient and attachments checklist.
5. User explicitly chooses save, export or share; sharing requires recipient/audience confirmation.
6. The module records local draft and user-reported progress separately from any verified external status.

States: New → Editing → Validation required → Review → Saved locally → Waiting to sync → Synced. External submission, delivery, issuance or approval is not a baseline state. If later integrated, provider-pending and provider-confirmed states require a separately approved contract.

## 5. Inputs, validation and outputs

**Candidate inputs:** Names and document references are highly sensitive; mask identifiers; require user review of every spelling and supporting fact.

Validate field type, length, date ordering, consistency and required/optional status. Preserve exact user-confirmed names, dates and statements. Unknown facts remain blank or explicitly unknown. Outputs are editable drafts, checklists and user-requested exports with generation date and clear draft status.

## 6. Data classification and lifecycle

| Data class | Examples | Controls |
|---|---|---|
| Personal | Names, contact, relationship and institution/employer details | Minimise, purpose limitation, correction/export/deletion |
| Sensitive | Names and document references are highly sensitive; mask identifiers; require user review of every spelling and supporting fact. | Encryption, least privilege, masking, no raw content in analytics |
| Operational | IDs, timestamps, sync state, error codes | Minimise; no secrets or full identifiers in logs |

Retention period, legal basis, backup expiry, data residency and cross-border processing require privacy/legal review. User content is not used for model training by default.

## 7. Roles, permissions and consent

The record owner controls access. Parent/guardian or delegated access must be explicitly established where relevant; family or workplace relationship alone does not grant access. Re-check authorisation on every read, edit, export and share. Sensitive exports require confirmation and re-authentication where appropriate. No public sharing by default.

## 8. Offline, sync and recovery

**Offline classification:** Drafting offline; affidavit format, stamp duty, notarisation and gazette requirements require current jurisdiction-specific authoritative review.

Draft creation and local preview should work offline where supported. Use stable IDs, versioned mutations, idempotency keys and account/device-scoped queues. No silent overwrite; conflicts must be visible and recoverable. Account switching/logout must isolate pending data. Export failures, storage exhaustion and permission revocation need clear recovery messages.

## 9. External sources and integrations

**Dependencies:** Document generation, localisation, consent, secure storage only after review; official authority integration not approved.

No provider or institution integration is approved. Institution-specific requirements, deadlines, fees or legal rules must display authoritative source, geography and effective/retrieval date. Future integration requires permitted-use/legal review, consent, security assessment, sandbox evidence, monitoring, rate/cost limits, incident contact and fallback.

## 10. Shared platform capability dependencies — WP-07 first-pass review

**Proposed Required (R):** 02, 03, 05, 10, 16, 17, 18, 34, 36, 37

**Proposed Optional (O):** 01, 04, 07, 13, 19, 29, 31, 32

**Proposed Conditional (C):** None

**Proposed Not applicable (N):** 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38

Rationale: The module accepts user-entered names and document references, prepares a discrepancy table, affidavit/request draft and checklist. It does not autofill an external form, verify identity/document authenticity or create a digital signature/eSign workflow. Export is document generation, not structured data exchange. Privacy, accessibility, audit, offline and recovery remain platform-wide controls; these are not a grant of module-level authority to perform external actions. All classifications remain proposals pending specialist and architecture approval.
## 11. AI Mitra boundaries

AI Mitra may explain the workflow, translate user-provided content and draft text from explicit user instructions. It must not invent facts, signatures, seals, medical certificates, approvals or legal conclusions; expose hidden records; or bypass permissions. Before export/share, show the exact final content and obtain user confirmation. Offline guidance is deterministic and local where available.

## 12. UX, accessibility and localisation

Provide equivalent Android and responsive web flows, keyboard/screen-reader operation, visible labels, scalable text, high contrast and non-colour-only status. Bengali, Banglish, Hindi, Hinglish and English require reviewed terminology and task-based testing. Preserve original names and identifiers; allow user-confirmed transliteration rather than automatic identity changes.

## 13. Safety and threat controls

**Module-specific safety focus:** Never infer legal identity from OCR or documents; do not alter identity records; no fabricated declarations; preserve exact user-confirmed spellings.

| Threat | Control |
|---|---|
| Fabricated facts or official appearance | User-confirmed fields, draft watermark/label and no fake signature/seal |
| Sensitive data exposure | Minimisation, encryption, least privilege and privacy-safe logs |
| Unauthorised sharing | Explicit audience/recipient confirmation and access audit |
| Stale or jurisdictionally wrong guidance | Authoritative source, date, applicability and visible uncertainty |

## 14. Observability and operations

Collect privacy-safe metrics only: workflow completion, validation categories, errors, export outcomes and sync status. Do not log document text, health details, student records, identity identifiers or dispute evidence. Audit access, permission changes, exports, sharing, deletion and consequential actions. Define incident owner, retention, support escalation, feature flags and rollback before production.

## 15. Acceptance criteria

| ID | Given / When / Then | Test level |
|---|---|---|
| AC-001 | No generated output contains facts, signatures, approvals or evidence not supplied and confirmed by the user. | Unit / integration / E2E as appropriate |
| AC-002 | Sensitive data is minimised, access-controlled and excluded from analytics and ordinary logs. | Unit / integration / E2E as appropriate |
| AC-003 | Draft, request, reminder or template status is never represented as official approval or issuance. | Unit / integration / E2E as appropriate |
| AC-004 | Offline operation does not claim external verification, submission or delivery. | Unit / integration / E2E as appropriate |

Use synthetic fixtures only. Add specialist-reviewed content examples, boundary cases, language variants and evidence links before implementation. No tests are claimed as executed.

## 16. Dependencies and open decisions

- **Primary risks:** Never infer legal identity from OCR or documents; do not alter identity records; no fabricated declarations; preserve exact user-confirmed spellings.
- **Shared capability mapping:** Pending module-specific WP-03 reconciliation.
- **Open decisions:** owners/reviewers; final risk tier; schema/API; retention/legal basis; template and jurisdiction review; language UX; test vectors; release tier.
- **Blockers:** specialist review, security/privacy review, capability/API reconciliation and accountable owners.
- **Risk acceptance:** none recorded.

## 17. Release recommendation and readiness

**Release recommendation:** Open. This draft does not select Stable Release, Advanced or Supreme Ultra placement and is not implementation approval.

### Definition of Ready
- [ ] Product/domain and engineering owners assigned.
- [ ] Specialist reviewer and risk tier confirmed.
- [ ] Data classification, permissions and retention reviewed.
- [ ] API and shared capability mappings approved.
- [ ] Offline and recovery behaviour reviewed.
- [ ] UX, accessibility and language acceptance criteria approved.
- [ ] Synthetic tests and evidence plan approved.

### Definition of Done for this draft
- [x] Purpose, scope and exclusions recorded.
- [x] Functional requirements and acceptance criteria drafted.
- [x] Data, permissions, offline, AI Mitra and risk boundaries recorded.
- [ ] Formal domain, security/privacy and accessibility reviews complete.
- [ ] WP-03 capability mapping and API/data contracts approved.
- [ ] Implementation, tests and release evidence linked.

**Current disposition:** Draft for review; not approved, implemented, tested or released.
