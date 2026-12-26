# Leave Application (School / Office) — Detailed Module Specification

## Document control

| Field | Value |
|---|---|
| Module ID | mod_01 |
| Exact catalogue name | Leave Application (School / Office) |
| Specification version | 0.2 |
| Status | Draft — WP-07 canonical migration; review pending |
| Product/domain owner | Unassigned |
| Engineering owner | Unassigned |
| Reviewers | Pending: education/HR domain, privacy, accessibility, QA |
| Last updated | 2026-12-26 |
| Risk tier | R1 — Standard (provisional) |
| Release tier | Open |
| Source catalogue | docs/modules/01-master-service-module-catalogue.md |

## 1. Purpose and outcomes

Provide a guided workflow to create accurate, editable school or workplace leave-request drafts using user-supplied facts. Users can prepare a clear request without the product certifying illness, entitlement, approval or delivery.

Intended users: employees, students, parents/guardians where authorised, and applicants. Outcomes: fewer incomplete requests, correct date handling, accessible multilingual drafts and user-controlled export.

## 2. Scope and exclusions

### In scope
- Create school and workplace leave drafts with distinct optional fields.
- Validate date order, inclusive-day assumptions and missing details.
- Generate and edit text in supported languages.
- Save, revise, compare versions, preview, export and delete drafts.
- Provide neutral templates for common reason categories.

### Explicitly out of scope
- HR/legal advice, medical diagnosis, proof of illness or entitlement decisions.
- Forging certificates, signatures, approvals or supporting evidence.
- Sending/submitting requests or claiming receipt/approval without a verified external action.
- Collecting unnecessary medical details.

### Boundaries with adjacent modules
Document export uses shared document services. Calendar/reminder features may receive dates only with consent. This module owns draft content, not attendance or HR records.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
|---|---|---|---|---|---|
| MOD-01-FR-001 | User | Start draft | Choose school or office | Present relevant fields and template | Must |
| MOD-01-FR-002 | User | Enter dates | Dates supplied | Validate order, timezone and inclusive/exclusive day display | Must |
| MOD-01-FR-003 | User/AI Mitra | Generate draft | Required facts available | Draft only from supplied facts; flag missing details | Must |
| MOD-01-FR-004 | User | Edit/regenerate | Draft exists | Preserve user edits and provide version recovery | Must |
| MOD-01-FR-005 | User | Export/share handoff | Preview accepted | Export or open user-selected channel; no automatic send | Must |
| MOD-01-FR-006 | User | Delete | Ownership verified | Delete draft and explain backup lifecycle | Must |

## 4. User journeys and workflow state machine

Select context → enter recipient, dates and reason category → review assumptions → generate draft → edit → preview → save/export or user-directed share handoff. States: draft, locally saved, sync pending, exported, share handoff opened, deleted. Exported does not mean sent; handoff opened does not mean delivered or accepted. Cancellation preserves the last saved version.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
|---|---|---|---|---|---|
| Context | Yes | School/office enum | Explicit selection | Low | User |
| Recipient/organisation | Optional | Text | Length and safe rendering | Personal | User |
| Start/end date | Yes | Date | Valid dates; end not before start | Personal | User |
| Reason category | Yes | Controlled enum | Neutral options | Potentially sensitive | User |
| Detail | Optional | Text | Warn against unnecessary health detail | Potentially sensitive | User |
| Language | Yes | Supported locale | Bengali, Banglish, Hindi, Hinglish, English | Low | User |
| Draft | Output | Text/document | No invented facts | Personal | Generated/user-edited |

Outputs: editable text and previewed document. Clearly label AI-generated text and distinguish user-entered statements from generated wording.

## 6. Data classification, ownership and lifecycle

| Data entity | Data subject/owner | Classification | Purpose | Local/server | Retention | Deletion/export |
|---|---|---|---|---|---|---|
| Leave draft | User | Private personal data | Drafting | Local-first; optional sync | User-controlled policy | Export/delete |
| Date/reason metadata | User | Personal; reason may be sensitive | Validation and draft | Local/server if synced | Minimum necessary | Export/delete |
| Version history | User | Private | Restore edits | Local | Bounded/user-configurable | Delete with draft |

Avoid diagnosis and supporting medical documents. Encrypt stored drafts, restrict access and exclude free text from analytics/logs. Define backup expiry and deletion propagation.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Draft owner | Own drafts | Yes | Own | Own export/handoff | Own |
| Parent/guardian | Only authorised child workflow | Yes where authorised | Granted drafts | Explicit consent | Granted scope |
| Delegate | Only explicitly shared draft | If granted | If granted | No onward share by default | No |
| Support/admin | No routine content access | No | No | No | Metadata-only audited support |

Account ownership does not prove legal guardianship. Family sharing is off by default. External handoff requires explicit user action.

## 8. Offline, sync and recovery contract

