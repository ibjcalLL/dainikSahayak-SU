# Ration Card Member Add / Name Correction — Detailed Module Specification

- Module ID: mod_18
- Exact catalogue name: Ration Card Member Add / Name Correction
- Specification version: 0.1
- Status: Draft — WP-05 Batch 01; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Shared capability mapping: Pending module-specific WP-03 reconciliation
- Last updated: 2026-12-26

## 1. Purpose and intended users

Help a user understand a ration-card change process, organise required information and prepare a draft/checklist. Official eligibility, records and submission remain with the competent authority.

**Intended users:** Ration-card holder, authorised household representative and eligible applicants.

## 2. Primary user journey

Select change type; capture minimum household/application details; show jurisdiction-configured checklist and source date; validate completeness; prepare editable draft/checklist; guide user to official channel without impersonating it.

## 3. Functional requirements

FR-001 Change type: support add-member and name-correction as distinct journeys. FR-002 Checklist: show requirements with jurisdiction and last-verified date; unknown rules shown as unverified. FR-003 Data validation: flag missing or inconsistent fields without deciding eligibility. FR-004 Draft: create editable application text and document checklist. FR-005 Handoff: show official destination only after verified source review; no automatic submission.

## 4. Data model and classification

Application workspace, applicant/household member details, relationship and supporting-document checklist. High sensitivity; avoid storing full identity numbers or document images unless necessary and separately approved.

Data retention, export, deletion, backup and audit semantics must be aligned with the platform privacy/security policies before approval. Do not place secrets or sensitive content in telemetry.

## 5. API and integration boundary

No government API assumed. Optional official portal link directory must be verified and maintained; no credential capture or browser automation in baseline.

Proposed API operations (names are logical, not frozen endpoints): create/update workspace; list/read workspace; validate or calculate; generate preview; export; delete/archive where applicable. Every operation must enforce authenticated ownership, schema validation, idempotency for retried mutations, safe errors and audit requirements. Final endpoint and event contracts require architecture/API review.

## 6. UX and screen states

Change-type choice, household detail form, evidence checklist, draft review, official-channel guidance, saved application workspace and deletion controls.

Every screen must include loading, empty, validation, permission-denied, offline, stale-data, retry and recoverable-error states where applicable. Bengali, Banglish, Hindi, Hinglish and English require terminology review; accessibility includes keyboard, screen-reader, text scaling and contrast checks.

## 7. Security, privacy and AI Mitra

Only account owner or explicitly authorised representative. Minor/household member data needs lawful guardian/representative controls. AI Mitra cannot determine eligibility or submit.

Apply least privilege, explicit consent, data minimisation, secure storage/transport, account isolation, user-visible provenance and auditable state transitions. AI Mitra is an assistant interface, not an authority escalation path; it inherits the same module permissions and confirmation requirements.

## 8. Offline and sync behaviour

Offline drafting and checklist available; official rules/links require online freshness check. Clearly show cached content date and stale status.

Sync must use stable operation IDs, server-authoritative ownership/versioning, idempotent retries and visible conflict resolution. Never silently overwrite user data. Any offline limitation must be visible before the user relies on the action.

## 9. Acceptance criteria

Two journeys remain distinct; missing fields flagged; jurisdiction/source freshness visible; draft editable; no eligibility guarantee; no submission-success claim; deletion and access controls tested.

Additional cross-cutting acceptance:
- All mutation paths enforce owner and role permissions.
- All external facts show source and freshness where relevant.
- All user-visible outcomes distinguish draft, locally saved, queued, provider-confirmed and completed states.
- Error, cancellation and retry paths do not create duplicate effects.
- Required accessibility and five-language test evidence is recorded.

## 10. Risks, exclusions and open decisions

No Aadhaar authentication, government database access, eligibility decision, guaranteed approval or automated portal submission. State-specific rules require authoritative review.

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
