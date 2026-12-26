# Leave Application (School / Office) — Detailed Module Specification

- Module ID: mod_01
- Exact catalogue name: Leave Application (School / Office)
- Specification version: 0.1
- Status: Draft — WP-05 Batch 01; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R1 — Standard (provisional)
- Release tier: Open; no Stable Release decision
- Shared capability mapping: Pending module-specific WP-03 reconciliation
- Last updated: 2026-12-26

## 1. Purpose and intended users

A guided drafting workflow for school or workplace leave requests using user-supplied facts. It creates editable drafts and never certifies illness, approves leave or sends a request without explicit user action.

**Intended users:** Students, parents/guardians where authorised, employees and applicants.

## 2. Primary user journey

Capture recipient/context, leave dates, reason category and optional user-written detail; validate date order; generate a structured editable draft; preview, revise, export/share through the user's chosen channel; retain a local draft history under user control.

## 3. Functional requirements

FR-001 Draft: create a draft from required user inputs and clearly mark generated text as a draft. FR-002 Dates: reject end dates before start dates and surface inclusive-day assumptions. FR-003 Review: allow edit, regenerate selected paragraph and restore prior version. FR-004 Export: produce a preview before file creation or share handoff. FR-005 Delete: allow user-controlled draft deletion with confirmation.

## 4. Data model and classification

Draft: recipient, organisation type, dates, reason category, optional user text, language, status, created/updated timestamps. Avoid collecting diagnosis or unnecessary medical detail. User identity and owner derived from account context.

Data retention, export, deletion, backup and audit semantics must be aligned with the platform privacy/security policies before approval. Do not place secrets or sensitive content in telemetry.

## 5. API and integration boundary

Local draft CRUD; optional document export through shared document capability. No school/employer API assumed. No submission endpoint in baseline.

Proposed API operations (names are logical, not frozen endpoints): create/update workspace; list/read workspace; validate or calculate; generate preview; export; delete/archive where applicable. Every operation must enforce authenticated ownership, schema validation, idempotency for retried mutations, safe errors and audit requirements. Final endpoint and event contracts require architecture/API review.

## 6. UX and screen states

Form, validation summary, draft editor, preview, language selector, export/share confirmation, draft list and empty/error states. Clearly label AI-generated text and user-provided facts.

Every screen must include loading, empty, validation, permission-denied, offline, stale-data, retry and recoverable-error states where applicable. Bengali, Banglish, Hindi, Hinglish and English require terminology review; accessibility includes keyboard, screen-reader, text scaling and contrast checks.

## 7. Security, privacy and AI Mitra

Owner-only by default; guardian use requires appropriate authority. AI Mitra may draft and explain, but cannot send or assert approval. Sensitive free text excluded from telemetry.

Apply least privilege, explicit consent, data minimisation, secure storage/transport, account isolation, user-visible provenance and auditable state transitions. AI Mitra is an assistant interface, not an authority escalation path; it inherits the same module permissions and confirmation requirements.

## 8. Offline and sync behaviour

Create/edit/export draft can work offline. Any share action requires explicit online/app handoff and user confirmation; sync drafts only under account policy.

Sync must use stable operation IDs, server-authoritative ownership/versioning, idempotent retries and visible conflict resolution. Never silently overwrite user data. Any offline limitation must be visible before the user relies on the action.

## 9. Acceptance criteria

Draft content accurately reflects supplied dates and facts; invalid date range blocked; output editable; generated draft visibly identified; no claim of submission; language and accessibility review passes.

Additional cross-cutting acceptance:
- All mutation paths enforce owner and role permissions.
- All external facts show source and freshness where relevant.
- All user-visible outcomes distinguish draft, locally saved, queued, provider-confirmed and completed states.
- Error, cancellation and retry paths do not create duplicate effects.
- Required accessibility and five-language test evidence is recorded.

## 10. Risks, exclusions and open decisions

No legal/HR advice, no medical diagnosis, no proof of entitlement, no automatic delivery, no employer/school integration. Jurisdiction/employer-specific formats require reviewed content.

Open decisions: named domain/security reviewers; exact jurisdiction/content sources; capability mapping; field-level retention; API schema; numerical performance budgets; target device/browser matrix; release classification. Risk tier is provisional and must be confirmed using the WP-02 rubric.

## 11. Review and approval record

| Review | Reviewer | Outcome | Evidence/date |
|---|---|---|---|
| Product/domain | Unassigned | Pending | — |
| Engineering/API | Unassigned | Pending | — |
| Security/privacy | Unassigned | Pending | — |
| UX/accessibility/localisation | Unassigned | Pending | — |
| QA | Unassigned | Pending | — |

Approval of this specification, if later granted, does not itself authorise implementation, external integration or release.
