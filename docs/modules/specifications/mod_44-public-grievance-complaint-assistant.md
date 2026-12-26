# Public Grievance & Complaint Assistant — Detailed Module Specification

- Module ID: mod_44
- Exact catalogue name: Public Grievance & Complaint Assistant
- Specification version: 0.1
- Status: Draft — WP-07 R3 High Wave E first-pass semantic review complete; independent public-service/legal/security/privacy/accessibility approval pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Specialist reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and outcomes

**Domain:** Public-service grievance preparation and tracking.

Help users identify an appropriate official grievance channel, organise facts and prepare a respectful complaint draft with source provenance.

The module is a user-controlled assistance and information workflow. It does not replace an official authority, qualified professional or verified external provider.

## 2. Scope and exclusions

### In scope
Department/service, jurisdiction, incident dates, user-stated facts, desired remedy, reference number optional/masked, evidence checklist and draft.

### Explicitly out of scope
Adjudicating complaint, guaranteeing response, impersonating officials, submitting without approved integration or asserting legal rights/outcomes.

## 3. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-001 | Explain purpose, data use, limitations and online/offline status before collecting information. | Must |
| FR-002 | Allow users to review, edit, pause and delete their own records and reminder settings. | Must |
| FR-003 | Separate user-entered facts, cached information and verified provider/authority responses. | Must |
| FR-004 | Use accessible, localised validation and recover gracefully from network, permission and notification failures. | Must |
| FR-005 | Require explicit confirmation for sharing, exports and any future external action. | Must |
| FR-006 | Help users identify an appropriate official grievance channel, organise facts and prepare a respectful complaint draft with source provenance. | Must |
| FR-007 | Department/service, jurisdiction, incident dates, user-stated facts, desired remedy, reference number optional/masked, evidence checklist and draft. | Must |

## 4. User journey and workflow states

1. User opens the module and reviews its purpose, limitations and data notice.
2. User creates a record or selects a task and enters only necessary information.
3. The module validates dates, ownership, permissions and source applicability.
4. User reviews the reminder, information, plan or draft and can correct it.
5. User explicitly saves, exports or shares; recipient and visibility are confirmed.
6. The module shows local, synced, stale, notification and external verification states distinctly.

States: New → Editing → Validation required → Review → Saved locally → Waiting to sync → Synced. Notification states: Scheduled locally → Delivery attempted → Device/provider result where available; never equate scheduled with delivered or read. External status states require an approved integration and attributable receipt. Manual updates are labelled user-reported.

## 5. Inputs, validation and outputs

**Candidate inputs:** Complaints may contain identity, health, financial, safety or allegations data; minimise details, warn before attaching evidence and control sharing.

Validate field types, length, dates/timezones, recurrence, ownership, user permissions and source dates. Preserve original user-entered values and show any normalised representation. Unknown facts remain unknown. Outputs include reminders, lists, schedules, accessible guidance, study plans, drafts or saved search results as applicable, with source/freshness labels.

## 6. Data classification and lifecycle

| Data class | Examples | Controls |
|---|---|---|
| Personal | Names, contacts, family/student/employment preferences and event metadata | Purpose limitation, minimisation, correction/export/deletion |
| Sensitive | Complaints may contain identity, health, financial, safety or allegations data; minimise details, warn before attaching evidence and control sharing. | Encryption, masking, least privilege, no raw content in analytics |
| Reference | Official notices, vacancy listings, service details, syllabus material | Source, geography, publication/effective date, retrieval date and expiry |
| Operational | Opaque IDs, timestamps, sync and notification status | Minimise; no secrets or full identifiers in logs |

Retention, legal basis, backup expiry, data residency and cross-border processing require privacy/legal review. User content is not used for model training by default.

## 7. Roles, permissions and consent

The record owner controls personal content. Family, guardian, school or delegated access must be explicit, scoped and revocable; relationship or age alone does not grant access. Re-check authorisation on every read, edit, export and share. Minors require age-appropriate safeguards and a reviewed guardian model. No public sharing by default.

## 8. Offline, sync and recovery

**Offline classification:** Draft and checklist offline; department routing, deadlines and complaint status require current authoritative sources and verified integration.

Use stable opaque IDs, versioned mutations, idempotency keys and account/device-scoped queues. Reminders scheduled locally must disclose device limitations. Sync conflicts must be visible and recoverable; no silent overwrite. Account switching/logout must isolate queued data. Notification permission denial, battery restrictions, timezone changes, device clock changes, storage exhaustion and missed delivery need clear handling. A notification is not proof that a user saw or acted on it.

## 9. External sources and integrations

**Dependencies:** Public service directory, source registry, document generation, consent, audit and notifications; grievance portal integration unapproved.

