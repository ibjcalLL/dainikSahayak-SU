# Bank KYC Update / Mobile Number Change — Detailed Module Specification

- Module ID: mod_02
- Exact catalogue name: Bank KYC Update / Mobile Number Change
- Exact catalogue name: Bank KYC Update / Mobile Number Change
- Specification version: 0.1
- Status: Draft — WP-05 Batch 02; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R4 — Critical (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Canonical catalogue: docs/modules/01-master-service-module-catalogue.md
- Governance: docs/governance/08-module-specification-governance-and-risk-rubric.md

## 1. Purpose and outcomes

**Domain:** Banking identity-maintenance assistance.

Help a user understand and prepare a bank KYC or registered-mobile-number update request while keeping identity verification and account changes inside the bank's authorised channels.

Intended users are individuals, families or small organisations relevant to this module. Outcomes are accurate user-controlled preparation/recordkeeping, clear provenance, recoverable errors and an honest distinction between local work and external confirmation. No outcome should depend on unapproved providers.

## 2. Scope and exclusions

### In scope
- Checklist generation; institution-specific document checklist only when sourced and dated; editable request draft; appointment/channel guidance; user-entered status tracking.

### Explicitly out of scope
- No collection or storage of passwords, PINs, OTPs, CVVs, full card data or biometric templates; no remote account access, identity verification, account changes or claims of bank submission.

### Adjacent-module boundaries
This module owns its domain records. Other modules receive only explicit references or user-authorised exports; family membership or AI Mitra context does not grant access by default.

## 3. Functional requirements

| Requirement | Behaviour | Priority |
|---|---|---|
| FR-001 — Select KYC or mobile-number update and receive a clearly labelled preparation checklist. | Must |
| FR-002 — Show institution-specific instructions only with source, effective date and verification status; otherwise provide generic guidance. | Must |
| FR-003 — Create and export an editable request draft without asserting bank acceptance. | Must |
| FR-004 — Track user-entered progress separately from provider-verified status. | Must |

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

**Candidate inputs:** Bank name and branch (optional); user-selected request type; masked customer reference only if needed; contact preference; checklist items and source date.

Validate type, length, range, date/time, currency and cross-field consistency. Preserve original user input where appropriate; never silently invent or normalise legally/financially meaningful values. Outputs are on-screen records, user-requested exports and user-reviewed drafts. Every export states generation date, scope, provenance and draft/estimate status where applicable.

## 6. Data classification, ownership and lifecycle

| Data class | Examples | Controls |
|---|---|---|
| Personal | Names, contact details, user profile | Data minimisation, purpose limitation, export/correction/deletion |
| Domain-sensitive | Bank name and branch (optional); user-selected request type; masked customer reference only if needed; contact preference; checklist items and source date. | Encryption at rest/in transit, least privilege, no raw content in analytics |
| Operational | IDs, timestamps, sync state, error codes | Minimise; avoid sensitive payloads and secrets in logs |

Exact retention periods, legal basis, backup expiry and data residency require privacy/legal review. No cross-border processing is presumed approved. User data is not used for model training by default.

## 7. Roles, permissions and consent

Owner can access own records. Delegated members and staff receive only explicitly granted scopes and actions. Family relationship, organisation membership or support status does not grant content access. Re-check authorisation on every read/write/export. Sensitive exports, sharing and deletion require confirmation and, where appropriate, re-authentication. Support access is restricted to operational metadata unless a separately approved audited break-glass process exists.

## 8. Offline, sync and recovery

**Offline classification:** Draft and checklist available offline; bank-specific requirements show source/date and stale warning; no verification or update offline.

Use stable record IDs, versioned mutations, idempotency keys and account/device-scoped queues. Advance sync cursors only after durable local persistence. Conflicts must be visible and recoverable; no silent overwrite or automatic merge of consequential records. Account switching/logout must isolate pending operations. Storage exhaustion, revoked permission, expired session and schema migration failures require actionable recovery.

## 9. External sources and integrations

**Dependencies:** Identity and consent controls; secure document handling only if later approved; notification/reminder capability; provider directory is unverified.

Provider and source status is Unidentified / Not approved unless separately evidenced in the provider register. Any future integration requires named ownership, permitted-use/legal review, consent, security assessment, sandbox evidence, cost/rate limits, monitoring, incident contact, freshness metadata and tested fallback. No external transaction or status is claimed without provider confirmation.

## 10. Shared platform capabilities and dependencies

Candidate capability areas: identity and access control; multilingual interface; offline/online operation; document generation/export where applicable; search/discovery; notifications where applicable; audit, privacy and data export/deletion; secure backup and recovery. Exact capability IDs, mandatory/conditional status and API contracts require module-specific WP-03 reconciliation. No new shared capability is created by this specification.

## 11. AI Mitra assistance and tool boundaries

AI Mitra may explain the workflow, help navigate, translate user-provided text and prepare a draft from explicit user instructions. It must not invent facts, access hidden records, bypass permissions, make professional determinations or claim provider success. Any write action must use the module's authenticated service and permission checks. Consequential actions require exact-payload preview and explicit user confirmation. Offline assistance is limited to deterministic local help where available.

## 12. UX, accessibility and localisation

Provide equivalent Android and responsive web workflows, keyboard and screen-reader operation, visible labels, field-level errors, scalable text, high contrast and non-colour-only status. Bengali, Banglish, Hindi, Hinglish and English require reviewed terminology and task-based testing. Preserve canonical numeric, date, currency and legal identifiers across language presentation. Support low-bandwidth and low-literacy guidance without hiding important warnings.

## 13. Safety, abuse cases and threat controls

| Risk | Impact | Required control |
|---|---|---|
| Phishing imitation, credential capture, outdated requirements, identity-document exposure and false completion claims. | User harm, financial/legal/privacy impact | Least privilege, source provenance, explicit confirmation, safe defaults, audit and specialist review |
| Incorrect or stale domain rules | Misleading result | Versioned rules, effective dates, independent test vectors and visible uncertainty |
| AI fabrication or permission bypass | Unauthorised or false action | Tool allowlist, server-side authorisation, exact-payload confirmation and red-team tests |
| Cross-account leakage or unsafe sync | Privacy breach/data loss | Account-scoped queues, encryption, isolation and conflict tests |

## 14. Observability and operations

Collect privacy-safe operational metrics only: workflow completion, validation categories, error rates, sync outcomes, latency and consented feedback. Do not log raw personal/domain content, document contents, credentials or full identifiers. Audit access, permission changes, exports, sharing, deletion and consequential actions. Assign incident owner, retention, support escalation, feature flags and rollback before production.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level |
|---|---|---|
| AC-001 — UI and AI Mitra reject requests to enter or transmit OTP, PIN, password, CVV or biometric data. | Unit / integration / E2E as appropriate |
| AC-002 — Unverified institution instructions are labelled unverified and never presented as current bank policy. | Unit / integration / E2E as appropriate |
| AC-003 — Draft/export is clearly distinguished from bank submission and completion. | Unit / integration / E2E as appropriate |
| AC-004 — Offline mode never claims identity verification or account update succeeded. | Unit / integration / E2E as appropriate |

Test fixtures must be synthetic. Add test IDs, expected outputs, boundary cases, language variants and evidence links before implementation. No tests are claimed as executed.

## 16. Dependencies, risks and open decisions

- **Primary risks:** Phishing imitation, credential capture, outdated requirements, identity-document exposure and false completion claims.
- **Offline and provider constraints:** Draft and checklist available offline; bank-specific requirements show source/date and stale warning; no verification or update offline.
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
