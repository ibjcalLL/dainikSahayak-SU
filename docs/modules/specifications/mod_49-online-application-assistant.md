# Online Application Assistant — Detailed Module Specification

- Module ID: `mod_49`
- Exact catalogue name: Online Application Assistant
- Specification version: 0.1
- Status: Draft — pilot specification; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Canonical catalogue: `docs/modules/01-master-service-module-catalogue.md`
- Governance: `docs/governance/08-module-specification-governance-and-risk-rubric.md`

## 1. Purpose and outcomes

**Domain:** Application preparation and guided completion.

Help users understand application requirements, organise information, prepare drafts and navigate official application processes while clearly separating assistance from official submission.

**Intended users:** Residents, students, job applicants and other users completing supported public/private applications; guardian assistance only where lawful and authorised.

**Target outcomes:** users can complete the supported local workflow, understand data provenance and limitations, correct their records, and know when an external or professional process remains outstanding. Product metrics should measure task completion, error recovery and user comprehension—not sensitive content or unnecessary personal profiling.

Assumptions: account identity, consent, permissions, audit, localisation, storage and offline contracts are supplied by shared platform services. No external provider is assumed available merely because a candidate integration is named.

## 2. Scope and exclusions

### In scope
- Guided checklist and user-provided information capture.
- Draft field preparation and document checklist.
- User-directed navigation guidance with final review and manual submission by default.
- Status notes based on user entry or verified provider response.

### Explicitly out of scope
- Credential harvesting, OTP collection, bypassing CAPTCHA/access controls or unauthorised scraping.
- Submitting applications or paying fees without a verified authorised integration and explicit confirmation.
- Guaranteeing eligibility, acceptance or processing time.

### Boundaries with adjacent modules
mod_29 Aadhaar/PAN/Voter ID helper and mod_18–mod_20 certificate helpers may provide user-selected documents; do not automatically pull identity data. mod_92 status tracker may consume a confirmed provider status only via explicit contract.

Canonical data ownership stays with this module for its domain entities. Cross-module links are references or explicit exports, not permission to read or mutate another module's records.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
| --- | --- | --- | --- | --- | --- |
| FR-001 | Applicant | Select application type | Supported workflow and jurisdiction selected | Show source, jurisdiction, last-verified date and limitations. | Must |
| FR-002 | Applicant | Prepare application checklist | Current checklist source available or marked unverified | Create checklist and identify mandatory/optional evidence without inventing requirements. | Must |
| FR-003 | Applicant | Enter details and attach documents | User controls data and permissions | Validate format, preview and save a draft; minimise sensitive fields. | Must |
| FR-004 | Applicant | Review prepared application | Draft complete enough for preview | Show field-by-field summary, destination and unresolved items; require user review. | Must |
| FR-005 | Applicant | Open official portal or record status | Official destination known | Open official link; user completes portal actions. Status entered by user remains user-reported. | Must |
| FR-006 | Applicant | Use connected submission provider (future) | Provider approved, eligible and authorised | Show exact payload, recipient, fees and terms; require re-authentication/confirmation and provider receipt. | Could |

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
| application_type | Yes | Controlled ID | Supported workflow | Personal | User |
| jurisdiction | Yes | Country/state/authority | No inferred jurisdiction; user confirms | Personal | User |
| applicant_fields | Variable | Typed fields | Per workflow schema; minimise | Potentially sensitive | User |
| documents | Variable | File references | Type/size/virus checks; preview | Sensitive | User |
| source_version | Yes | Source metadata | Must expose effective/verified date | Low | Maintained source registry |
| status | Yes | State enum + provenance | User-reported vs provider-confirmed | Potentially sensitive | User/provider |

**Outputs:** on-screen result/record and user-requested export where listed in requirements. Exports include generation time, scope, provenance, relevant assumptions and a clear distinction between user-created and provider-confirmed data.

**Accessibility:** labels must remain visible, errors tied to fields, focus order predictable, large text supported and primary actions keyboard/screen-reader accessible. Avoid colour-only state indicators.

## 6. Data classification, ownership and lifecycle

| Data entity | Subject/owner | Classification | Purpose | Storage | Retention | Rights |
| --- | --- | --- | --- | --- | --- | --- |
| ApplicationDraft | Applicant | Sensitive, varies by workflow | Prepare application | Encrypted local/server based on consent | User-configurable; legal retention review | Export/delete |
| ChecklistItem | Applicant | Personal | Track preparation | Local/server sync | With application | Update/delete |
| ApplicationStatusEvent | Applicant | Potentially sensitive | Status history | Local/server | User-configurable | Correct with provenance; export/delete |
| ProviderReceipt | Applicant | Sensitive | Evidence of provider response | Secure server storage | Policy/legal review | Export/access controlled |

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
| Checklist and draft preparation | Offline-assisted | Cached workflow schema and encrypted local data | Yes, local draft only | Draft UUID + version | Conflict copy; no overwrite | Saved locally / waiting to sync |
| Official portal status check | Online-required | Official endpoint and user reference | No | Provider request ID if supported | Provider authoritative | Online verification required |
| External application submission | Online-required | Approved provider and current auth | Never queue | Provider idempotency token | Provider receipt required | Pending / provider-confirmed / failed |

