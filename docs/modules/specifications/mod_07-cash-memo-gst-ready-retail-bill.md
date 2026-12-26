# Cash Memo / GST-Ready Retail Bill — Detailed Module Specification

## Document control

| Field | Value |
|---|---|
| Module ID | mod_07 |
| Exact catalogue name | Cash Memo / GST-Ready Retail Bill |
| Specification version | 0.2 |
| Status | Draft — first-pass WP-07 R3 High semantic review complete; independent tax/accounting/security/privacy review pending |
| Product/domain owner | Unassigned |
| Engineering owner | Unassigned |
| Reviewers | Pending: Indian tax/accounting, security/privacy, QA |
| Last updated | 2026-12-26 |
| Risk tier | R3 — High (provisional) |
| Release tier | Open |
| Source catalogue | docs/modules/01-master-service-module-catalogue.md |

## 1. Purpose and outcomes

Create itemised cash memos and configurable retail bills for small merchants, with deterministic calculations, transparent tax assumptions and an explicit distinction between a basic cash memo and a legally compliant GST tax invoice.

Intended users: retailers, sole proprietors and authorised staff. Outcomes: accurate totals, traceable corrections, usable offline billing and fewer misleading tax claims.

## 2. Scope and exclusions

### In scope
- Business profile and invoice numbering configuration.
- Item, quantity, unit, price, discount and tax-line entry.
- Cash memo and configurable invoice layouts.
- Decimal-safe calculations, rounding and preview.
- Issued-document correction/void trail, export and local history.

### Explicitly out of scope
- GST registration determination, tax/legal advice or guarantee of compliance.
- GST returns, e-invoice, e-way bill or statutory filing unless separately approved and integrated.
- Inventing GSTIN, HSN/SAC, tax rates, buyer details or registration status.
- Silently editing an issued invoice or deleting statutory records contrary to retention law.

### Boundaries with adjacent modules
Inventory/CRM may supply item/customer references with permission. Billing owns invoice snapshots and totals; it does not own statutory filing or payment settlement.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
|---|---|---|---|---|---|
| MOD-07-FR-001 | Owner/admin | Configure profile | Business identity supplied | Store seller details and declared tax mode; no verification claim | Must |
| MOD-07-FR-002 | Staff | Add line item | Permission granted | Validate quantity, unit price, discount and tax category | Must |
| MOD-07-FR-003 | System | Calculate total | Valid line data and selected ruleset | Deterministic decimal arithmetic and documented rounding | Must |
| MOD-07-FR-004 | Owner | Select document type | Profile configured | Distinguish cash memo from tax invoice; show required-field warnings | Must |
| MOD-07-FR-005 | Owner | Issue/correct | Preview accepted | Freeze issued version; corrections create linked records | Must |
| MOD-07-FR-006 | Owner | Export | Issued/draft state known | Export exact preview and document status | Must |

## 4. User journeys and workflow state machine

Configure business → choose cash memo or tax-invoice layout → enter items → validate tax configuration → calculate → preview → confirm local issue → export/print → create linked credit/correction/void record when needed.

States: draft, calculated, validation warning, locally issued, exported, correction pending, corrected/voided. Local issue is not statutory filing or tax-authority acceptance. Issued records are immutable; correction history is append-only.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
|---|---|---|---|---|---|
| Seller profile | Required | Business fields | User-entered; verification state explicit | Business-sensitive | Owner |
| GST registration status | Conditional | Declared enum + GSTIN if applicable | Format check only; no verification claim | Sensitive business data | Owner |
| Item description | Yes | Text | Length and safe rendering | Commercial | User/catalogue |
| Quantity/unit | Yes | Decimal + unit | Positive, precision limits | Commercial | User |
| Unit price/discount | Yes | Decimal currency | Non-negative; discount bounded | Financial | User |
| Tax category/rate | Conditional | Configured rule | Source, effective date and jurisdiction required | Tax/commercial | Reviewed config/user |
| Buyer data | Conditional | Minimal fields | Required only for selected document type | Personal/business | User |
| Rounding mode | System/config | Explicit rule | Versioned and testable | Financial | Approved config |

Outputs include subtotal, discounts, taxable value, tax breakdown and total with calculation version. Clearly state if document is a basic cash memo or a configured draft not validated as a compliant tax invoice.

## 6. Data classification, ownership and lifecycle

