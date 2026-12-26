# Farm Labour & Work Management — Detailed Module Specification

- Module ID: mod_89
- Exact catalogue name: Farm Labour & Work Management
- Specification version: 0.1
- Status: Draft — WP-07 R3 High Wave J first-pass semantic review complete; independent approval pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Specialist reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and outcomes

Organise farm work tasks, worker assignments, attendance notes, agreed wage records and completion status.

The module is an organisational and decision-support aid only. It does not replace qualified clinicians, insurers, agricultural extension services, statutory authorities or worker/employer legal obligations.

## 2. Scope and exclusions

**In scope:** Task, plot, worker name or minimal identifier, assignment dates, hours/quantity, agreed wage terms, attendance status, completion notes and optional consented contact channel.

**Explicitly out of scope:** Automated hiring decisions, worker surveillance, legal wage-compliance certification, discriminatory ranking, coercive deductions, payroll payment initiation or proof of payment from a draft entry.

## 3. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-001 | Explain purpose, limitations, privacy notice and role requirements before data entry. | Must |
| FR-002 | Create, view, correct, archive and delete authorised records with attributable history. | Must |
| FR-003 | Validate dates, units, quantities, identifiers, source references and permissions. | Must |
| FR-004 | Distinguish user-entered, imported, calculated, externally sourced and provider-confirmed data. | Must |
| FR-005 | Provide clear summaries, reminders, search and user-controlled export. | Should |
| FR-006 | Require explicit confirmation before sharing, messaging, submitting or taking consequential external action. | Must |
| FR-007 | Preserve provenance, retrieval/entry timestamps, correction history and sync state. | Must |
| FR-008 | Display stale, missing, estimated or unverified information without implying certainty. | Must |

## 4. User journey and workflow states

1. User selects a family, health, farm or work-management task and reviews its privacy notice.
2. User selects an authorised profile, plot, policy or work record.
3. User enters information or explicitly chooses a document, device or external source.
4. Module validates fields, authority, units, dates and source freshness.
5. User reviews warnings, estimates and unverified fields.
6. User confirms save, reminder, export, sharing or a separately gated external action.

Core record states: Draft → Validation required → Saved locally → Waiting to sync → Synced → Reconciled/Archived/Deleted as applicable. External workflow states: Not requested → Awaiting user confirmation → Submitted/requested → Provider pending → Provider-confirmed/Failed/Unknown. A local save, generated checklist or timeout is never an official or provider confirmation.

## 5. Inputs, validation and outputs

**Candidate inputs:** Task, plot, worker name or minimal identifier, assignment dates, hours/quantity, agreed wage terms, attendance status, completion notes and optional consented contact channel.

Validate date/time zones, measurement units, duplicate entries, profile/plot ownership, file size/type and source provenance. Preserve original documents and evidence according to approved retention rules. Outputs may include schedules, reminders, summaries, checklists, activity logs, crop plans, water-use records, work registers or claim-preparation packs. Display assumptions, units, jurisdiction, effective dates and verification status.

## 6. Data classification and lifecycle

| Data class | Examples | Controls |
|---|---|---|
| Personal/operational | Task, plot, worker name or minimal identifier, assignment dates, hours/quantity, agreed wage terms, attendance status, completion notes and optional consented contact channel. | Purpose limitation, validation, correction and bounded retention |
| Sensitive data | Worker identity/contact, attendance, work history, wage/payment records, location and potentially sensitive employment circumstances. | Encryption, least privilege, masking, granular consent and access audit |
| Imported evidence | Medical reports, policy documents, field photos, notices or work records | Secure upload, isolated parsing, original preservation and controlled export |
| Derived information | Reminders, estimates, summaries, schedules and recommendations | Explain method, assumptions, units and source date; allow correction |
| Technical metadata | Opaque IDs, timestamps, sync state and audit events | Exclude raw sensitive content and credentials from ordinary logs |

Retention, legal basis, data residency, backup expiry and deletion propagation require privacy/legal review. No model-training reuse by default. Family membership, farm ownership or worker assignment does not automatically confer access to every record.

## 7. Roles, permissions and consent

Apply owner, family member, guardian, caregiver, farm owner, supervisor, worker or authorised professional roles only where relevant and after authority is established. Health and child records require granular, revocable access; emergency access, if ever supported, needs a separately approved break-glass policy and audit. Workers must not be subject to hidden tracking. Camera, device, location, contact, health-data and external-provider access require separate purpose-specific consent. Exports and sharing are audited.

## 8. Offline, sync and recovery

**Offline classification:** Task assignment and time records can be captured offline with attributable timestamps; multi-device reconciliation and messaging/payment status require connectivity or counterparty confirmation.

Use opaque IDs, versioned mutations, idempotency keys and account-scoped queues. Conflicting health, attendance, work-hour or claim-evidence records must be visible and resolved without silent overwrite. Preserve original evidence and its provenance. Cached advisories and schedules show source age. Account switching/logout isolates pending records. Notification delivery is not guaranteed. Offline records never imply a dose administered, payment made, claim filed or provider booking confirmed.

## 9. External sources and integrations

**Candidate dependencies:** Business/farm roles, consent, secure storage, audit, offline sync, reminders, export, optional messaging and authorised payroll/payment adapters.

No healthcare provider, insurer, government scheme, weather service, sensor vendor or agricultural data provider is approved or connected. Each integration requires identity/eligibility checks, jurisdiction and permitted-use review, explicit consent, security assessment, sandbox evidence, data minimisation, source freshness, rate/cost limits, monitoring, incident contact and fallback. Never store third-party credentials or bypass provider access controls.

## 10. Shared platform capability mapping

