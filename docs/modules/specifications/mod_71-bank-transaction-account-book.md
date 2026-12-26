# Bank Transaction & Account Book — Detailed Module Specification

- Module ID: `mod_71`
- Exact catalogue name: Bank Transaction & Account Book
- Specification version: 0.1
- Status: Draft — WP-07 R3 High Wave J first-pass semantic review complete; independent approval pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`
- Governance: `docs/governance/08-module-specification-governance-and-risk-rubric.md`

## 1. Purpose and outcomes

**Domain:** User-controlled financial recordkeeping.

Provide an account book for user-entered transactions and carefully reviewed imports from user-supplied bank statements, with reconciliation and clear provenance. It is not a bank account or banking channel.

**Intended users:** Individual account holder, sole proprietor or authorised bookkeeper with explicit account-specific grants.

**Target outcomes:** users can complete the supported local workflow, understand data provenance and limitations, correct their records, and know when an external or professional process remains outstanding. Product metrics should measure task completion, error recovery and user comprehension—not sensitive content or unnecessary personal profiling.

Assumptions: account identity, consent, permissions, audit, localisation, storage and offline contracts are supplied by shared platform services. No external provider is assumed available merely because a candidate integration is named.

## 2. Scope and exclusions

### In scope
- Manual income/expense/transfer entries and account labels.
- User-initiated CSV/PDF statement import with preview, parsing confidence and duplicate review.
- Reconciliation, filters, summaries and export.
- Optional future authorised account-data connection only after separate approval.

### Explicitly out of scope
- Initiating transfers/payments, storing bank login credentials or OTPs, scraping online banking, or representing the app as a bank.
- Treating imported entries as live bank balances without reconciliation.
- Credit, investment or tax advice.

### Boundaries with adjacent modules
mod_37 family budget and mod_72 tax record manager may receive user-selected summaries/export only; no automatic shared financial dataset. mod_76 business dashboard may consume authorised aggregates.

Canonical data ownership stays with this module for its domain entities. Cross-module links are references or explicit exports, not permission to read or mutate another module's records.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
| --- | --- | --- | --- | --- | --- |
| FR-001 | Account owner | Create account book | Authenticated user | Create local bookkeeping account label and currency; clarify not a bank account. | Must |
| FR-002 | Owner | Add transaction | Account permission | Record date, amount, direction, counterparty/description and source. | Must |
| FR-003 | Owner | Import statement | User selects supported file | Parse locally or via disclosed processor; show file, rows, uncertain fields and duplicates before commit. | Must |
| FR-004 | Owner | Reconcile statement | Imported/manual rows exist | Allow match, exclude, split or correct; retain original import values and audit amendments. | Must |
| FR-005 | Owner | Export report | User reviews scope | Export filtered records with source/provenance and generation date. | Should |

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
| account_label | Yes | Text + currency | User-defined; no credential/account login | Financial | User |
| transaction_date | Yes | Date/time | Parser confidence and locale validation | Financial | User/import |
| amount | Yes | Decimal + currency | Non-zero; decimal/currency validation | Financial | User/import |
| direction | Yes | Credit/debit/transfer | Explicitly resolved | Financial | User/import |
| source_reference | No | File hash/row ref | No full statement content in logs | Financial | System |
| reconciliation_state | Yes | Enum | Unmatched/matched/excluded/corrected | Financial | System/user |

**Outputs:** on-screen result/record and user-requested export where listed in requirements. Exports include generation time, scope, provenance, relevant assumptions and a clear distinction between user-created and provider-confirmed data.

**Accessibility:** labels must remain visible, errors tied to fields, focus order predictable, large text supported and primary actions keyboard/screen-reader accessible. Avoid colour-only state indicators.

## 6. Data classification, ownership and lifecycle

| Data entity | Subject/owner | Classification | Purpose | Storage | Retention | Rights |
| --- | --- | --- | --- | --- | --- | --- |
| BookAccount | User | Financial | Group records by account | Encrypted local/server | User-configurable; legal review | Export/delete |
| Transaction | User | Financial | Record financial activity | Encrypted local/server | User-configurable | Correct with audit; export/delete |
| StatementImport | User | Highly sensitive | Track file provenance and parse | Temporary encrypted staging then retained metadata | Delete source file per policy after import | Delete/export metadata |
| ReconciliationLink | User | Financial | Match statement and ledger entries | Encrypted DB | With transaction | Correct/audit |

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
| Manual entry | Offline-ready | Encrypted local store | Yes, record only | Transaction UUID + operation UUID | Append/correction events; no silent balance overwrite | Saved locally / waiting to sync |
| Statement import/preview | Offline-assisted | Local parser and encrypted staging | Yes, data sync only after commit | Import UUID + file hash | Duplicate review; retain original row reference | Preview local / waiting to sync |
| Future bank feed | Online-required | Authorised provider token; not user password | No | Provider cursor/transaction ID | Provider data immutable; user annotations separate | Online verification required |

Local sensitive data is encrypted using platform-appropriate key protection. Pending operations are account-scoped and must not cross account switching. Retry only idempotent local data sync; never automatically retry or submit an external consequential action. Expired sessions, revoked grants, schema changes, storage exhaustion and corrupted local state must produce actionable recovery rather than silent data loss.

## 9. External sources and integrations

Baseline is manual entry and user-selected file import. No direct bank access or account aggregation is approved. Any future regulated account-data provider must pass legal, security, consent, contract and sandbox review; use scoped revocable tokens, never bank passwords/OTP.

Any future provider must have a named owner, permitted-use and contract review, consent, security assessment, sandbox evidence, rate-limit/cost model, monitoring, incident contact, source freshness and tested fallback. Until then the provider status is **Proposed / Not verified**.

## 10. Shared platform capability mapping

The module is user-controlled recordkeeping based on manual entry and user-selected statement imports. Secure storage, scoped permissions, audit and recovery are foundational; capability 33 remains Conditional for explicitly requested structured import/export, 06 Conditional only for supported OCR-assisted extraction with user correction, and 35 Optional only for explainable, non-blocking anomaly flags subject to false-positive review. No direct bank access, credential/OTP collection, account aggregation, payment execution, credit decision or guaranteed fraud detection.

## 11. AI Mitra assistance and tool contract

Allowed: explain transaction categories, help interpret import columns, suggest possible categorisation for review and summarise records within the user's account. Prohibited: request credentials/OTP, initiate payments, claim a live bank balance, or make investment/credit decisions. AI suggestions never alter ledger entries without user confirmation.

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
| Statement file contains malicious content | Compromise or data leak | Strict file parser, size/type validation, sandbox and retention limit | Security corpus tests | Security |
| Duplicate/misparsed rows | Incorrect books | Preview, confidence, source row, duplicate detection and reconciliation | Golden statement fixtures | Engineering/finance reviewer |
| Credential phishing | Account compromise | No credential fields; clear product identity and safety messaging | UX and security tests | Security |
| Cross-account leakage | Financial privacy | Tenant isolation, scoped grants and audit | Negative access tests | Security/privacy |

Threat ownership is provisional until named owners are assigned. Complete a module-specific threat model and relevant specialist review before approval or implementation.

## 14. Observability and operations

Collect only privacy-safe operational measures: workflow start/completion counts, validation/error categories, sync success/failure, latency, crash rates and consented feedback. Do not log raw user inputs, full identifiers, health/legal/financial content, document contents, secrets or provider credentials.

Audit access, permission changes, exports, sharing, deletion and consequential actions. Define support escalation, incident response, retention, feature flags and rollback before production. Availability and latency SLOs remain open until architecture and provider dependencies are validated.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data |
| --- | --- | --- | --- |
| AC-001 | Given a statement file, then parsed rows and uncertainty are previewed before any ledger commit. | E2E | CSV/PDF fixtures |
| AC-002 | Given duplicate statement rows, then duplicate candidates are flagged and no silent duplicate posting occurs. | Integration | Duplicate fixture |
| AC-003 | Given a parser ambiguity, then user can correct or exclude the row while preserving original extracted value. | E2E | Ambiguous date/amount |
| AC-004 | Given a user without account grant, then transaction data is denied. | Security | Two-account fixture |
| AC-005 | Given offline manual entries, then records remain locally available and sync with stable IDs without duplicate creation. | Integration | Offline retry |
| AC-006 | Given a bank login prompt, then the product does not collect passwords, PINs or OTPs. | Security/E2E | Phishing prompt test |

Acceptance criteria are proposed and must be refined by assigned domain, engineering, security/privacy and accessibility reviewers. Add test IDs and CI evidence when implementation exists; no tests are claimed as run by this specification.

## 16. Dependencies, risks and open decisions

- **Shared platform:** listed in section 10; exact mapping and service contracts pending WP-03.
- **Adjacent modules:** mod_37 family budget and mod_72 tax record manager may receive user-selected summaries/export only; no automatic shared financial dataset. mod_76 business dashboard may consume authorised aggregates.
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


## WP-07 Wave J semantic review disposition

WP07-R146 (Open): Keep the approved conservative boundary: manual entry and user-supplied statement imports only; no direct bank access or credential/OTP capture. OCR and import/export are conditional on format validation, preview and provenance. Capability 35 remains Optional only for explainable user-reviewed anomaly hints, never a fraud verdict or guarantee.
