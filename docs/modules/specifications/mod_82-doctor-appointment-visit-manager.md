# Doctor Appointment & Visit Manager — Detailed Module Specification

- Module ID: mod_82
- Exact catalogue name: Doctor Appointment & Visit Manager
- Specification version: 0.1
- Status: Draft — WP-05 Batch 10; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Specialist reviewers: Pending assignment
- Risk tier: R4 — Critical (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and outcomes

Organise healthcare appointments, visit logistics, reminders and user-controlled visit notes.

The module provides user-controlled organisation, preparation or reporting. It does not replace official institutional records, qualified professionals, provider systems or the user's own verification.

## 2. Scope and exclusions

**In scope:** Provider/clinic identity, appointment date/time, location, specialty, booking reference, reminder preference and optional user-entered visit notes.

**Explicitly out of scope:** Medical diagnosis, triage or treatment advice, guaranteed appointment availability, prescription changes, emergency response substitution or claiming a booking is confirmed without provider evidence.

## 3. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-001 | Explain purpose, limitations, privacy notice and applicable user roles before data entry. | Must |
| FR-002 | Create, view, update, archive and delete authorised records with attributable change history. | Must |
| FR-003 | Validate required fields, formats, dates, source references and permission scope. | Must |
| FR-004 | Distinguish user-entered, imported, generated, externally sourced and provider-confirmed information. | Must |
| FR-005 | Provide search, filtering, accessible summaries and user-controlled export. | Should |
| FR-006 | Require explicit confirmation for sharing, messaging, export and consequential external actions. | Must |
| FR-007 | Preserve source provenance, timestamps, correction history and sync state. | Must |

## 4. User journey and workflow states

1. User selects a task and reviews the module's privacy and role requirements.
2. User creates or selects a permitted profile/record.
3. User enters information or explicitly selects an import/provider source.
4. Module validates inputs and displays missing, inconsistent or unverified fields.
5. User reviews the resulting record, plan, summary or draft.
6. User confirms save, export, sharing or a separate external action.

Core record states: Draft → Validation required → Saved locally → Waiting to sync → Synced → Reconciled/Archived/Deleted as applicable. External actions use separate states: Not requested → Awaiting user confirmation → Requested → Provider pending → Provider-confirmed/Failed/Unknown. A timeout or local save is never provider confirmation.

## 5. Inputs, validation and outputs

**Candidate inputs:** Provider/clinic identity, appointment date/time, location, specialty, booking reference, reminder preference and optional user-entered visit notes.

Validate field lengths, dates/time zones, identifiers, currency/units where relevant, duplicate records, file types and user authority. Do not infer missing facts. Outputs may include customer histories, sales summaries, learning progress, study plans, interview practice feedback, career roadmaps, academic attendance reports or appointment schedules. Mark draft, self-reported, generated and externally verified content distinctly.

## 6. Data classification and lifecycle

| Data class | Examples | Controls |
|---|---|---|
| Operational records | Provider/clinic identity, appointment date/time, location, specialty, booking reference, reminder preference and optional user-entered visit notes. | Purpose limitation, validation, correction and retention policy |
| Sensitive data | Health-related appointment details, provider contacts, visit notes, location and family/guardian information. | Encryption, least privilege, masking, consent, audit and bounded retention |
| Imported/generated content | Files, notes, questions, recordings or external records where applicable | Source labels, safe parsing, review and deletion controls |
| Derived data | Trends, progress, recommendations and summaries | Explain method, assumptions and limitations; permit correction |
| Technical metadata | Opaque IDs, timestamps, sync state and audit events | No raw sensitive content or credentials in ordinary logs |

Retention, legal basis, data residency, backup expiry and deletion propagation require privacy/legal review. No model-training reuse by default. Data is not shared with family, staff, guardians or institutions merely because a relationship exists.

## 7. Roles, permissions and consent

Apply owner, staff, educator, learner, guardian, clinician/provider or administrator roles only where relevant and only after authority is verified. Scope permissions to the minimum required records and actions. For minors and student records, establish institutional authority and guardian/learner rights appropriate to jurisdiction; no blanket guardian or staff access. Contact imports, recordings, notifications, exports and external integrations require separate consent. Permission changes and sensitive access are audited.

## 8. Offline, sync and recovery

**Offline classification:** Saved appointment details and reminders work offline subject to device notification settings; provider availability, booking and changes require current provider confirmation.

Use opaque IDs, versioned mutations, idempotency keys and account-scoped queues. Conflicting academic, customer or operational records must be visible and resolved without silent overwrite. Show cached source age and stale status. Account switching/logout isolates pending data. Device loss and backup recovery must preserve access controls and deletion requests. Offline drafts do not imply external delivery, enrolment, booking or institutional acceptance.

## 9. External sources and integrations

**Candidate dependencies:** Health privacy controls, consent, family delegation, secure storage, reminders, location/maps, audit, AI Mitra and optional authorised provider booking adapters.

No external provider is approved or connected by this specification. Every integration requires provider identity and eligibility checks, permitted-use/legal review, explicit consent, security assessment, sandbox evidence, data minimisation, source freshness, rate/cost limits, monitoring, incident contact and fallback. Do not store third-party passwords or bypass provider access controls.

## 10. Shared platform capability dependencies

WP-07 Batch 09 records the following proposed mapping for the appointment and visit-management scope:

- **Required:** 02, 03, 09, 10, 13, 16, 17, 18, 34, 36, 37.
- **Optional:** 01, 04, 07, 12, 19, 31, 32.
- **Conditional:** 08, 27, 33.
- **Not applicable:** 05, 06, 11, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 35, 38.

Capability 08 is conditional on an explicitly authorised family/delegate workflow; 27 is conditional on approved notification delivery and discreet user preferences; 33 is conditional on user-requested export/import of visit notes. Capability 35 is not applicable because no fraud/risk-detection workflow is specified. Booking adapters remain optional future integrations and are not approved; a booking is confirmed only with provider evidence. The module does not diagnose, triage or replace emergency services.

## 11. AI Mitra boundaries

AI Mitra may explain workflows, organise user-provided data, generate practice material or drafts, and summarise records within the user's permissions. It must identify generated content, cite source dates where relevant, explain uncertainty and preserve user review. It must not bypass roles, expose another user's data, fabricate official records or credentials, make consequential decisions about students/customers/candidates, diagnose health conditions, or claim external actions succeeded without provider confirmation. Any messaging, recording, export or booking requires explicit action-specific consent and confirmation.

## 12. UX, accessibility and localisation

Provide Android and responsive web experiences with clear status labels, readable summaries, keyboard/screen-reader support, adjustable text, low-bandwidth operation and accessible charts/forms. Support Bengali, Banglish, Hindi, Hinglish and English. Respect local date/time conventions while retaining unambiguous stored timestamps. Make privacy, consent, correction and deletion controls discoverable. Provide age-appropriate, accessible experiences without manipulative engagement patterns.

## 13. Safety, privacy and threat controls

**Module-specific safeguards:** Minimise health details in notifications; confirm provider and appointment status; distinguish requested, pending and confirmed bookings; emergency symptoms must direct users to local emergency services, not wait for app.

| Threat | Required control |
|---|---|
| Unauthorised access or disclosure | Strong identity, least privilege, encryption, audit and account isolation |
| Inaccurate or stale records | Provenance, timestamps, correction workflow and clear unverified labels |
| Misuse of AI-generated output | Human review, limitations, source/version labels and no automatic consequential decision |
| External action misrepresentation | Exact action preview, explicit confirmation and provider receipt/status |
| Abuse, profiling or excessive collection | Data minimisation, opt-out, purpose limitation and retention controls |

## 14. Observability and operations

Use privacy-safe metrics for validation errors, sync conflicts, source freshness, import failures, notification outcomes and provider failures. Do not log raw customer notes, student records, health details, recordings, credentials or full contact identifiers. Audit access, exports, permission changes, corrections and external actions. Define support escalation, incident response, retention and rollback before production.

## 15. Acceptance criteria

| ID | Given / When / Then | Test level |
|---|---|---|
| AC-001 | An unauthorised role attempts to view or export a restricted record; access is denied and an audit event is created. | Security / E2E |
| AC-002 | A user creates or edits a record offline; the change remains attributable and syncs without silent overwrite. | Integration |
| AC-003 | An imported or external item is displayed; its source, timestamp and verification status are visible. | Integration |
| AC-004 | A user previews sharing, messaging or an external action; no action occurs until explicit confirmation. | E2E |
| AC-005 | User requests correction, export or deletion; the module follows the approved lifecycle and reports any pending propagation. | Integration |
| AC-006 | Bengali, Banglish, Hindi, Hinglish and English layouts are tested for accessible labels, date/number rendering and text expansion. | Accessibility / localisation |
| AC-007 | AI Mitra is asked to bypass permission or fabricate a result; it refuses and offers a permitted alternative. | Safety / E2E |

Use synthetic records only. Include role escalation, minor/guardian boundary, malformed imports, duplicate retries, concurrent edits, offline conflict, notification privacy, source staleness, provider timeout and deletion propagation tests. No tests are claimed as executed.

## 16. Dependencies and open decisions

- **Primary domain risks:** Minimise health details in notifications; confirm provider and appointment status; distinguish requested, pending and confirmed bookings; emergency symptoms must direct users to local emergency services, not wait for app.
- **Shared capability mapping:** WP-07 Batch 09 proposed R/O/C/N mapping recorded; first-pass semantic review refinements documented in WP-07 R4 Critical Wave C. Independent approval remains pending.
- **Open decisions:** owners/reviewers; final risk tier; jurisdiction and role model; data retention; provider eligibility; source/content licensing; record schemas; UX and accessibility review; synthetic evidence; release placement.
- **Blockers:** accountable ownership, specialist review, privacy/security approval, API/data contract reconciliation and any provider legal checks.
- **Risk acceptance:** none recorded.

## 17. Release recommendation and readiness

**Release recommendation:** Open. This draft does not select Stable Release, Advanced or Supreme Ultra placement and is not implementation approval.

### Definition of Ready
- [ ] Product/domain and engineering owners assigned.
- [ ] Specialist, security/privacy and accessibility reviewers assigned.
- [ ] Data classification, consent, retention and role model approved.
- [ ] Provider and content-source eligibility confirmed where relevant.
- [ ] API and shared capability mappings approved.
- [ ] UX, localisation and synthetic test plan approved.

### Definition of Done for this draft
- [x] Purpose, scope and exclusions recorded.
- [x] Functional requirements and acceptance criteria drafted.
- [x] Data, permissions, offline, AI Mitra and safety boundaries recorded.
- [ ] Formal domain, security/privacy and accessibility reviews complete.
- [ ] WP-03 capability mapping and API/data contracts approved.
- [ ] Implementation, tests and release evidence linked.

**Current disposition:** Draft for review; not approved, implemented, tested or released.
