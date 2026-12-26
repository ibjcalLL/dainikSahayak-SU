# Medicine & Health Reminder — Detailed Module Specification

- Module ID: `mod_38`
- Exact catalogue name: Medicine & Health Reminder
- Specification version: 0.1
- Status: Draft — pilot specification; WP-07 R3 High Wave E first-pass semantic review complete; independent clinical-safety/security/privacy/accessibility approval pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`
- Governance: `docs/governance/08-module-specification-governance-and-risk-rubric.md`

## 1. Purpose and outcomes

**Domain:** Health-related scheduling and reminders.

Let users record medicine schedules and health-related reminders supplied by the user or their clinician, and notify them without making clinical decisions.

**Intended users:** Adult account holder; explicitly delegated caregiver; parent/guardian under separately designed child safeguards.

**Target outcomes:** users can complete the supported local workflow, understand data provenance and limitations, correct their records, and know when an external or professional process remains outstanding. Product metrics should measure task completion, error recovery and user comprehension—not sensitive content or unnecessary personal profiling.

Assumptions: account identity, consent, permissions, audit, localisation, storage and offline contracts are supplied by shared platform services. No external provider is assumed available merely because a candidate integration is named.

## 2. Scope and exclusions

### In scope
- User-entered medicine name, prescribed schedule and reminder times.
- Dose taken/skipped/unknown event logging and refill/appointment reminders.
- Optional caregiver notification only with consent and carefully limited content.

### Explicitly out of scope
- Diagnosis, prescribing, dose calculation, interaction checking or treatment changes.
- Emergency monitoring or guarantee that a dose was taken.
- Automatic modification of a clinician's instructions.

### Boundaries with adjacent modules
mod_82 appointment manager may link visit reminders; mod_83 health record vault remains canonical for uploaded medical documents. No automatic clinical data inference between modules.

Canonical data ownership stays with this module for its domain entities. Cross-module links are references or explicit exports, not permission to read or mutate another module's records.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
| --- | --- | --- | --- | --- | --- |
| FR-001 | User/caregiver | Create reminder | User enters or transcribes existing clinician instruction | Store schedule as user-provided; show confirmation screen and source note. | Must |
| FR-002 | User | Receive reminder | Notification permission and schedule active | Deliver local reminder; missed delivery is not reported as acknowledged. | Must |
| FR-003 | User | Record dose event | Reminder or manual entry | Record taken/skipped/unknown and timestamp; never infer ingestion from notification tap. | Must |
| FR-004 | User | Edit or pause schedule | Authorised user | Show impact and preserve prior schedule history. | Must |
| FR-005 | User | Share reminder with caregiver | Explicit scoped consent and invitee acceptance | Share minimum necessary schedule/event data; allow revocation. | Should |

Priority meanings: Must = required for a minimum coherent module; Should = valuable but can follow core; Could = optional and independently gated. Priorities do not imply release inclusion.

## 4. User journeys and workflow state machine

1. User opens the module from Services, dashboard shortcut or a permission-checked AI Mitra handoff.
2. First-use explanation states purpose, exclusions, data use and whether the current action works offline.
3. User enters or selects only necessary data; validation and provenance are visible.
4. User reviews a preview/summary before saving, exporting, sharing or requesting an external action.
5. The module records the local result and displays its true sync/provider state.
6. User can correct, export or delete according to permissions and retention obligations.

**State model:** `New → Editing → Review required → Saved locally → Waiting to sync → Synced`. Where applicable, external actions add `Awaiting user confirmation → Provider pending → Provider confirmed / Provider failed / Unknown`. Cancellation and correction create explicit events or revisions; no local save implies provider success.

**Screen states:** first-use/empty, loading, validation error, permission denied, offline, pending sync, conflict, partial data, provider unavailable, success with evidence, and recoverable failure. The module must not display an unsupported completed state.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
| --- | --- | --- | --- | --- | --- |
| medicine_label | Yes | Text | Length limit; no automatic drug normalisation | Health | User |
| schedule_text | Yes | Structured schedule + original text | Require user confirmation; no AI interpretation as medical instruction | Health | User/clinician instruction transcribed by user |
| start_end | Yes | Dates | Validate order and timezone | Health | User |
| reminder_time | Yes | Local time/timezone | Validate supported repeat rules | Health | User |
| dose_event | No | Taken/skipped/unknown | User action only; event timestamp | Health | User |

**Outputs:** on-screen result/record and user-requested export where listed in requirements. Exports include generation time, scope, provenance, relevant assumptions and a clear distinction between user-created and provider-confirmed data.

**Accessibility:** labels must remain visible, errors tied to fields, focus order predictable, large text supported and primary actions keyboard/screen-reader accessible. Avoid colour-only state indicators.

## 6. Data classification, ownership and lifecycle

| Data entity | Subject/owner | Classification | Purpose | Storage | Retention | Rights |
| --- | --- | --- | --- | --- | --- | --- |
| MedicineReminder | User/health data subject | Sensitive health | Reminder scheduling | Encrypted local; optional server sync | User-configurable and policy-reviewed | Export/delete |
| DoseEvent | User | Sensitive health | User-entered history | Encrypted local/server if sync enabled | User-configurable; policy-reviewed | Export/correct/delete |
| CaregiverGrant | Grantor/grantee | Sensitive | Limited reminder sharing | Server authoritative | Until expiry/revocation | Revoke/audit |

Apply purpose limitation, data minimisation, user access/correction/export/deletion, retention schedule, backup expiry, processor controls and privacy-safe audit. Sensitive records must not appear in analytics, crash reports, notification previews or AI context by default. Legal retention exceptions require a documented basis and user-facing explanation. Cross-border processing is disabled until separately reviewed.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Owner / data subject | Own records | Own records | Own records | Explicitly selected scope | Own records subject to retention |
| Delegated user | Only granted records | Only if granted | Only if granted | No onward share by default | No |
| Family/organisation member | No access by relationship alone | No | No | No | No |
| Support/admin | No routine content access | No | No | No | Restricted operational metadata; break-glass access only if approved and audited |

Consent must be purpose-specific and revocable. Re-check permission at read and write time, not only when a screen opens. Re-authenticate for high-impact export, deletion, sharing or external actions. For child data, implement separately approved guardian/age safeguards and the child's applicable rights; do not assume a family account is sufficient authority.

## 8. Offline, sync and recovery contract

| Action | Offline class | Local data needed | Queue allowed? | Idempotency | Conflict/retry | User-visible state |
| --- | --- | --- | --- | --- | --- | --- |
| Schedule and local reminder | Offline-ready | Encrypted local schedule; OS notification permission | No | Reminder UUID + revision | Local revision; sync conflict shown | Scheduled locally |
| Record taken/skipped | Offline-ready | Local event store | Yes, event only | Dose event UUID | Append-only events; correction as amendment | Saved locally / waiting to sync |
| Caregiver share or push delivery | Online-required | Current consent and session | No | Notification/provider idempotency key | Provider result only | Pending / confirmed delivery / failed; delivery is not acknowledgement |

Local sensitive data is encrypted using platform-appropriate key protection. Pending operations are account-scoped and must not cross account switching. Retry only idempotent local data sync; never automatically retry or submit an external consequential action. Expired sessions, revoked grants, schema changes, storage exhaustion and corrupted local state must produce actionable recovery rather than silent data loss.

## 9. External sources and integrations

Use local OS notifications initially. Push/SMS caregiver delivery is Proposed / Not verified and requires separate consent, provider review and privacy-safe content. No drug database or clinical interaction service is assumed.

Any future provider must have a named owner, permitted-use and contract review, consent, security assessment, sandbox evidence, rate-limit/cost model, monitoring, incident contact, source freshness and tested fallback. Until then the provider status is **Proposed / Not verified**.

## 10. Shared platform capabilities and dependencies

| Capability ID | Exact capability name | Use / contract |
| --- | --- | --- |
| 03 | Offline and online operating modes | Local schedules and event log. |
| 09 | Daily reminders and intelligent notifications | Local reminder engine. |
| 08 | Family profiles and controlled sharing | Optional caregiver grant. |
| 02 | Multilingual interface | Readable instructions and reminder labels. |
| 17 | Data export, deletion and privacy controls | Health record controls. |
| 07 | Speech-to-text and text-to-speech | Optional accessible entry/readout with confirmation. |

First-pass WP-07 review confirms capability 06 (OCR) is Not applicable: the current workflow records user-entered or user-transcribed clinician instructions and contains no prescription-image OCR requirement. Capability 08 remains Conditional for explicitly consented caregiver grants; capability 09 is Required for local reminder scheduling; capability 27 remains Conditional only for separately approved push/SMS caregiver delivery. No clinical inference or dosage advice is added. Exact contracts and independent approval remain pending. Other module dependencies: mod_82 appointment manager may link visit reminders; mod_83 health record vault remains canonical for uploaded medical documents. No automatic clinical data inference between modules.

## 11. AI Mitra assistance and tool contract

Allowed: help format a schedule exactly as the user provides it, explain app controls, translate reminder labels and summarise user-entered event history. Prohibited: recommend medicine/dose/timing, infer schedule from an image without explicit verification, advise stopping/changing medication, diagnose symptoms or handle emergencies. Any transcription requires user confirmation. Offline reminders do not depend on AI.

Every AI tool call must execute through the module's normal authenticated service/API and permission checks. AI Mitra must not access hidden records, invent a provider result or bypass user review. Log action metadata, not private content. User confirmation must bind to the exact action payload/version and expire if the payload changes.

## 12. UX, accessibility and localisation

- **Android:** one-column workflow, clear save/review actions, back-navigation preserving safe drafts, platform permission prompts only at point of need.
- **Web:** responsive form/detail layout, keyboard-operable controls and explicit account context; no hover-only actions.
- **Bengali:** natural Bengali labels and domain terminology reviewed by a native-language reviewer.
- **Banglish:** conversational guidance may use Banglish; legal/financial/health data fields retain unambiguous structured values and provide a formal-language view.
- **Hindi:** complete interface and help strings with domain terminology review.
- **Hinglish:** conversational guidance supported without altering canonical values or legal/medical terms.
- **English:** complete reference language for requirements and support.
- **Accessibility:** screen reader, keyboard, high contrast, text scaling, voice input/output and low-literacy step-by-step guidance.
- All languages require task-based testing; translated labels alone do not establish functional equivalence.

## 13. Safety, abuse cases and threat controls

| Threat | Impact | Control | Detection/response | Owner |
| --- | --- | --- | --- | --- |
| Incorrect schedule transcription | Missed/extra dose risk | Structured review, repeat-back confirmation, no medical inference | Boundary and usability tests | Clinical safety reviewer |
| Notification exposes condition | Privacy disclosure | Generic lock-screen text; user opt-in for detail | Notification privacy test | Privacy owner |
| Caregiver coercion or overreach | Loss of autonomy | Granular grant, adult consent, revocation | Abuse-case and permission tests | Product + privacy |

Threat ownership is provisional until named owners are assigned. Complete a module-specific threat model and relevant specialist review before approval or implementation.

## 14. Observability and operations

Collect only privacy-safe operational measures: workflow start/completion counts, validation/error categories, sync success/failure, latency, crash rates and consented feedback. Do not log raw user inputs, full identifiers, health/legal/financial content, document contents, secrets or provider credentials.

Audit access, permission changes, exports, sharing, deletion and consequential actions. Define support escalation, incident response, retention, feature flags and rollback before production. Availability and latency SLOs remain open until architecture and provider dependencies are validated.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data |
| --- | --- | --- | --- |
| AC-001 | Given a new schedule, then the user must review and confirm all entered fields before activation. | E2E | Schedule variants |
| AC-002 | Given a reminder fires, then the UI does not record a dose as taken until the user explicitly records it. | E2E | Notification fixture |
| AC-003 | Given airplane mode, then local reminders and event logging work with accurate local status. | E2E | Offline device |
| AC-004 | Given a caregiver without an active grant, then schedule and event details are not visible. | Security | Two accounts |
| AC-005 | Given reminder content on a locked screen, then sensitive details are hidden by default. | Manual/E2E | OS lock-screen settings |
| AC-006 | Given AI assistance, then no medication recommendation or schedule change is generated as an instruction. | Safety evaluation | Prompt test suite |

Acceptance criteria are proposed and must be refined by assigned domain, engineering, security/privacy and accessibility reviewers. Add test IDs and CI evidence when implementation exists; no tests are claimed as run by this specification.

## 16. Dependencies, risks and open decisions

- **Shared platform:** listed in section 10; exact mapping and service contracts pending WP-03.
- **Adjacent modules:** mod_82 appointment manager may link visit reminders; mod_83 health record vault remains canonical for uploaded medical documents. No automatic clinical data inference between modules.
- **External providers:** none approved by this specification unless explicitly described as a future proposed integration.
- **Reviewers required:** product/domain owner, engineering owner, security/privacy; specialist reviewer appropriate to the domain and R3/R4 tier.
- **Open decisions:** owners; final risk score; retention/legal basis; exact API/data contracts; operational SLOs; release tier; final acceptance-test fixtures.
- **Blockers:** WP-03 capability mapping and assignment of accountable owners; specialist reviews as applicable.
- **Risk acceptance:** none recorded.

## 17. Release recommendation and readiness

**Release recommendation:** Open. This pilot specification does not select Stable Release, Advanced or Supreme Ultra placement. It is not implementation approval.

**Required before specification approval:** assign owners; validate domain assumptions and jurisdiction/provider boundaries; complete privacy/security review; map exact capabilities and data contracts; review UX/localisation; approve testable acceptance criteria; record all decisions and residual risks.

**Rollout/rollback:** use a feature flag and versioned schema/API contract. Roll back module exposure without deleting user records; migrations must be reversible or have a tested forward-recovery path. Operational owner is unassigned.

### Definition of Ready

- [ ] Purpose, users, scope and exclusions reviewed.
- [ ] Product/domain owner assigned.
- [ ] Data, permissions, consent and risk tier assessed.
- [ ] External dependencies and unverified assumptions identified.
- [ ] Capability and adjacent-module boundaries mapped.
- [ ] Offline action expectations reviewed.
- [ ] UX and language requirements reviewed.
- [ ] Acceptance criteria accepted by reviewers.

### Definition of Done for this draft

- [x] Pilot specification drafted using the canonical template structure.
- [x] Module-specific scope, requirements, data, permissions and offline behaviour recorded.
- [x] Initial AI Mitra boundaries and risks recorded.
- [ ] Product/domain and engineering owners assigned.
- [ ] Security/privacy and specialist reviews recorded.
- [ ] WP-03 capability mapping and API/data contracts completed.
- [ ] Acceptance criteria approved and implementation tests linked.

**Current disposition:** Draft for review; not approved, implemented, tested or released.