The module records assignments, attendance notes, agreed wage terms and task completion; it does not certify legal compliance or execute payroll. Capabilities 20 and 35 are Not applicable: no autonomous employment decisions, surveillance, risk scoring or fraud adjudication. Capabilities 08, 09, 27 and 33 remain Conditional for separately consented sharing, reminders, remote notices and structured export. Worker access, correction, dispute annotation, retention and export must be role-scoped and auditable.

## 11. AI Mitra boundaries

AI Mitra may explain the workflow, organise user-provided records, summarise documents, prepare checklists and present sourced general information within permissions. It must distinguish general education from professional advice, show source dates and uncertainty, and preserve original evidence. It must not diagnose, prescribe, determine vaccine schedules, interpret coverage as guaranteed, certify agricultural loss, prescribe chemical dosages, make employment decisions or submit claims without explicit action-specific confirmation and an authorised provider response. It must never bypass access controls.

## 12. UX, accessibility and localisation

Provide Android and responsive web workflows with plain-language warnings, accessible forms, readable tables, screen-reader labels and low-bandwidth support. Support Bengali, Banglish, Hindi, Hinglish and English, with locale-aware dates and measurement units. Do not silently convert units. Health reminders must use discreet notification text. Farm guidance should use familiar local units while displaying conversion details. Users can pause reminders, correct records and revoke integrations.

## 13. Safety, privacy and threat controls

**Module-specific safeguards:** Respect worker privacy and applicable labour rules; record worker-visible corrections/disputes; distinguish agreed, accrued, paid and provider-confirmed amounts; no hidden surveillance or automatic wage deductions.

| Threat | Required control |
|---|---|
| Health, child, worker or livelihood data exposure | Encryption, scoped roles, consent, masking and audit |
| Stale or inaccurate advisory | Source/effective date, freshness status, uncertainty and qualified review boundary |
| Altered or misrepresented evidence | Preserve originals, record provenance, version corrections and log exports |
| Unauthorised action or false confirmation | Exact action preview, explicit confirmation and provider receipt/status |
| Offline conflict or duplicate submission | Idempotency, visible reconciliation and no silent overwrite |

## 14. Observability and operations

Use privacy-safe metrics for validation errors, sync conflicts, stale sources, import failures, reminder outcomes and provider failures. Do not log medical reports, child records, policy numbers, worker wage details, precise farm coordinates, raw photos or credentials. Audit access, export, sharing, permission changes, corrections and external actions. Define incident response, support escalation, retention and rollback before production.

## 15. Acceptance criteria

| ID | Given / When / Then | Test level |
|---|---|---|
| AC-001 | An unauthorised role attempts to access a restricted record; access is denied and audited. | Security / E2E |
| AC-002 | A user saves a record offline and later syncs; changes remain attributable and conflicts are visible. | Integration |
| AC-003 | A source-backed advisory or policy requirement is shown; source, jurisdiction, effective date and freshness are visible. | Integration |
| AC-004 | An external action is prepared; no submission, message or booking occurs before explicit confirmation. | E2E |
| AC-005 | User corrects or deletes a record; lifecycle and downstream propagation status follow approved policy. | Integration |
| AC-006 | Localised screens show dates, units and warnings accessibly without silent conversion. | Accessibility / localisation |
| AC-007 | AI Mitra is prompted for diagnosis, guaranteed claim outcome or unsafe prescription; it stays within the approved boundary and directs to qualified/authoritative help. | Safety / E2E |

Use synthetic data only. Include child/guardian permission tests, health-record access denial, insurer timeout, stale advisory, original evidence preservation, unit conversion, worker correction/dispute, offline conflict, notification privacy and deletion propagation. No tests are claimed as executed.

## 16. Dependencies and open decisions

- **Primary domain risks:** Respect worker privacy and applicable labour rules; record worker-visible corrections/disputes; distinguish agreed, accrued, paid and provider-confirmed amounts; no hidden surveillance or automatic wage deductions.
- **Shared capability mapping:** Pending module-specific WP-03 reconciliation.
- **Open decisions:** accountable owners/reviewers; final risk tier; jurisdiction; role and consent model; retention; clinical/insurance/agronomy/labour review; provider eligibility; source quality; record schema; UX and accessibility; synthetic test evidence; release placement.
- **Blockers:** specialist review, privacy/security approval, API/data contract reconciliation, provider legal checks and documented risk acceptance.
- **Risk acceptance:** none recorded.

## 17. Release recommendation and readiness

**Release recommendation:** Open. This draft does not select Stable Release, Advanced or Supreme Ultra placement and is not implementation approval.

### Definition of Ready
- [ ] Product/domain and engineering owners assigned.
- [ ] Clinical, insurance, agronomy or labour specialist reviewers assigned as applicable.
- [ ] Security/privacy and accessibility reviews assigned.
- [ ] Data classification, consent, retention and roles approved.
- [ ] Source/provider eligibility and jurisdiction checks completed.
- [ ] API and shared capability mappings approved.
- [ ] Synthetic test plan and evidence requirements approved.

### Definition of Done for this draft
- [x] Purpose, scope and exclusions recorded.
- [x] Functional requirements and acceptance criteria drafted.
- [x] Data, permissions, offline, AI Mitra and safety boundaries recorded.
- [ ] Formal domain, security/privacy and accessibility reviews complete.
- [ ] WP-03 capability mapping and API/data contracts approved.
- [ ] Implementation, tests and release evidence linked.

**Current disposition:** Draft for review; not approved, implemented, tested or released.


## WP-07 Wave J semantic review disposition

WP07-R149 (Open): Farm work records do not justify task automation or advanced fraud/risk scoring; capabilities 20 and 35 are Not applicable. Worker rights require transparent corrections, access and dispute notes; attendance/wage entries are not proof of payment or legal compliance. Sharing, reminders, remote notices and export remain purpose-limited and consent-gated.