| Data entity | Data subject/owner | Classification | Purpose | Local/server | Retention | Deletion/export |
|---|---|---|---|---|---|---|
| Business profile | Merchant | Confidential business data | Seller details | Local/server | Legal/business policy | Export/update |
| Draft bill | Merchant | Commercial/financial | Prepare sale document | Local/server | User policy | Delete draft |
| Issued bill | Merchant/buyer | Financial and possibly personal | Transaction evidence | Local/server | Applicable statutory retention | Export; deletion restricted by law |
| Tax ruleset | Platform/source | Compliance reference | Calculation | Versioned cache/server | Effective-date history | Supersede, not overwrite |

Minimise buyer personal data. Encrypt records, segregate staff access, audit issue/correction/export and define backup retention. Tax-rate/ruleset changes must not silently recalculate historical bills.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Business owner | All business bills | Yes | Drafts/profile | Yes | Configure and manage |
| Billing staff | Assigned bills | Drafts | Drafts only | As granted | No admin |
| Accountant | Explicit business scope | Optional | Review annotations | Export if granted | No deletion by default |
| Buyer | Only bill shared with them | No | No | Own received copy | No |
| Support/admin | Metadata only by default | No | No | No | Audited break-glass only |

Business role assignment must be explicit. Staff cannot change tax registration or ruleset without owner approval. Exporting buyer data requires legitimate business purpose and access controls.

## 8. Offline, sync and recovery contract

| Action | Offline class | Local data needed | Queue allowed? | Idempotency key | Conflict policy | User-visible state |
|---|---|---|---|---|---|---|
| Draft bill | Fully offline | Cached catalogue/profile | Yes | Bill UUID | Preserve versions | Local/sync pending |
| Calculate | Fully offline | Versioned ruleset | Local only | Calculation version | Recalculate only on explicit selection | Calculated with ruleset date |
| Issue local memo | Offline-capable | Unique local sequence allocation | Local issuance allowed only with collision-safe ID | Issue UUID | Server reconcile without renumbering silently | Locally issued/sync pending |
| Tax rule refresh | Online required | Ruleset metadata | No silent replacement | Ruleset version | Preserve historical version | Current/stale |
| Export | Offline-capable | Bill snapshot | Local | Export UUID | No overwrite without confirmation | Exported |
| Correction/void | Offline draft; final sequence policy pending | Original bill | Queue with linked ID | Correction UUID | Append-only | Pending/confirmed locally |

Offline sequence design must prevent duplicate invoice numbers across devices; if safe allocation cannot be guaranteed, restrict offline issuance and allow draft-only mode. No statutory submission on reconnect.

## 9. External sources and integrations

| Provider/source | Purpose | Jurisdiction | Authorisation/eligibility | Consent | Data exchanged | Failure/fallback |
|---|---|---|---|---|---|---|
| Tax/GST rule source | Rates and invoice requirements | India; effective-date and state/context dependent | Expert verification required | No personal data | Public rules metadata | Manual configuration; mark unverified |
| GST portal/e-invoice | Future statutory integration | India | No eligibility/provider approval | Explicit business consent | Statutory data | Excluded; user uses official channel |
| PDF/print | Document output | Platform | Local capability | User initiates | Bill content | Printable HTML/text |

No tax portal integration is approved. Tax rules require authoritative citations, effective dates and Indian tax/accounting review. Format compatibility alone does not establish legal compliance.

## 10. Shared platform capability dependencies — WP-07 first-pass review

**Proposed Required (R):** 02, 03, 05, 10, 16, 17, 18, 34, 36, 37

**Proposed Optional (O):** 01, 04, 07, 13, 19, 29, 31, 32

**Proposed Conditional (C):** None

**Proposed Not applicable (N):** 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38

Rationale: Billing owns invoice snapshots, deterministic tax arithmetic and local issue/export, not payment settlement or statutory filing. Capabilities 11/26 are N because payment settlement is explicitly excluded; 27 is N because no notification workflow is specified; 33 is N because invoice document export is not structured transaction import/export; 35 is N because validation/audit is not advanced fraud detection. Platform-wide privacy, accessibility, audit, offline and recovery controls remain shared platform responsibilities; this mapping does not make the module an owner of those services. All classifications remain proposals pending product/domain, architecture and specialist approval.
## 11. AI Mitra assistance and tool contract