No external provider or authority integration is approved. Official service information, vacancy listings, exam notices and learning resources must show source, geography/applicability, publication/effective date and retrieval date. Future integration requires permitted-use/legal review, consent, security assessment, sandbox evidence, freshness/expiry policy, monitoring, rate/cost limits, incident contact and fallback. Unverified community-submitted content must be labelled and moderated.

## 10. Shared platform capabilities

First-pass WP-07 mapping reconciliation: capability 09 remains Conditional for user-configured local deadline/reminder scheduling. Capabilities 06 (OCR), 21 (form autofill), 22 (document authenticity), 24 (government gateway), 25 (DigiLocker), 27 (remote notification delivery), 33 (structured data import/export) and 35 (fraud/risk detection) are Not applicable to the current factual complaint-drafting, evidence-checklist and official-channel guidance scope. A user-supplied attachment is not an authenticity check; official-link guidance is not a portal integration.

Candidate dependencies include multilingual UI, AI Mitra where appropriate, notifications, family permissions, offline/online operation, source registry, secure storage, accessibility, audit, data export/deletion and backup. Exact capability IDs and mandatory/conditional status remain pending module-specific WP-03 reconciliation.

## 11. AI Mitra boundaries

AI Mitra may explain the workflow, help organise user-entered facts, translate content and provide age-appropriate learning or navigation support. It must not fabricate official notices/listings, infer sensitive traits, make decisions on behalf of the user, bypass permissions or claim delivery/submission/outcomes. Consequential sharing or external action requires exact-content review and explicit confirmation. For educational assistance, prioritise explanations, hints and practice over undisclosed completion of assessed work.

## 12. UX, accessibility and localisation

Provide equivalent Android and responsive web flows, keyboard/screen-reader support, scalable text, high contrast, plain-language labels and status not conveyed by colour alone. Senior and low-literacy modes must preserve full user control. Bengali, Banglish, Hindi, Hinglish and English require reviewed terminology and task-based testing. Dates, numerals, timezones and calendar conventions must be clear and user-configurable.

## 13. Safety and threat controls

**Module-specific safety focus:** No fabricated allegations, defamatory language or guaranteed resolution; separate user report, submission receipt and official response.

| Threat | Control |
|---|---|
| Unauthorised disclosure or coercive sharing | Per-record permissions, revocation, access audit and privacy by default |
| Stale/false external information | Source provenance, freshness, applicability and expiry |
| Misleading notification status | Separate scheduled, attempted, delivered and read where measurable |
| AI-generated misinformation or harmful guidance | Bounded content, uncertainty, review and escalation |

## 14. Observability and operations

Collect privacy-safe metrics: record creation, reminder scheduling outcomes, source freshness, search/plan usage, validation categories and sync errors. Do not log event titles, document identifiers, student questions, health information, precise locations or complaint contents. Audit access, permission changes, exports, sharing, deletion and consequential actions. Define incident ownership, support escalation, retention, feature flags and rollback before production.

## 15. Acceptance criteria

| ID | Given / When / Then | Test level |
|---|---|---|
| AC-001 | User can create, edit, pause and delete owned records subject to documented retention and audit rules. | Unit / integration / E2E as appropriate |
| AC-002 | Shared records are visible only to explicitly authorised users and permissions are rechecked on every operation. | Unit / integration / E2E as appropriate |
| AC-003 | Offline, stale-source and notification-delivery states are clearly distinguished. | Unit / integration / E2E as appropriate |
| AC-004 | No official submission, payment, emergency dispatch, job application or academic outcome is claimed without attributable confirmation. | Unit / integration / E2E as appropriate |
| AC-005 | Sensitive data is minimised, protected and excluded from ordinary analytics/logs. | Unit / integration / E2E as appropriate |

Use synthetic fixtures only. Add timezone/recurrence, permission, stale-source, accessibility, language and failure scenarios before implementation. No tests are claimed as executed.

## 16. Dependencies and open decisions

- **Primary risks:** No fabricated allegations, defamatory language or guaranteed resolution; separate user report, submission receipt and official response.
- **Shared capability mapping:** Pending module-specific WP-03 reconciliation.
- **Open decisions:** owners/reviewers; final risk tier; source/provider eligibility; notification delivery semantics; permissions/guardian model; retention/legal basis; schema/API; UX/language review; test vectors; release tier.
- **Blockers:** specialist review, privacy/security review, capability/API reconciliation and accountable owners.
- **Risk acceptance:** none recorded.

## 17. Release recommendation and readiness

**Release recommendation:** Open. This draft does not select Stable Release, Advanced or Supreme Ultra placement and is not implementation approval.

### Definition of Ready
- [ ] Product/domain and engineering owners assigned.
- [ ] Specialist reviewer and risk tier confirmed.
- [ ] Data classification, permissions and retention reviewed.
- [ ] API and shared capability mappings approved.
- [ ] Offline, notification and source-freshness behaviour reviewed.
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
