# Aadhaar / PAN / Voter ID Helper — Detailed Module Specification

- Module ID: mod_29
- Exact catalogue name: Aadhaar / PAN / Voter ID Helper
- Specification version: 0.1
- Status: Draft — WP-05 Batch 01; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R4 — Critical (provisional)
- Release tier: Open; no Stable Release decision
- Shared capability mapping: Pending module-specific WP-03 reconciliation
- Last updated: 2026-12-26

## 1. Purpose and intended users

Provide safe guidance and user-controlled preparation checklists for supported identity-document tasks. The module must not become an identity repository, authentication intermediary or credential collector by default.

**Intended users:** Adult document holder; guardian only under legally reviewed child/ward workflow.

## 2. Primary user journey

Choose document type and task; show reviewed official guidance; create a checklist and optional locally stored notes; guide user to official provider; allow user to clear data. Do not ask for full ID number, OTP, PIN, biometric or portal password.

## 3. Functional requirements

FR-001 Task selection: separate Aadhaar, PAN and voter-ID journeys and task types. FR-002 Guidance: display source, jurisdiction, effective/verified date and official destination. FR-003 Minimisation: reject or warn against entering OTP, PIN, password, biometric or full identity number. FR-004 Checklist: store completion flags without identity credentials. FR-005 Safe handoff: open verified official destination externally; do not proxy login or submit forms.

## 4. Data model and classification

Default data model contains document type, task type, checklist state and optional non-sensitive note only. Full identity numbers, biometrics, OTPs, passwords and copies prohibited in baseline.

Data retention, export, deletion, backup and audit semantics must be aligned with the platform privacy/security policies before approval. Do not place secrets or sensitive content in telemetry.

## 5. API and integration boundary

Official links/content only after source verification; no identity/KYC provider integration, Aadhaar authentication, PAN database lookup or voter database access.

Proposed API operations (names are logical, not frozen endpoints): create/update workspace; list/read workspace; validate or calculate; generate preview; export; delete/archive where applicable. Every operation must enforce authenticated ownership, schema validation, idempotency for retried mutations, safe errors and audit requirements. Final endpoint and event contracts require architecture/API review.

## 6. UX and screen states

Document/task selector, safe guidance, checklist, warning banner, verified source panel, external handoff and clear-data control.

Every screen must include loading, empty, validation, permission-denied, offline, stale-data, retry and recoverable-error states where applicable. Bengali, Banglish, Hindi, Hinglish and English require terminology review; accessibility includes keyboard, screen-reader, text scaling and contrast checks.

## 7. Security, privacy and AI Mitra

High-risk explicit consent; no family sharing by default. AI Mitra must refuse credential/OTP collection and explain official-channel safety. Security review mandatory.

Apply least privilege, explicit consent, data minimisation, secure storage/transport, account isolation, user-visible provenance and auditable state transitions. AI Mitra is an assistant interface, not an authority escalation path; it inherits the same module permissions and confirmation requirements.

## 8. Offline and sync behaviour

Cached generic checklist offline with visible freshness date; online required to verify current official instructions and open official services.

Sync must use stable operation IDs, server-authoritative ownership/versioning, idempotent retries and visible conflict resolution. Never silently overwrite user data. Any offline limitation must be visible before the user relies on the action.

## 9. Acceptance criteria

Automated checks prevent credential fields; no secrets in logs/analytics; source provenance displayed; external handoff clearly distinguished from completion; security review signs off.

Additional cross-cutting acceptance:
- All mutation paths enforce owner and role permissions.
- All external facts show source and freshness where relevant.
- All user-visible outcomes distinguish draft, locally saved, queued, provider-confirmed and completed states.
- Error, cancellation and retry paths do not create duplicate effects.
- Required accessibility and five-language test evidence is recorded.

## 10. Risks, exclusions and open decisions

No identity verification, KYC, authentication, document issuance, status lookup or official submission. Requires legal/privacy/security specialist review before any expansion.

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