AI Mitra may explain fields, assist data entry and summarise calculation breakdowns from the deterministic engine. It must not invent rates, tax classifications, GSTIN or legal compliance. It cannot alter issued bills or submit statutory returns. Any draft mutation requires user review; issue/correction/export requires explicit confirmation and permission. AI must never perform arithmetic as an unverified free-form substitute for the calculation engine.

## 12. UX, accessibility and localisation

Screens: business setup, document type, item editor, tax assumptions, calculation breakdown, preview, issue confirmation, history and correction. Display currency, decimal precision, rounding and tax-source date. Bengali, Banglish, Hindi, Hinglish and English must preserve legal/tax terms accurately. Keyboard, screen reader, large text, contrast and receipt-print readability are required.

## 13. Safety, abuse cases and threat controls

| Threat/abuse case | Impact | Preventive control | Detection/response | Residual risk owner |
|---|---|---|---|---|
| False GST compliance claim | Tax/legal exposure | Explicit document classification and review gate | Audit configuration/content | Unassigned tax owner |
| Wrong rate/rounding | Financial loss | Versioned ruleset and golden vectors | Reconciliation tests | Unassigned engineering owner |
| Invoice tampering | Fraud/dispute | Immutable issued snapshot and linked correction | Audit trail | Unassigned security owner |
| Staff misuse/customer data exposure | Privacy/financial harm | RBAC, minimisation, export audit | Access anomaly review | Unassigned business owner |
| Duplicate offline numbering | Invalid/conflicting records | Collision-safe sequence strategy | Sync conflict alert | Unassigned engineering owner |

## 14. Observability and operations

Monitor calculation errors, reconciliation mismatches, offline sequence conflicts, export failures and ruleset freshness. Never log full buyer details or invoice free text. Audit tax configuration changes, issue, correction, void and export. Define ruleset rollback and incident process for incorrect calculations.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data | Evidence |
|---|---|---|---|---|
| MOD-07-AC-001 | Golden input vectors → calculate → exact expected totals/rounding | Unit/property | Reviewed decimal vectors | Pending |
| MOD-07-AC-002 | Unregistered/unknown seller status → invoice preview → no GST registration claim | E2E | Synthetic profile | Pending |
| MOD-07-AC-003 | Issued bill edited → system requires linked correction; original unchanged | Integration | Synthetic bills | Pending |
| MOD-07-AC-004 | Offline multi-device issue → duplicate number prevented or issue blocked | Sync | Concurrent fixtures | Pending |
| MOD-07-AC-005 | Stale tax ruleset → user sees warning and cannot claim current validation | E2E | Versioned fixtures | Pending |
| MOD-07-AC-006 | Role without export permission → export denied and audited | Security | Test roles | Pending |
| MOD-07-AC-007 | Five-language/accessibility and print layout tests pass | Manual/E2E | Localised fixtures | Pending |

## 16. Dependencies, risks and open decisions

Open: Indian tax/accounting review, invoice-mode rules, HSN/SAC handling, tax rate provenance/effective dates, statutory retention, offline invoice-number strategy, decimal precision/rounding, capability mapping, API schema and release tier. No tax compliance claim until a qualified reviewer approves a defined jurisdictional ruleset.

## 17. Release recommendation and readiness

Proposed release tier: Open. A basic cash memo and deterministic local calculator may be evaluated separately from GST-ready tax-invoice claims. Tax invoice mode remains gated on Indian tax specialist review, current source evidence and full golden-vector tests. Feature flags must allow disabling tax mode without losing user-owned records.

### Definition of Ready check
- [ ] Purpose, users, scope and exclusions agreed.
- [ ] Product/domain owner assigned.
- [ ] Data, permissions, consent and risk tier assessed.
- [ ] External dependencies and unverified assumptions identified.
- [ ] Shared capability and adjacent-module boundaries mapped.
- [ ] Offline action expectations recorded.
- [ ] UX and language requirements identified.
- [ ] Acceptance criteria are testable.

### Definition of Done for the specification
- [ ] All applicable sections completed or marked N/A with rationale.
- [ ] Product/domain, engineering, security/privacy and relevant specialist reviews recorded.
- [ ] Requirements trace to UX, data/API contracts and tests.
- [ ] Risks, decisions, dependencies and owners recorded.
- [ ] Open issues have owners and target resolution gates.
- [ ] Specification version and approval evidence recorded.

Specification completion is not code completion, test passage or release approval.
