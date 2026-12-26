# Crop Disease Identification Assistant — Detailed Module Specification

- Module ID: mod_55
- Exact catalogue name: Crop Disease Identification Assistant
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

Help farmers document crop symptoms and receive cautious, evidence-labelled educational possibilities and escalation guidance. Image-based suggestions are not definitive diagnosis or pesticide prescriptions.

**Intended users:** Farmers, agricultural extension workers and authorised advisers.

## 2. Primary user journey

Capture crop/context and optional image; ask symptom questions; present possible causes with confidence/limitations; recommend safe observation and referral to qualified local agriculture expert; never generate unreviewed chemical dosage.

## 3. Functional requirements

FR-001 Intake: collect crop, growth stage, location at coarse level, symptoms and observation date. FR-002 Image: accept optional user-selected image with consent and clear retention choice. FR-003 Assessment: show candidate causes only when model/source is validated for crop/region; otherwise state insufficient evidence. FR-004 Advice: prioritise non-chemical observation and safe escalation; chemical advice only from approved authoritative label/source with local review. FR-005 Feedback: allow user to mark outcome without treating it as verified ground truth.

## 4. Data model and classification

Crop, variety if known, growth stage, coarse location, symptoms, date, optional image, model/source version and user feedback. Farm imagery/location may be sensitive commercial data.

Data retention, export, deletion, backup and audit semantics must be aligned with the platform privacy/security policies before approval. Do not place secrets or sensitive content in telemetry.

## 5. API and integration boundary

Potential agricultural knowledge source/model adapter; no provider/model assumed. Model validation, regional dataset quality, human expert review and pesticide label provenance are prerequisites.

Proposed API operations (names are logical, not frozen endpoints): create/update workspace; list/read workspace; validate or calculate; generate preview; export; delete/archive where applicable. Every operation must enforce authenticated ownership, schema validation, idempotency for retried mutations, safe errors and audit requirements. Final endpoint and event contracts require architecture/API review.

## 6. UX and screen states

Guided symptom form, optional image capture, assessment result with uncertainty, source panel, safety escalation, history and delete-image control.

Every screen must include loading, empty, validation, permission-denied, offline, stale-data, retry and recoverable-error states where applicable. Bengali, Banglish, Hindi, Hinglish and English require terminology review; accessibility includes keyboard, screen-reader, text scaling and contrast checks.

## 7. Security, privacy and AI Mitra

Explicit camera/gallery permission; user controls image upload/retention. AI Mitra must communicate uncertainty and cannot autonomously purchase/apply chemicals.

Apply least privilege, explicit consent, data minimisation, secure storage/transport, account isolation, user-visible provenance and auditable state transitions. AI Mitra is an assistant interface, not an authority escalation path; it inherits the same module permissions and confirmation requirements.

## 8. Offline and sync behaviour

Offline capture and saved history; validated model/information may be unavailable offline. Clearly mark queued/unassessed versus assessed.

Sync must use stable operation IDs, server-authoritative ownership/versioning, idempotent retries and visible conflict resolution. Never silently overwrite user data. Any offline limitation must be visible before the user relies on the action.

## 9. Acceptance criteria

No diagnosis when evidence insufficient; model/version and limitations shown; no unsupported dosage; image consent and deletion tested; regional validation documented before advisory release.

Additional cross-cutting acceptance:
- All mutation paths enforce owner and role permissions.
- All external facts show source and freshness where relevant.
- All user-visible outcomes distinguish draft, locally saved, queued, provider-confirmed and completed states.
- Error, cancellation and retry paths do not create duplicate effects.
- Required accessibility and five-language test evidence is recorded.

## 10. Risks, exclusions and open decisions

No definitive diagnosis, pesticide prescription or yield guarantee. Agronomist, plant pathologist and local regulatory review required; chemical-label compliance mandatory.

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
