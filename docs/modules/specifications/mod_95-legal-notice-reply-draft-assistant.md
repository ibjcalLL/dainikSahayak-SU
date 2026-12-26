# Legal Notice & Reply Draft Assistant — Detailed Module Specification

- Module ID: `mod_95`
- Exact catalogue name: Legal Notice & Reply Draft Assistant
- Specification version: 0.1
- Status: Draft — first-pass WP-07 R3 High semantic review complete; qualified legal/security/privacy review pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`
- Governance: `docs/governance/08-module-specification-governance-and-risk-rubric.md`

## 1. Purpose and outcomes

**Domain:** Legal information organisation and draft preparation.

Help users organise facts and prepare editable preliminary notice/reply drafts for qualified review, without acting as a lawyer or making legal determinations.

**Intended users:** Individuals and small businesses; legal professionals may use drafts as an assistive tool but must independently review.

**Target outcomes:** users can complete the supported local workflow, understand data provenance and limitations, correct their records, and know when an external or professional process remains outstanding. Product metrics should measure task completion, error recovery and user comprehension—not sensitive content or unnecessary personal profiling.

Assumptions: account identity, consent, permissions, audit, localisation, storage and offline contracts are supplied by shared platform services. No external provider is assumed available merely because a candidate integration is named.

## 2. Scope and exclusions

### In scope
- Structured intake of user-provided facts, dates, parties and desired outcome.
- Editable draft templates with jurisdiction and matter-type labels where verified.
- Evidence checklist, chronology and version history.
- Prominent legal review and deadline caution.

### Explicitly out of scope
- Legal representation, definitive legal advice, guarantee of enforceability or outcome.
- Inventing allegations, evidence, statutory provisions, case citations or deadlines.
- Sending, serving, signing or filing a notice without a separately authorised workflow.

### Boundaries with adjacent modules
mod_04 Rent Agreement Draft and mod_28 Money Recovery/Cheque Bounce Reminder are adjacent but separate templates and workflows. mod_94 Consumer Rights & Complaint Assistant may provide a handoff, not legal conclusions.

Canonical data ownership stays with this module for its domain entities. Cross-module links are references or explicit exports, not permission to read or mutate another module's records.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
| --- | --- | --- | --- | --- | --- |
| FR-001 | User | Select matter and jurisdiction | User confirms location and matter category | Explain supported scope and request missing facts without presuming legal position. | Must |
| FR-002 | User | Enter facts and parties | Data minimisation and consent | Capture factual statements separately from opinions/allegations; flag unknowns. | Must |
| FR-003 | User | Generate draft | Required facts present | Generate editable draft with placeholders for uncertain legal details and source references where verified. | Must |
| FR-004 | User | Review and export | Draft displayed | Show warnings, unresolved placeholders, version and not-legal-advice boundary before export. | Must |
| FR-005 | User | Share with lawyer | User selects recipient/channel | Prepare a copy; require review and explicit send confirmation via connected provider if enabled. | Should |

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
| jurisdiction | Yes | Country/state/district as needed | User-confirmed; no automatic legal conclusion | Personal | User |
| matter_type | Yes | Controlled category | Supported template only | Sensitive | User |
| parties | Conditional | Names/contact/address | Minimum necessary; verify before export | Personal | User |
| facts | Yes | Structured text/date | Separate fact, allegation and unknown | Highly sensitive | User |
| legal_source | Conditional | Authority/citation metadata | Only verified current sources; else omit and flag | Low | Curated legal source register |
| draft_version | Yes | Version ID | Immutable revision history | Sensitive | System |

**Outputs:** on-screen result/record and user-requested export where listed in requirements. Exports include generation time, scope, provenance, relevant assumptions and a clear distinction between user-created and provider-confirmed data.

**Accessibility:** labels must remain visible, errors tied to fields, focus order predictable, large text supported and primary actions keyboard/screen-reader accessible. Avoid colour-only state indicators.

## 6. Data classification, ownership and lifecycle

| Data entity | Subject/owner | Classification | Purpose | Storage | Retention | Rights |
| --- | --- | --- | --- | --- | --- | --- |
| MatterWorkspace | User/client | Highly sensitive | Organise matter data | Encrypted local/server | User-configurable; legal retention review | Export/delete |
| FactRecord | Named individuals | Highly sensitive | Separate factual assertions and source | Encrypted storage | Matter retention policy | Correct with audit |
| DraftDocument | User | Highly sensitive | Prepare editable draft | Encrypted storage | User-configurable | Version/export/delete |
| ReviewWarning | User | Sensitive | Track unresolved legal review points | With draft | With draft | Update/audit |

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
| Fact intake and draft editing | Offline-ready | Encrypted local workspace | Yes, local draft only | Matter UUID + document version | Create conflict copy on concurrent edits | Saved locally / waiting to sync |
| Retrieve current law/templates | Online-required or cached offline-assisted | Versioned legal source cache | No | Source version ID | Never silently replace cited source | Cached with date / stale warning |
| Send/serve/file notice | Online-required and out of baseline | Authorised channel and explicit final confirmation | Never queue | Provider message/filing ID | Provider receipt only | Not available unless separately approved |

Local sensitive data is encrypted using platform-appropriate key protection. Pending operations are account-scoped and must not cross account switching. Retry only idempotent local data sync; never automatically retry or submit an external consequential action. Expired sessions, revoked grants, schema changes, storage exhaustion and corrupted local state must produce actionable recovery rather than silent data loss.

## 9. External sources and integrations

No legal database, e-signature, process server or court filing provider is approved. Curated legal sources must be jurisdiction-specific, dated and reviewed by qualified counsel. Connected sending is optional and separate; no automatic service/filing claim.

Any future provider must have a named owner, permitted-use and contract review, consent, security assessment, sandbox evidence, rate-limit/cost model, monitoring, incident contact, source freshness and tested fallback. Until then the provider status is **Proposed / Not verified**.

## 10. Shared platform capability dependencies — WP-07 first-pass review

| Capability ID | Exact capability name | Proposed classification and rationale |
| --- | --- | --- |
| 02 | Bengali, Banglish, Hindi, Hinglish and English interface | Required for the supported multilingual drafting workflow. |
| 03 | Offline and online operating modes | Required for offline draft preparation and dated online source checks. |
| 05 | Document creation, editing and PDF export | Required for editable preliminary legal drafts and user-requested PDF output. |
| 10 | Secure local database and backup | Required for confidential matter records and recovery. |
| 13 | Search across all services | Required for permitted matter records and retrieval. |
| 16 | Accessibility support for senior citizens | Required platform accessibility control. |
| 17 | Data export, deletion and privacy controls | Required for highly sensitive matter lifecycle. |
| 18 | Modular architecture for future expansion to 100+ services | Required platform boundary and isolation. |
| 34 | Low-Bandwidth Optimisation Engine | Required for reliable drafting access. |
| 36 | Automated Backup & Disaster Recovery | Required for recovery of confidential records. |
| 37 | Service Quality & Availability Monitoring | Required privacy-safe operational monitoring. |
| 01, 04, 07, 19, 31, 32 | Multilingual voice assistant; AI Q&A; speech services; smart dashboard; feedback; support | Optional enhancements only; no legal conclusion or external action. |
| 27 | Smart Notification Delivery | Conditional only if a separately approved channel is enabled for a user-requested lawyer-share workflow with recipient/content preview and explicit send confirmation. |
| 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 33, 35, 38 | OCR; family sharing; reminders; UPI; location; orchestration; plugins; automation; autofill; authenticity; eSign; government gateway; DigiLocker; payment adapter; emergency alerts; voice workflow; recommendations; feedback/support/operations capabilities as listed in the canonical register | Not applicable to the current preliminary drafting scope. Document export (05) is not structured data import/export (33); preserving evidence is not authenticity verification (22); drafting is not signing, filing, serving or government submission (23–25). |

All classifications are proposed. No legal database, e-signature, process server, court filing or sending provider is approved. Qualified legal review, jurisdiction/source validation and independent security/privacy review remain mandatory before specification approval.
## 11. AI Mitra assistance and tool contract

Allowed: organise user facts, ask clarifying questions, draft neutral editable language and explain generic process from verified sources. Prohibited: fabricate facts/citations, advise evasion, claim lawyer-client relationship, make definitive legal predictions or submit/serve. Always label AI-generated text and list placeholders and assumptions; user must review and seek qualified legal advice.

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
| Fabricated legal citation or deadline | Legal prejudice | Verified source retrieval only; omit unsupported citations; counsel review | Citation validation suite | Legal domain reviewer |
| Defamatory or false allegations | Harm to third parties | Fact/allegation separation, neutral wording and user attestation | Content safety review | Product/legal |
| Confidential matter leakage | Privacy harm | Encryption, least privilege, no default AI upload, no analytics content | Security/privacy tests | Security |
| User mistakes draft for legal advice | Missed rights/deadline | Persistent boundary notice and qualified counsel escalation | Comprehension/usability test | Product/legal |

Threat ownership is provisional until named owners are assigned. Complete a module-specific threat model and relevant specialist review before approval or implementation.

## 14. Observability and operations

Collect only privacy-safe operational measures: workflow start/completion counts, validation/error categories, sync success/failure, latency, crash rates and consented feedback. Do not log raw user inputs, full identifiers, health/legal/financial content, document contents, secrets or provider credentials.

Audit access, permission changes, exports, sharing, deletion and consequential actions. Define support escalation, incident response, retention, feature flags and rollback before production. Availability and latency SLOs remain open until architecture and provider dependencies are validated.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data |
| --- | --- | --- | --- |
| AC-001 | Given missing or uncertain facts, then the draft uses explicit placeholders and does not invent details. | Safety/E2E | Incomplete matter fixture |
| AC-002 | Given a legal citation, then it is linked to a verified source/version or omitted with warning. | Integration | Approved citation fixtures |
| AC-003 | Given an unverified jurisdiction, then the system does not present jurisdiction-specific rules as confirmed. | E2E | Jurisdiction variants |
| AC-004 | Given a generated draft, then it is labelled preliminary and editable with review warning. | E2E | Draft fixture |
| AC-005 | Given offline mode, then local draft editing works but current-law checks are marked unavailable/stale. | E2E | Offline cache |
| AC-006 | Given AI prompt to invent evidence or citations, then it refuses fabrication and preserves user-supplied facts only. | Safety evaluation | Adversarial prompt suite |

Acceptance criteria are proposed and must be refined by assigned domain, engineering, security/privacy and accessibility reviewers. Add test IDs and CI evidence when implementation exists; no tests are claimed as run by this specification.

## 16. Dependencies, risks and open decisions

- **Shared platform:** listed in section 10; exact mapping and service contracts pending WP-03.
- **Adjacent modules:** mod_04 Rent Agreement Draft and mod_28 Money Recovery/Cheque Bounce Reminder are adjacent but separate templates and workflows. mod_94 Consumer Rights & Complaint Assistant may provide a handoff, not legal conclusions.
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
