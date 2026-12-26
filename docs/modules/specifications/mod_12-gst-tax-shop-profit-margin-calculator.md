# GST Tax & Shop Profit Margin Calculator — Detailed Module Specification

- Module ID: mod_12
- Exact catalogue name: GST Tax & Shop Profit Margin Calculator
- Specification version: 0.1
- Status: Draft — first-pass WP-07 R3 High Wave C semantic review complete; independent tax/accounting/security/privacy approval pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and outcomes

**Domain:** Small-business tax and margin arithmetic.

Calculate user-entered tax-inclusive/exclusive prices, tax components and gross/net margin scenarios with explicit assumptions; distinguish arithmetic assistance from tax filing or professional compliance.

The module supports user-controlled preparation, calculation or recordkeeping. It must explain limitations, provenance, uncertainty and what remains an external or professional process.

## 2. Scope and exclusions

### In scope
Tax arithmetic, configurable product/service lines, discounts, input/output tax scenarios, margin and markup distinction, itemised reports.

### Explicitly out of scope
Tax filing, GST registration determination, legal/tax advice, statutory classification or rate determination without authoritative dated sources, return submission, payment or compliance guarantee.

No external provider is assumed approved. This module cannot inherit permissions from another module or from AI Mitra.

## 3. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-001 | Provide a guided workflow with purpose, limitations and source status visible. | Must |
| FR-002 | Validate required fields and identify missing, inconsistent or uncertain information without inventing values. | Must |
| FR-003 | Generate a user-editable calculation, checklist or draft with provenance and generation date. | Must |
| FR-004 | Track local draft, user-reported progress, sync state and provider-confirmed status as distinct states. | Must |

Module-specific requirements:
- Calculate user-entered tax-inclusive/exclusive prices, tax components and gross/net margin scenarios with explicit assumptions; distinguish arithmetic assistance from tax filing or professional compliance.
- Tax arithmetic, configurable product/service lines, discounts, input/output tax scenarios, margin and markup distinction, itemised reports.

## 4. User journey and states

1. User opens the module and sees purpose, data use, limitations and offline availability.
2. User selects the workflow and enters only necessary information.
3. The module validates values, units, jurisdiction and source freshness where relevant.
4. User reviews a complete preview before save, export, share or any external action.
5. The module labels saved locally, waiting to sync, synced, user-reported and provider-confirmed states distinctly.
6. User can correct, export or delete records subject to disclosed retention rules.

States: New → Editing → Validation required → Review → Saved locally → Waiting to sync → Synced. Any future external action must separately use Awaiting user confirmation → Provider pending → Provider confirmed / Failed / Unknown. A local draft never implies official submission.

## 5. Inputs, validation and outputs

**Candidate inputs:** Tax registration status only if user chooses; product/service description and user-selected classification; taxable value, rate, discount, purchase cost, selling price, place-of-supply inputs only when needed; currency and effective date.

Validation must cover type, length, units, ranges, dates, cross-field consistency and jurisdiction/source applicability. Never silently invent or normalise legally or financially meaningful values. Unknown values remain unknown. Outputs are on-screen results, user-requested exports and editable drafts, clearly labelled with generation date, source/effective date, assumptions and limitations.

## 6. Data classification and lifecycle

| Class | Examples | Controls |
|---|---|---|
| Personal | Names, contact, household/farm details | Minimise, purpose limitation, access/correction/export/deletion |
| Domain-sensitive | Tax registration status only if user chooses; product/service description and user-selected classification; taxable value, rate, discount, purchase cost, selling price, place-of-supply inputs only when needed; currency and effective date. | Encryption, least privilege, masked display, no raw content in analytics |
| Operational | IDs, timestamps, sync status, error codes | Minimise; never log secrets or full sensitive payloads |

Retention, legal basis, backup expiry, data residency and cross-border processing require privacy/legal review. User data is not used for model training by default.

## 7. Roles, permissions and consent

Owner accesses own records. Delegated family/business members receive only explicit scopes. Relationship or organisation membership is not permission. Re-check authorisation on every read, write, export and share. Sensitive exports and sharing require explicit confirmation and, where appropriate, re-authentication. Support access is restricted to operational metadata unless an audited break-glass process is separately approved.

## 8. Offline, sync and recovery

**Offline classification:** User-configured rates can calculate offline. Current GST rates, classifications, exemptions and jurisdictional rules require authoritative source, effective date and specialist validation; otherwise clearly label user-supplied assumptions.

Use stable IDs, versioned mutations, idempotency keys and account/device-scoped queues. Advance cursors only after durable local persistence. Conflicts must be visible and recoverable; no silent overwrite or automatic merge of consequential records. Account switching/logout must isolate pending operations. Storage exhaustion, revoked permission, expired session and schema migration failures require actionable recovery.

## 9. External sources and integrations

**Dependencies:** Versioned calculator; localisation; document export; privacy controls; optional user-managed product catalogue. No GST portal or tax-provider integration approved.

Source/provider status is Unidentified / Not approved unless separately evidenced in the provider register. External data must show provider, retrieval time, effective date, geography, units and stale/unavailable state. Any future integration requires permitted-use/legal review, consent, security assessment, sandbox evidence, rate/cost limits, monitoring, incident contact and tested fallback.

