# Family Budget & Expense Manager — Detailed Module Specification

- Module ID: `mod_37`
- Exact catalogue name: Family Budget & Expense Manager
- Specification version: 0.1
- Status: Draft — pilot specification; WP-07 R3 High Wave E first-pass semantic review complete; independent finance-domain/security/privacy/accessibility approval pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`
- Governance: `docs/governance/08-module-specification-governance-and-risk-rubric.md`

## 1. Purpose and outcomes

**Domain:** Private household financial record management.

Help an individual or consenting household organise budgets, income/expense entries and category summaries without connecting to banks by default.

**Intended users:** Account owner, invited adult household members and explicitly delegated contributors; minors require age-appropriate restrictions.

**Target outcomes:** users can complete the supported local workflow, understand data provenance and limitations, correct their records, and know when an external or professional process remains outstanding. Product metrics should measure task completion, error recovery and user comprehension—not sensitive content or unnecessary personal profiling.

Assumptions: account identity, consent, permissions, audit, localisation, storage and offline contracts are supplied by shared platform services. No external provider is assumed available merely because a candidate integration is named.

## 2. Scope and exclusions

### In scope
- User-entered income, expense and budget records.
- Categories, periods, recurring reminders (not automatic payments), summaries and exports.
- Optional shared household budget with granular role grants and audit history.

### Explicitly out of scope
- Banking, payment initiation, credit decisions or tax advice.
- Automatic access to another family member's accounts or private records.
- Treating imported data as a verified bank balance.

### Boundaries with adjacent modules
mod_70 debt records and mod_71 bank transaction account book remain separate domains; imports must not silently merge. mod_66 family tasks may link reminders but not gain ledger access.

Canonical data ownership stays with this module for its domain entities. Cross-module links are references or explicit exports, not permission to read or mutate another module's records.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
| --- | --- | --- | --- | --- | --- |
| FR-001 | Owner | Create household budget | Owner authenticated | Set currency, period and category limits; retain budget version. | Must |
| FR-002 | Owner/contributor | Record income or expense | Permission to add to selected budget | Store amount, date, category, source and optional note; mark user-entered/imported. | Must |
| FR-003 | Owner | Invite adult member | Invitee accepts scoped invitation | Grant only selected read/add/edit permissions; record consent and expiry/revocation. | Must |
| FR-004 | Owner | View summaries | Access permitted records | Calculate totals and budget variance with date-range and category filters. | Must |
| FR-005 | Owner | Export or delete records | Re-authentication for sensitive export/delete | Provide export and explain effect on shared views, backups and legal retention. | Should |
| FR-006 | Contributor | Correct a transaction | Record exists and permission allows edit | Preserve audit/change history and resolve concurrent edits visibly. | Must |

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
| amount | Yes | Decimal + currency | Positive; separate income/expense type; currency consistency | Financial | User/import |
| transaction_date | Yes | Date/time | Valid; timezone stored where needed | Financial | User/import |
| category | Yes | Controlled category or custom | No hidden automatic reclassification | Personal | User |
| description | No | Text | Length limit; warn against secrets | Potentially sensitive | User |
| source_type | Yes | Enum | User-entered/imported; source reference if imported | Financial | System |
| sharing_grant | No | Role/scope/expiry | Explicit consent and revocation | Sensitive | Owner/invitee |

**Outputs:** on-screen result/record and user-requested export where listed in requirements. Exports include generation time, scope, provenance, relevant assumptions and a clear distinction between user-created and provider-confirmed data.

**Accessibility:** labels must remain visible, errors tied to fields, focus order predictable, large text supported and primary actions keyboard/screen-reader accessible. Avoid colour-only state indicators.

## 6. Data classification, ownership and lifecycle

| Data entity | Subject/owner | Classification | Purpose | Storage | Retention | Rights |
| --- | --- | --- | --- | --- | --- | --- |
| HouseholdBudget | Owner | Financial | Budget planning | Encrypted local + server sync if enabled | User-defined; policy review required | Export/delete |
| LedgerEntry | Entry subject/household owner | Financial | Income/expense record | Encrypted local + server sync | User-defined; retention/legal review | Correct/export/delete |
| AccessGrant | Grantor/grantee | Sensitive | Scoped sharing | Server + local cache of effective scope | Until expiry/revocation | Revoke/audit |
| AuditEvent | Affected account | Sensitive metadata | Security and accountability | Server; protected local queue only if needed | Policy-defined | Not user-editable; privacy notice |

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
| Create/edit own entries | Offline-ready | Encrypted local database and account partition | Yes, data mutations only | Entry UUID + operation UUID | Field-level merge where safe; conflict copy for same-field edits | Saved locally / waiting to sync |
| Invite/revoke member | Online-required | Authenticated session | No | Server grant version | Server-authoritative; no offline grant activation | Online verification required |
| Export local data | Offline-assisted | Local data and re-authentication | No | Export job UUID | Snapshot; warn if not all server data synced | Local export / incomplete sync warning |

Local sensitive data is encrypted using platform-appropriate key protection. Pending operations are account-scoped and must not cross account switching. Retry only idempotent local data sync; never automatically retry or submit an external consequential action. Expired sessions, revoked grants, schema changes, storage exhaustion and corrupted local state must produce actionable recovery rather than silent data loss.

## 9. External sources and integrations

No bank integration in baseline. User-controlled CSV/PDF statement import may be separately scoped, with parser preview, duplicate detection, provenance and explicit commit. Open banking/account aggregation is Proposed / Not verified and requires provider eligibility, consent and security review.

Any future provider must have a named owner, permitted-use and contract review, consent, security assessment, sandbox evidence, rate-limit/cost model, monitoring, incident contact, source freshness and tested fallback. Until then the provider status is **Proposed / Not verified**.

## 10. Shared platform capabilities and dependencies

| Capability ID | Exact capability name | Use / contract |
| --- | --- | --- |
| 08 | Family profiles and controlled sharing | Household membership and scoped grants. |
| 03 | Offline and online operating modes | Encrypted local ledger and sync. |
| 10 | Secure local database and backup | Local storage and recovery controls. |
| 17 | Data export, deletion and privacy controls | User rights workflows. |
| 09 | Daily reminders and intelligent notifications | Budget review reminders only, no sensitive details. |
| 35 | Advanced Fraud & Risk Detection | Optional abuse/anomaly signals; no opaque denial of access. |

First-pass WP-07 review confirms the current mapping rationale: 08 remains Conditional for explicit household grants; 09 is Required for local budget-review reminders; 30 remains Optional for user-reviewed budget recommendations; 33 remains Conditional for a separately scoped, supported structured import/export workflow. Capabilities 11 and 26 remain Not applicable because payment initiation and UPI adapter use are excluded. Capability names are copied from the planning register; service/API contracts and classification approval remain pending. Other module dependencies: mod_70 debt records and mod_71 bank transaction account book remain separate domains; imports must not silently merge. mod_66 family tasks may link reminders but not gain ledger access.

## 11. AI Mitra assistance and tool contract

Allowed: explain categories, summarise only records user can access, prepare a proposed budget from explicitly selected data. Prohibited: access non-consenting household member records, give investment/credit advice, move money or alter entries without review. Any proposed batch categorisation requires preview and confirmation. AI processing of financial records is opt-in, minimised and disclosed.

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
| Unauthorised family access | Financial privacy harm | Per-record grants, adult consent, revocation, tenant isolation | Negative permission tests and audit review | Security/privacy |
| Duplicate imported entries | Incorrect summaries | Source fingerprints, preview and duplicate review | Import reconciliation suite | Engineering |
| Sensitive content in notifications/logs | Disclosure | Generic notifications; redact logs and analytics | Telemetry scan | Privacy/security |

Threat ownership is provisional until named owners are assigned. Complete a module-specific threat model and relevant specialist review before approval or implementation.

## 14. Observability and operations

Collect only privacy-safe operational measures: workflow start/completion counts, validation/error categories, sync success/failure, latency, crash rates and consented feedback. Do not log raw user inputs, full identifiers, health/legal/financial content, document contents, secrets or provider credentials.

Audit access, permission changes, exports, sharing, deletion and consequential actions. Define support escalation, incident response, retention, feature flags and rollback before production. Availability and latency SLOs remain open until architecture and provider dependencies are validated.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data |
| --- | --- | --- | --- |
| AC-001 | Given a valid entry, when saved, then it is assigned a stable ID and source provenance. | Integration | Income/expense fixtures |
| AC-002 | Given a household member without ledger grant, when opening budget data, then access is denied. | Security/E2E | Two adult accounts |
| AC-003 | Given grant revocation, then cached access is invalidated at next secure sync/session check and future reads are denied. | Security | Revocation fixture |
| AC-004 | Given offline entry edits, then sync preserves unique entries and surfaces same-field conflicts without silent overwrite. | Integration/E2E | Concurrent edit fixture |
| AC-005 | Given import preview, then duplicates and source type are visible before commit. | E2E | CSV with duplicate rows |
| AC-006 | Given export/deletion, then user receives scope and shared-view consequences before confirmation. | E2E | Household test data |

Acceptance criteria are proposed and must be refined by assigned domain, engineering, security/privacy and accessibility reviewers. Add test IDs and CI evidence when implementation exists; no tests are claimed as run by this specification.

## 16. Dependencies, risks and open decisions

- **Shared platform:** listed in section 10; exact mapping and service contracts pending WP-03.
- **Adjacent modules:** mod_70 debt records and mod_71 bank transaction account book remain separate domains; imports must not silently merge. mod_66 family tasks may link reminders but not gain ledger access.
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
