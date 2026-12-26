# Cash Memo / GST-Ready Retail Bill — Detailed Module Specification

- Module ID: mod_07
- Exact catalogue name: Cash Memo / GST-Ready Retail Bill
- Specification version: 0.1
- Status: Draft — WP-05 Batch 01; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Shared capability mapping: Pending module-specific WP-03 reconciliation
- Last updated: 2026-12-26

## 1. Purpose and intended users

Create itemised sales bills and cash memos for small merchants, with transparent tax configuration and clear distinction between a basic cash memo and a legally compliant tax invoice.

**Intended users:** Small retailers, sole proprietors and authorised staff.

## 2. Primary user journey

Set business profile and tax mode; add line items, quantity, unit price, discount and tax category; calculate totals; validate required invoice fields against a reviewed jurisdiction/configuration profile; preview, issue locally, export and record correction/void history.

## 3. Functional requirements

FR-001 Profile: configure seller identity and invoice numbering without fabricating registration status. FR-002 Items: add/edit/remove lines with quantity and price validation. FR-003 Calculation: calculate subtotal, discount, tax and total using decimal-safe arithmetic and explicit rounding rules. FR-004 Tax mode: distinguish non-tax invoice, tax-inclusive and tax-exclusive modes; never infer GST registration. FR-005 Correction: issue a linked correction/void record; do not silently rewrite an issued bill.

## 4. Data model and classification

Business profile, invoice sequence, buyer fields only when required, line items, tax code/rate with source/effective date, rounding, totals, status, correction linkage and audit metadata. Financial/business data; minimise buyer personal data.

Data retention, export, deletion, backup and audit semantics must be aligned with the platform privacy/security policies before approval. Do not place secrets or sensitive content in telemetry.

## 5. API and integration boundary

Local invoice API/domain service; export adapter. GST filing/e-invoice/e-way bill integrations are excluded unless separately authorised and provider/legal validation completed.

Proposed API operations (names are logical, not frozen endpoints): create/update workspace; list/read workspace; validate or calculate; generate preview; export; delete/archive where applicable. Every operation must enforce authenticated ownership, schema validation, idempotency for retried mutations, safe errors and audit requirements. Final endpoint and event contracts require architecture/API review.

## 6. UX and screen states

Business setup, item editor, tax-mode selector, calculation breakdown, invoice preview, issue confirmation, invoice list, correction flow. Display tax assumptions and compliance caveat.

Every screen must include loading, empty, validation, permission-denied, offline, stale-data, retry and recoverable-error states where applicable. Bengali, Banglish, Hindi, Hinglish and English require terminology review; accessibility includes keyboard, screen-reader, text scaling and contrast checks.

## 7. Security, privacy and AI Mitra

Business owner/admin can configure; staff roles restricted. AI Mitra may explain fields but cannot invent tax rates or registration. Audit issued/corrected records.

Apply least privilege, explicit consent, data minimisation, secure storage/transport, account isolation, user-visible provenance and auditable state transitions. AI Mitra is an assistant interface, not an authority escalation path; it inherits the same module permissions and confirmation requirements.

## 8. Offline and sync behaviour

Drafting and calculations offline with cached reviewed tax profile; clearly mark stale configuration. Issuing a local memo may work offline; statutory submission/e-invoicing excluded.

Sync must use stable operation IDs, server-authoritative ownership/versioning, idempotent retries and visible conflict resolution. Never silently overwrite user data. Any offline limitation must be visible before the user relies on the action.

## 9. Acceptance criteria

Decimal/rounding test vectors pass; totals reconcile; tax mode and source/effective date visible; unregistered status never misrepresented; corrections preserve history; export matches preview.

Additional cross-cutting acceptance:
- All mutation paths enforce owner and role permissions.
- All external facts show source and freshness where relevant.
- All user-visible outcomes distinguish draft, locally saved, queued, provider-confirmed and completed states.
- Error, cancellation and retry paths do not create duplicate effects.
- Required accessibility and five-language test evidence is recorded.

## 10. Risks, exclusions and open decisions

Not tax advice; no automatic GST filing or legal compliance guarantee. Tax rules and invoice requirements need India/jurisdiction-specific expert validation before release.

Open decisions: named domain/security reviewers; exact jurisdiction/content sources; capability mapping; field-level retention; API schema; numerical performance budgets; target device/browser matrix; release classification. Risk tier is provisional and must be confirmed using the WP-02 rubric.

## 11. Review and approval record

| Review | Reviewer | Outcome | Evidence/date |
|---|---|---|---|
| Product/domain | Unassigned | Pending | — |
| Engineering/API | Unassigned | Pending | — |
| Security/privacy | Unassigned | Pending | — |
| UX/accessibility/localisation | Unassigned | Pending | — |
| QA | Unassigned | Pending | — |

Approval of this specification, if later granted, does not itself authorise implementation, external integration or release.
