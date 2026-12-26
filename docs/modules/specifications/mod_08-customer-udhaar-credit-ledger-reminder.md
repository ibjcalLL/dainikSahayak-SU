# Customer Udhaar (Credit) Ledger & Reminder — Detailed Module Specification

- Module ID: mod_08
- Exact catalogue name: Customer Udhaar (Credit) Ledger & Reminder
- Specification version: 0.1
- Status: Draft — first-pass WP-07 R3 High semantic review complete; independent accounting/consumer-rights/security/privacy review pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: docs/modules/01-master-service-module-catalogue.md
- Governance: docs/governance/08-module-specification-governance-and-risk-rubric.md

## 1. Purpose and outcomes

**Domain:** Small-business receivables recordkeeping.

Provide a simple user-managed ledger for customer credit, repayments, balances and respectful reminders.

Intended users are individuals, families or small organisations relevant to this module. Outcomes are accurate user-controlled preparation/recordkeeping, clear provenance, recoverable errors and an honest distinction between local work and external confirmation. No outcome should depend on unapproved providers.

## 2. Scope and exclusions

### In scope
- Customer aliases/contact details; credit entries and repayments; balance calculation; corrections and audit history; reminder drafts and exports.

### Explicitly out of scope
- No credit scoring, debt collection threats, automatic messaging, lending, bank reconciliation or legal recovery determination.

### Adjacent-module boundaries
This module owns its domain records. Other modules receive only explicit references or user-authorised exports; family membership or AI Mitra context does not grant access by default.

## 3. Functional requirements

| Requirement | Behaviour | Priority |
|---|---|---|
| FR-001 — Record credit and repayment as separate immutable transactions with correction/reversal events. | Must |
| FR-002 — Calculate outstanding balance deterministically and show transaction history. | Must |
| FR-003 — Generate respectful reminder drafts; sending requires exact recipient/message confirmation. | Must |
| FR-004 — Restrict staff access by assigned role and record access/change metadata. | Must |

Priority is proposed and does not imply release approval.

## 4. User journey and workflow states

1. User opens the module and sees purpose, data use, limits and offline availability.
2. User enters or imports only necessary information; imported content remains untrusted until reviewed.
3. The module validates fields and identifies missing or uncertain information.
4. User reviews the complete preview before save, export, share or any external action.
5. The module displays accurate local, queued, synced or provider-confirmed state.
6. User can correct, export or delete records subject to disclosed retention rules.

States: New → Editing → Validation required → Review → Saved locally → Waiting to sync → Synced. If an external action is later approved, add Awaiting user confirmation → Provider pending → Provider confirmed / Failed / Unknown. A local draft is never represented as an official submission or completed transaction.

## 5. Inputs, validation and outputs

**Candidate inputs:** Customer display name or alias, optional contact, transaction date, amount, currency, note, repayment allocation and consent/preferences for reminders.

Validate type, length, range, date/time, currency and cross-field consistency. Preserve original user input where appropriate; never silently invent or normalise legally/financially meaningful values. Outputs are on-screen records, user-requested exports and user-reviewed drafts. Every export states generation date, scope, provenance and draft/estimate status where applicable.

## 6. Data classification, ownership and lifecycle

| Data class | Examples | Controls |
|---|---|---|
| Personal | Names, contact details, user profile | Data minimisation, purpose limitation, export/correction/deletion |
| Domain-sensitive | Customer display name or alias, optional contact, transaction date, amount, currency, note, repayment allocation and consent/preferences for reminders. | Encryption at rest/in transit, least privilege, no raw content in analytics |
| Operational | IDs, timestamps, sync state, error codes | Minimise; avoid sensitive payloads and secrets in logs |

Exact retention periods, legal basis, backup expiry and data residency require privacy/legal review. No cross-border processing is presumed approved. User data is not used for model training by default.

## 7. Roles, permissions and consent

Owner can access own records. Delegated members and staff receive only explicitly granted scopes and actions. Family relationship, organisation membership or support status does not grant content access. Re-check authorisation on every read/write/export. Sensitive exports, sharing and deletion require confirmation and, where appropriate, re-authentication. Support access is restricted to operational metadata unless a separately approved audited break-glass process exists.

## 8. Offline, sync and recovery

**Offline classification:** Ledger entries and balance calculations work offline; sync uses idempotent operations and explicit conflict handling; outgoing reminders require online user confirmation.

Use stable record IDs, versioned mutations, idempotency keys and account/device-scoped queues. Advance sync cursors only after durable local persistence. Conflicts must be visible and recoverable; no silent overwrite or automatic merge of consequential records. Account switching/logout must isolate pending operations. Storage exhaustion, revoked permission, expired session and schema migration failures require actionable recovery.

## 9. External sources and integrations

**Dependencies:** Local secure storage, role-based business/family access, audit, notifications and export; messaging provider unapproved.

Provider and source status is Unidentified / Not approved unless separately evidenced in the provider register. Any future integration requires named ownership, permitted-use/legal review, consent, security assessment, sandbox evidence, cost/rate limits, monitoring, incident contact, freshness metadata and tested fallback. No external transaction or status is claimed without provider confirmation.

## 10. Shared platform capability dependencies — WP-07 first-pass review

**Proposed Required (R):** 02, 03, 05, 10, 16, 17, 18, 34, 36, 37

