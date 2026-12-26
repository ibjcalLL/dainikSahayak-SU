# Government Scheme Discovery Assistant — Detailed Module Specification

- Module ID: mod_42
- Exact catalogue name: Government Scheme Discovery Assistant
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

Help users discover potentially relevant public schemes from verified information and self-reported, minimised criteria, without making an eligibility determination or guaranteeing benefits.

**Intended users:** Residents, farmers, students, senior citizens, workers and small-business users.

## 2. Primary user journey

Select location/jurisdiction and broad interest; retrieve approved scheme catalogue; show eligibility criteria, benefits, exclusions, documents, deadlines and source date; let user compare and save candidates; provide application-preparation handoff.

## 3. Functional requirements

FR-001 Search: filter schemes by jurisdiction, category and status. FR-002 Provenance: show official source, last verified date and effective period. FR-003 Criteria: explain each criterion and mark unknown/unverified user facts. FR-004 Matching: present possible relevance with reasons and missing information, never definitive eligibility. FR-005 Change alerts: identify stale, expired or superseded schemes and suppress unsafe recommendations.

## 4. Data model and classification

Scheme catalogue metadata, official source references, jurisdiction, effective dates, criteria and optional user-selected filters. Avoid retaining sensitive income/caste/disability data unless strictly necessary, justified and consented.

Data retention, export, deletion, backup and audit semantics must be aligned with the platform privacy/security policies before approval. Do not place secrets or sensitive content in telemetry.

## 5. API and integration boundary

Curated government source ingestion or manually reviewed catalogue; no government application/status API assumed. Content governance and update cadence required.

Proposed API operations (names are logical, not frozen endpoints): create/update workspace; list/read workspace; validate or calculate; generate preview; export; delete/archive where applicable. Every operation must enforce authenticated ownership, schema validation, idempotency for retried mutations, safe errors and audit requirements. Final endpoint and event contracts require architecture/API review.

## 6. UX and screen states

Discovery search, category browse, location/jurisdiction selector, scheme detail, criteria explainer, compare/save, source and freshness indicator.

Every screen must include loading, empty, validation, permission-denied, offline, stale-data, retry and recoverable-error states where applicable. Bengali, Banglish, Hindi, Hinglish and English require terminology review; accessibility includes keyboard, screen-reader, text scaling and contrast checks.

## 7. Security, privacy and AI Mitra

Personal criteria stay private and optional; no discriminatory inference. AI Mitra explains source and uncertainty, never promises benefit or submits an application.

Apply least privilege, explicit consent, data minimisation, secure storage/transport, account isolation, user-visible provenance and auditable state transitions. AI Mitra is an assistant interface, not an authority escalation path; it inherits the same module permissions and confirmation requirements.

## 8. Offline and sync behaviour

Cached catalogue searchable offline with last-verified date; live verification required before deadline or application handoff.

Sync must use stable operation IDs, server-authoritative ownership/versioning, idempotent retries and visible conflict resolution. Never silently overwrite user data. Any offline limitation must be visible before the user relies on the action.

## 9. Acceptance criteria

Every scheme has source and effective date; expired items flagged; match rationale and unknowns shown; no definitive eligibility claims; stale-source tests pass.

Additional cross-cutting acceptance:
- All mutation paths enforce owner and role permissions.
- All external facts show source and freshness where relevant.
- All user-visible outcomes distinguish draft, locally saved, queued, provider-confirmed and completed states.
- Error, cancellation and retry paths do not create duplicate effects.
- Required accessibility and five-language test evidence is recorded.

## 10. Risks, exclusions and open decisions

No guarantee of eligibility, sanction, payment or government endorsement. Coverage depends on official source availability and state/central scheme review.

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