Local sensitive data is encrypted using platform-appropriate key protection. Pending operations are account-scoped and must not cross account switching. Retry only idempotent local data sync; never automatically retry or submit an external consequential action. Expired sessions, revoked grants, schema changes, storage exhaustion and corrupted local state must produce actionable recovery rather than silent data loss.

## 9. External sources and integrations

Official portal navigation is link-out/manual by default. Each portal adapter is Proposed / Not verified until written authorisation, terms, API/security review and sandbox evidence exist. Never store portal passwords, OTPs or recovery codes.

Any future provider must have a named owner, permitted-use and contract review, consent, security assessment, sandbox evidence, rate-limit/cost model, monitoring, incident contact, source freshness and tested fallback. Until then the provider status is **Proposed / Not verified**.

## 10. Shared platform capabilities and dependencies

| Capability ID | Exact capability name | Use / contract |
| --- | --- | --- |
| 21 | Universal Form Autofill Engine | Prepare local field mapping; never submit without review. |
| 22 | Document Authenticity & Verification Adapter | Only if authorised and verified; not assumed. |
| 24 | Government Integration Gateway | Future authorised adapter; gated. |
| 06 | OCR and document scanning | Optional extraction with user confirmation. |
| 17 | Data export, deletion and privacy controls | Applicant data rights. |
| 03 | Offline and online operating modes | Local draft, online verification boundary. |

Capability names are copied from the approved 38-capability planning register; the exact service/API contract and mapping remain subject to WP-03. Other module dependencies: mod_29 Aadhaar/PAN/Voter ID helper and mod_18–mod_20 certificate helpers may provide user-selected documents; do not automatically pull identity data. mod_92 status tracker may consume a confirmed provider status only via explicit contract.

## 11. AI Mitra assistance and tool contract

Allowed: explain published instructions, create a checklist, help map user-supplied values to draft fields and identify missing items. Prohibited: invent eligibility, fabricate declarations, enter credentials/OTP, bypass portal controls or claim submission. Before any future connected submit, display exact payload, destination and consequences and require explicit confirmation.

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
| Phishing/false portal | Credential or identity theft | Allowlisted official domains, warning on lookalikes, no credential capture | URL/domain review and phishing tests | Security |
| Stale application rules | Rejected application | Source registry, jurisdiction/effective date, stale flag | Scheduled source review | Domain owner |
| AI fabricates applicant facts | False declaration | User-sourced facts only; field-level review | Adversarial prompt tests | Product/legal reviewer |

Threat ownership is provisional until named owners are assigned. Complete a module-specific threat model and relevant specialist review before approval or implementation.

## 14. Observability and operations

Collect only privacy-safe operational measures: workflow start/completion counts, validation/error categories, sync success/failure, latency, crash rates and consented feedback. Do not log raw user inputs, full identifiers, health/legal/financial content, document contents, secrets or provider credentials.

Audit access, permission changes, exports, sharing, deletion and consequential actions. Define support escalation, incident response, retention, feature flags and rollback before production. Availability and latency SLOs remain open until architecture and provider dependencies are validated.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data |
| --- | --- | --- | --- |
| AC-001 | Given an application type, then requirements show jurisdiction, source and verification date or an explicit unverified label. | E2E | Source fixtures |
| AC-002 | Given a draft, then every populated field can be reviewed and edited before export/opening portal. | E2E | Draft fixture |
| AC-003 | Given a portal URL outside the allowlist, then the app warns and does not present it as official. | Security | Lookalike URLs |
| AC-004 | Given offline mode, then draft preparation works but submission/status verification is clearly unavailable. | E2E | Airplane mode |
| AC-005 | Given no authorised provider, then no submit button or success claim is displayed. | Integration | No-provider config |
| AC-006 | Given AI output, then factual declarations remain sourced to user input and are editable. | Safety/E2E | Prompt injection fixtures |

Acceptance criteria are proposed and must be refined by assigned domain, engineering, security/privacy and accessibility reviewers. Add test IDs and CI evidence when implementation exists; no tests are claimed as run by this specification.

## 16. Dependencies, risks and open decisions

- **Shared platform:** listed in section 10; exact mapping and service contracts pending WP-03.
- **Adjacent modules:** mod_29 Aadhaar/PAN/Voter ID helper and mod_18–mod_20 certificate helpers may provide user-selected documents; do not automatically pull identity data. mod_92 status tracker may consume a confirmed provider status only via explicit contract.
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