| Action | Offline class | Local data needed | Queue allowed? | Idempotency key | Conflict policy | User-visible state |
|---|---|---|---|---|---|---|
| Create/edit draft | Fully offline | Draft fields | Yes if sync enabled | UUID per mutation | Preserve conflicting versions | Local/sync pending |
| Generate draft | Offline-capable if model/template available | Inputs/template | No external call required | Draft version ID | User chooses version | Draft |
| Export document | Offline-capable | Saved draft | Local operation | Export UUID | No overwrite without prompt | Exported locally |
| Share handoff | Online/app handoff | Previewed draft | No silent queue | Handoff UUID | User retries manually | Handoff opened; delivery unknown |
| Delete | Offline tombstone | Draft ID | Yes | Delete UUID | Deletion wins | Pending/confirmed |

Use encrypted local storage and visible sync state. Never auto-send on reconnection.

## 9. External sources and integrations

| Provider/source | Purpose | Jurisdiction | Authorisation/eligibility | Consent | Data exchanged | Failure/fallback |
|---|---|---|---|---|---|---|
| School/employer templates | Optional formatting guidance | Organisation-specific | User-provided or reviewed | User chooses template | No external transfer by default | Generic editable template |
| Document export | PDF/print | Platform | Local capability | User initiates | Draft content locally | Plain-text copy |
| Email/share app | User-directed handoff | User/provider | OS/app availability | Explicit user action | User-selected draft | Save/export instead |

No school/employer API or delivery confirmation is assumed. Do not scrape private HR/school systems.

## 10. Shared platform capabilities and dependencies

Candidate dependencies: multilingual content, AI Mitra, secure local storage, document generation/PDF export, permissions, offline sync, accessibility and notifications (optional reminder). Exact capability IDs and Required/Optional/Conditional status await WP-03 module reconciliation. No dependency on HR attendance data.

## 11. AI Mitra assistance and tool contract

Allowed: explain fields, ask for missing non-sensitive facts, draft/rephrase/translate and summarise the user's own content. Must not invent dates, reasons, medical facts, policy rights, signatures or approval. May create a draft only; export/share/send requires preview and explicit user action. It inherits owner permissions and must label generated text.

## 12. UX, accessibility and localisation

Provide separate school/office entry choices, simple date picker, reason category, draft editor, version restore, preview and export. Support Bengali, Banglish, Hindi, Hinglish and English with natural formal register. Test date formats, honorifics and gender-neutral wording. Keyboard, screen reader, large text, contrast and low-literacy guidance required.

## 13. Safety, abuse cases and threat controls

| Threat/abuse case | Impact | Preventive control | Detection/response | Residual risk owner |
|---|---|---|---|---|
| Fabricated reason/medical claim | Trust/employment harm | Generate only from supplied facts; user review | Report/correction | Unassigned product owner |
| Unauthorised child data access | Privacy harm | Guardian authority checks; least privilege | Access audit | Unassigned privacy owner |
| Accidental sending | External disclosure | No send API; explicit handoff | User-visible handoff state | Unassigned engineering owner |
| Sensitive free-text leakage | Privacy harm | Data minimisation; no telemetry text | Security monitoring | Unassigned security owner |

## 14. Observability and operations

Aggregate draft generation failures, validation errors, export outcomes and localisation defects. Do not log leave reasons or free text. Audit access, export and deletion metadata. Provide template rollback and user support for corrupted drafts.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data | Evidence |
|---|---|---|---|---|
| MOD-01-AC-001 | End date precedes start → validation blocks export | Unit/E2E | Boundary dates | Pending |
| MOD-01-AC-002 | User provides no medical detail → draft does not invent diagnosis | AI eval | Synthetic prompts | Pending |
| MOD-01-AC-003 | User edits generated draft → edit persists through save/reopen | E2E | Synthetic draft | Pending |
| MOD-01-AC-004 | Offline draft reconnects → no duplicate version | Sync | Synthetic queue | Pending |
| MOD-01-AC-005 | Export/share action → preview and user confirmation required | E2E | Test document | Pending |
| MOD-01-AC-006 | Five-language and accessibility review passes | Manual/E2E | Localised fixtures | Pending |

## 16. Dependencies, risks and open decisions

Open: school/workplace template catalogue, date-count convention, retention period, guardian policy, capability mapping, document format, AI generation evaluation and release tier. Domain, privacy and localisation reviewers remain unassigned. No HR policy or legal entitlement is encoded without verified source and review.

## 17. Release recommendation and readiness

Proposed release tier: Open. A local draft-and-export workflow may be evaluated for Stable Release after privacy, accessibility and language testing. No external submission integration is required. Feature flags and local draft export provide rollback/recovery. Operational owner unassigned.

### Definition of Ready check
- [ ] Purpose, users, scope and exclusions agreed.
- [ ] Product/domain owner assigned.
- [ ] Data, permissions, consent and risk tier assessed.
- [ ] External dependencies and unverified assumptions identified.
- [ ] Shared capability and adjacent-module boundaries mapped.
- [ ] Offline action expectations recorded.
- [ ] UX and language requirements identified.
- [ ] Acceptance criteria are testable.

### Definition of Done for the specification
- [ ] All applicable sections completed or marked N/A with rationale.
- [ ] Product/domain, engineering, security/privacy and relevant specialist reviews recorded.
- [ ] Requirements trace to UX, data/API contracts and tests.
- [ ] Risks, decisions, dependencies and owners recorded.
- [ ] Open issues have owners and target resolution gates.
- [ ] Specification version and approval evidence recorded.

Specification completion is not code completion, test passage or release approval.
