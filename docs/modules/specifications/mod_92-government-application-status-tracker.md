# Government Application Status Tracker — Detailed Module Specification

- Module ID: mod_92
- Exact catalogue name: Government Application Status Tracker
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

Help users track status updates they enter or obtain from an official source, and optionally retrieve status only through a verified, authorised provider integration. The app must distinguish user-entered status from verified provider status.

**Intended users:** Applicants, authorised representatives and support staff under explicit access grants.

## 2. Primary user journey

Create a tracking record with agency, application type, masked reference and date; add user-observed status; display provenance and timestamp; remind user to check official source; integrate only after provider/legal approval and user consent.

## 3. Functional requirements

FR-001 Record: create an application tracker with minimal reference data and agency. FR-002 Manual update: user records status with source/date and optional note. FR-003 Verified update: label provider-fetched status with provider, timestamp and reference. FR-004 Reminder: schedule follow-up reminders without claiming agency action. FR-005 Correction: allow correction of user-entered status while preserving audit history.

## 4. Data model and classification

Agency, application category, masked reference token, submitted date, user-entered status, provenance, checked timestamp, provider response metadata where authorised. Avoid storing full credentials or unnecessary identity data.

Data retention, export, deletion, backup and audit semantics must be aligned with the platform privacy/security policies before approval. Do not place secrets or sensitive content in telemetry.

## 5. API and integration boundary

Manual tracking baseline. Provider status adapter only after agency/API eligibility, terms, security and consent review. No portal scraping or credential sharing.

Proposed API operations (names are logical, not frozen endpoints): create/update workspace; list/read workspace; validate or calculate; generate preview; export; delete/archive where applicable. Every operation must enforce authenticated ownership, schema validation, idempotency for retried mutations, safe errors and audit requirements. Final endpoint and event contracts require architecture/API review.

## 6. UX and screen states

Tracker list, add record, status timeline, provenance badge, reminder editor, official-source handoff and data deletion.

Every screen must include loading, empty, validation, permission-denied, offline, stale-data, retry and recoverable-error states where applicable. Bengali, Banglish, Hindi, Hinglish and English require terminology review; accessibility includes keyboard, screen-reader, text scaling and contrast checks.

## 7. Security, privacy and AI Mitra

Owner-only by default; explicit delegated access. AI Mitra may summarise recorded status but cannot claim official verification unless source proves it.

Apply least privilege, explicit consent, data minimisation, secure storage/transport, account isolation, user-visible provenance and auditable state transitions. AI Mitra is an assistant interface, not an authority escalation path; it inherits the same module permissions and confirmation requirements.

## 8. Offline and sync behaviour

Manual records and reminders offline; provider refresh requires online connection. Cached provider status displays retrieval time and may be stale.

Sync must use stable operation IDs, server-authoritative ownership/versioning, idempotent retries and visible conflict resolution. Never silently overwrite user data. Any offline limitation must be visible before the user relies on the action.

## 9. Acceptance criteria

Manual vs verified states visually distinct; source/time recorded; no false success; reminder works offline; provider failures preserve last known state and disclose staleness.

Additional cross-cutting acceptance:
- All mutation paths enforce owner and role permissions.
- All external facts show source and freshness where relevant.
- All user-visible outcomes distinguish draft, locally saved, queued, provider-confirmed and completed states.
- Error, cancellation and retry paths do not create duplicate effects.
- Required accessibility and five-language test evidence is recorded.

## 10. Risks, exclusions and open decisions

No guarantee of application progress or approval. No automated login, OTP capture, portal scraping or unapproved government API use.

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