**Proposed Optional (O):** 01, 04, 07, 09, 13, 19, 29, 31, 32

**Proposed Conditional (C):** 27

**Proposed Not applicable (N):** 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 33, 35, 38

Rationale: Capability 27 remains conditional for user-confirmed remote reminder delivery with exact recipient/content preview. Capability 33 is N because ledger statement/document export is not structured data exchange. Capability 35 is N: duplicate/unusual-entry review is a local ledger validation control, not a fraud-scoring engine; credit scoring and debt collection are expressly excluded. Platform-wide privacy, accessibility, audit, offline and recovery controls remain shared platform responsibilities; this mapping does not make the module an owner of those services. All classifications remain proposals pending product/domain, architecture and specialist approval.
## 11. AI Mitra assistance and tool boundaries

AI Mitra may explain the workflow, help navigate, translate user-provided text and prepare a draft from explicit user instructions. It must not invent facts, access hidden records, bypass permissions, make professional determinations or claim provider success. Any write action must use the module's authenticated service and permission checks. Consequential actions require exact-payload preview and explicit user confirmation. Offline assistance is limited to deterministic local help where available.

## 12. UX, accessibility and localisation

Provide equivalent Android and responsive web workflows, keyboard and screen-reader operation, visible labels, field-level errors, scalable text, high contrast and non-colour-only status. Bengali, Banglish, Hindi, Hinglish and English require reviewed terminology and task-based testing. Preserve canonical numeric, date, currency and legal identifiers across language presentation. Support low-bandwidth and low-literacy guidance without hiding important warnings.

## 13. Safety, abuse cases and threat controls

| Risk | Impact | Required control |
|---|---|---|
| Incorrect balances, unauthorised staff access, harassment, customer privacy exposure and duplicate repayment entries. | User harm, financial/legal/privacy impact | Least privilege, source provenance, explicit confirmation, safe defaults, audit and specialist review |
| Incorrect or stale domain rules | Misleading result | Versioned rules, effective dates, independent test vectors and visible uncertainty |
| AI fabrication or permission bypass | Unauthorised or false action | Tool allowlist, server-side authorisation, exact-payload confirmation and red-team tests |
| Cross-account leakage or unsafe sync | Privacy breach/data loss | Account-scoped queues, encryption, isolation and conflict tests |

## 14. Observability and operations

Collect privacy-safe operational metrics only: workflow completion, validation categories, error rates, sync outcomes, latency and consented feedback. Do not log raw personal/domain content, document contents, credentials or full identifiers. Audit access, permission changes, exports, sharing, deletion and consequential actions. Assign incident owner, retention, support escalation, feature flags and rollback before production.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level |
|---|---|---|
| AC-001 — Balance equals posted credit less posted repayments under documented allocation rules. | Unit / integration / E2E as appropriate |
| AC-002 — Duplicate sync delivery cannot duplicate a transaction. | Unit / integration / E2E as appropriate |
| AC-003 — No reminder is sent without user review of exact content and recipient. | Unit / integration / E2E as appropriate |
| AC-004 — A staff member cannot view another customer's records without an explicit grant. | Unit / integration / E2E as appropriate |

Test fixtures must be synthetic. Add test IDs, expected outputs, boundary cases, language variants and evidence links before implementation. No tests are claimed as executed.

## 16. Dependencies, risks and open decisions

- **Primary risks:** Incorrect balances, unauthorised staff access, harassment, customer privacy exposure and duplicate repayment entries.
- **Offline and provider constraints:** Ledger entries and balance calculations work offline; sync uses idempotent operations and explicit conflict handling; outgoing reminders require online user confirmation.
- **Open decisions:** named owners/reviewers; final risk tier; exact data schema/API; retention/legal basis; capability IDs/contracts; localisation review; test vectors; operational SLOs; release tier.
- **Blockers:** specialist domain review, security/privacy review, WP-03 capability reconciliation and assignment of accountable owners.
- **Risk acceptance:** none recorded.

## 17. Release recommendation and readiness

**Release recommendation:** Open. This draft does not select Stable Release, Advanced or Supreme Ultra placement and is not implementation approval.

Required before approval: assign owners; validate domain and jurisdiction assumptions; complete privacy/security and specialist review; approve data/API and capability mappings; review UX/languages; approve acceptance criteria and residual risks.

### Definition of Ready
- [ ] Product/domain and engineering owners assigned.
- [ ] Specialist reviewer and provisional risk tier confirmed.
- [ ] Data classification, permissions and retention reviewed.
- [ ] API, capability and adjacent-module contracts mapped.
- [ ] Offline and recovery behaviour reviewed.
- [ ] UX, accessibility and language acceptance criteria approved.
- [ ] Synthetic test vectors and evidence plan approved.

### Definition of Done for this draft
- [x] Module-specific purpose, scope and exclusions recorded.
- [x] Functional requirements and acceptance criteria drafted.
- [x] Data, permission, offline, AI Mitra and risk boundaries recorded.
- [ ] Formal domain, security/privacy and accessibility reviews complete.
- [ ] WP-03 capability mapping and API/data contracts approved.
- [ ] Implementation, tests and release evidence linked.

**Current disposition:** Draft for review; not approved, implemented, tested or released.
