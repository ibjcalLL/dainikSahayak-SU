# RTI Application Drafting Assistant — Detailed Module Specification

- Module ID: mod_93
- Exact catalogue name: RTI Application Drafting Assistant
- Specification version: 0.2
- Status: Draft — WP-07 Batch 03 canonical migration; formal review pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open
- Shared capability mapping: Pending module-specific WP-03 reconciliation
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and users
Help users organise a request for information and prepare an editable draft for submission to an appropriate public authority. Users include citizens, authorised representatives and accessibility/support workers acting with consent.

## 2. Scope and exclusions
In scope: identify the public authority from user-provided facts and verified public directories; structure concise questions; prepare a draft, supporting checklist and submission instructions; track user-entered dates and responses.
Out of scope: legal advice, guaranteeing that information is disclosable, determining statutory applicability, submitting or paying fees without an authorised verified integration, impersonation, and manufacturing facts or evidence.

## 3. Functional requirements
- FR-001 Capture the subject, relevant public authority, information sought, period and preferred response language.
- FR-002 Help split broad or argumentative requests into specific, answerable questions without changing user intent.
- FR-003 Show jurisdiction, authority and source date for any procedural guidance.
- FR-004 Generate an editable draft with applicant review and explicit confirmation.
- FR-005 Provide a checklist for identity/contact details and fee/payment steps only where an authoritative current source supports them.
- FR-006 Record submission date, receipt/reference and response status as user-entered unless provider-verified.
- FR-007 Support correction, export and deletion of drafts and attachments.

## 4. Workflow and states
Intake → authority check → question refinement → draft preview → user approval → export/print or independently completed submission → optional tracking. Draft states: incomplete, ready for review, approved by user, exported. Submission states: not submitted, user-reported submitted, provider-verified submitted, response received, closed. Do not infer submission from export.

## 5. Inputs and outputs
Inputs: applicant details (minimum necessary), subject, public authority, questions, period, attachments and jurisdiction. Validate completeness, file safety, question clarity and date consistency. Output editable text/PDF and a source-linked procedural checklist. Clearly label unverified authority matches.

## 6. Data classification and lifecycle
Applicant contact details and attached documents are restricted. Avoid collecting identity numbers unless a verified process requires them. Encrypt stored drafts and attachments; apply user-controlled retention, export and deletion; audit access and external sharing. Never place request content in analytics or model-training telemetry.

## 7. Permissions and consent
Only the applicant or expressly authorised representative can view or edit a draft. Sharing requires recipient, purpose and expiry. Before any external transmission, display the complete destination, content and attachments and obtain explicit confirmation.

## 8. Offline and sync
Drafting and local export may work offline. Authority directory and procedural guidance must show source and last-checked date; stale content is visibly marked. Sync conflicts preserve both versions and require user choice.

## 9. External sources and integrations
Use authoritative government/authority sources for jurisdiction-specific procedures, fees, addresses and deadlines. No portal scraping or credential collection. Submission/payment integration remains disabled until provider eligibility, legal authority, security and consent are documented.

## 10. AI Mitra boundaries
AI Mitra may explain the drafting process, simplify wording and identify ambiguous questions. It must not invent facts, assert legal entitlement, guarantee disclosure, choose an authority with false certainty, submit requests or pay fees without explicit verified workflow approval.

## 11. UX and accessibility
Use plain-language prompts, short question examples, voice dictation with review, Bengali/Banglish/Hindi/Hinglish/English support, screen-reader labels and printable layouts. Preserve original-language content alongside translations.

## 12. Risks and controls
Risks include misdirected requests, outdated fees/procedure, accidental disclosure and misleading legal claims. Controls: source provenance, dated jurisdiction labels, applicant review, minimal data, destination confirmation and clear professional/legal escalation wording.

## 13. Acceptance criteria
- Every procedural claim displays an authoritative source and checked date or is marked unverified.
- Export is never represented as official submission.
- Applicant can edit all generated content before export.
- No credentials or unnecessary identity data are requested.
- Conflicting offline edits are resolved explicitly.
- The system never fabricates facts, citations, receipts or filing status.

## 14. Open decisions and readiness
Confirm initial jurisdictions/languages, source-maintenance ownership, retention policy and whether a submission adapter is ever justified. Legal-domain, privacy and accessibility review required. Draft only; no implementation, testing or release approval.

## 15. Observability, operations and support

### Operational metrics
Measure draft completion, validation errors, source freshness, export outcomes, user-reported corrections and sync failures without logging request text, applicant identity or attachments. Monitor stale authority/procedure sources and disable unsupported guidance when verification expires.

### Support and incident handling
Provide a way to report incorrect authority matches, outdated procedure and accidental disclosure. Preserve source snapshots/checked dates used for guidance where permitted; support correction and withdrawal of drafts. Escalate legal-procedure disputes to a qualified reviewer rather than presenting automated conclusions.

## 16. Dependencies, risks and open decisions

- Select initial jurisdictions and authoritative RTI sources; record source owner, review cadence, fee/deadline provenance and archival policy.
- Define applicant/delegate access, attachment retention, deletion propagation and export semantics.
- Map document generation, multilingual assistance, source directory, audit and consent capabilities.
- Any submission adapter requires separate legal authority, provider eligibility, security assessment and explicit owner approval.
- Risks include misdirected applications, stale statutory guidance and disclosure of applicant/request data.

## 17. Release recommendation and readiness

Proposed release tier: Open; no Stable Release commitment. A draft-only workflow may be considered after jurisdiction-specific legal review, source freshness controls, privacy assessment, language QA and accessibility testing. Export must remain distinct from filing; no automated submission or fee payment is authorised by this specification. Use a feature flag and source-disable mechanism for rollback.

Specification completion is not implementation, test passage, specialist approval or release authorisation.