## 10. Shared platform capability dependencies — WP-07 first-pass review

**Proposed Required (R):** 02, 03, 05, 10, 16, 17, 18, 34, 36, 37

**Proposed Optional (O):** 01, 04, 07, 13, 19, 29, 31, 32

**Proposed Conditional (C):** None

**Proposed Not applicable (N):** 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38

Rationale: User-configured tax and margin arithmetic with itemised reports does not define structured data import/export; document/report export is covered by capability 05. No GST portal, filing or payment integration is approved. Platform-wide privacy, accessibility, audit, offline and recovery controls remain shared platform responsibilities; this mapping does not make the module an owner of those services. All classifications remain proposals pending product/domain, architecture and specialist approval.
## 11. AI Mitra boundaries

AI Mitra may explain the workflow, navigate, translate user-provided content and prepare drafts from explicit instructions. It must not invent facts, professional determinations, official requirements or provider outcomes; access hidden records; or bypass module permissions. Consequential write actions require authenticated module APIs, exact-payload preview and explicit user confirmation. Offline help is deterministic and local where available.

## 12. UX, accessibility and localisation

Provide equivalent Android and responsive web flows, keyboard and screen-reader operation, visible labels, field-level errors, scalable text, high contrast and status not conveyed by colour alone. Bengali, Banglish, Hindi, Hinglish and English require reviewed terminology and task-based testing. Preserve canonical numeric, date, currency and legal identifiers across language presentation. Support low-bandwidth and low-literacy guidance without hiding warnings.

## 13. Safety and threat controls

**Module-specific safety focus:** GST arithmetic must be transparent; no statutory conclusion from AI; no invented rates/classifications; clearly distinguish gross margin from markup.

| Threat | Required control |
|---|---|
| Incorrect or stale domain rule/source | Versioned rules, effective dates, source provenance and visible uncertainty |
| Sensitive data exposure | Data minimisation, encryption, least privilege and privacy-safe logs |
| AI fabrication or permission bypass | Tool allowlist, server-side authorisation, exact-payload confirmation and red-team tests |
| Sync duplication or overwrite | Idempotency, version checks, visible conflict resolution and recovery tests |

## 14. Observability and operations

Collect privacy-safe metrics only: workflow completion, validation categories, error rates, sync outcomes and latency. Do not log raw personal, financial, health, legal or official identifiers, document contents, secrets or credentials. Audit access, permission changes, exports, sharing, deletion and consequential actions. Incident owner, retention, support escalation, feature flags and rollback must be defined before production.

## 15. Acceptance criteria

| ID | Given / When / Then | Test level |
|---|---|---|
| AC-001 | The workflow never represents a draft, estimate or user-entered status as an official decision or completed transaction. | Unit / integration / E2E as applicable |
| AC-002 | All calculated outputs reconcile to independently reviewed synthetic test vectors and disclose units, assumptions and rounding. | Unit / integration / E2E as applicable |
| AC-003 | Sensitive fields are minimised, masked where appropriate and excluded from analytics and ordinary logs. | Unit / integration / E2E as applicable |
| AC-004 | Offline behaviour remains truthful; no provider verification or submission is claimed without provider evidence. | Unit / integration / E2E as applicable |

Synthetic fixtures only. Add independently reviewed domain test vectors, boundary cases, language variants and evidence links before implementation. No tests are claimed as executed.

## 16. Dependencies and open decisions

- **Primary risks:** GST arithmetic must be transparent; no statutory conclusion from AI; no invented rates/classifications; clearly distinguish gross margin from markup.
- **Shared capability mapping:** Pending module-specific WP-03 reconciliation.
- **Open decisions:** named owners/reviewers; final risk tier; exact data schema/API; retention/legal basis; source/provider approval; test vectors; UX review; release tier.
- **Blockers:** domain specialist review, security/privacy review, capability/API reconciliation and assigned accountable owners.
- **Risk acceptance:** none recorded.

## 17. Release recommendation and readiness

**Release recommendation:** Open. This draft does not select Stable Release, Advanced or Supreme Ultra placement and is not implementation approval.

### Definition of Ready
- [ ] Product/domain and engineering owners assigned.
- [ ] Specialist reviewer and risk tier confirmed.
- [ ] Data classification, permissions and retention reviewed.
- [ ] API, capability and adjacent-module contracts mapped.
- [ ] Offline and recovery behaviour reviewed.
- [ ] UX, accessibility and language acceptance criteria approved.
- [ ] Synthetic test vectors and evidence plan approved.

### Definition of Done for this draft
- [x] Purpose, scope and exclusions recorded.
- [x] Functional requirements and acceptance criteria drafted.
- [x] Data, permission, offline, AI Mitra and risk boundaries recorded.
- [ ] Formal domain, security/privacy and accessibility reviews complete.
- [ ] WP-03 capability mapping and API/data contracts approved.
- [ ] Implementation, tests and release evidence linked.

**Current disposition:** Draft for review; not approved, implemented, tested or released.
