# Personal Loan & Debt Manager — Detailed Module Specification

- Module ID: mod_70
- Exact catalogue name: Personal Loan & Debt Manager
- Specification version: 0.1
- Status: Draft — WP-05 Batch 09; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Specialist reviewers: Pending assignment
- Risk tier: R4 — Critical (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and outcomes

**Domain:** Private tracking of personal loans, repayments and liabilities.

Allow users to record obligations, repayment schedules, interest assumptions and payment evidence, with transparent arithmetic and no lending or debt-collection decisions.

The module is a user-controlled planning or recordkeeping assistant. It does not replace official providers, qualified professionals, statutory records or the user's own verification.

## 2. Scope and exclusions

### In scope
User-entered principal, rate/type, dates, instalments, fees, lender/borrower label, payment records and optional supporting documents.

### Explicitly out of scope
Creditworthiness scoring, loan recommendation, legal debt enforcement advice, automatic payment, debt collection or guaranteed settlement/interest calculations without complete terms.

## 3. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-001 | Explain purpose, scope, data use and limitations before the user enters records. | Must |
| FR-002 | Validate dates, amounts, units, currency, jurisdiction and account/business ownership where applicable. | Must |
| FR-003 | Preserve original inputs and an attributable correction history for material changes. | Must |
| FR-004 | Distinguish user-entered, imported, calculated, externally sourced and provider-confirmed data. | Must |
| FR-005 | Require explicit confirmation before export, sharing, messaging, purchase commitment or other consequential action. | Must |
| FR-006 | Allow users to record obligations, repayment schedules, interest assumptions and payment evidence, with transparent arithmetic and no lending or debt-collection decisions. | Must |
| FR-007 | User-entered principal, rate/type, dates, instalments, fees, lender/borrower label, payment records and optional supporting documents. | Must |

## 4. User journey and workflow states

1. User selects a planning or recordkeeping task and reviews the privacy notice and module limits.
2. User supplies minimum required inputs or selects a file/source for import.
3. Module validates formats, ownership, units, dates, jurisdiction and permissions as relevant.
4. The system calculates, organises or retrieves information with source/assumption labels.
5. User reviews, corrects and confirms the record, plan or report.
6. User chooses whether to save, export, share or proceed to an external provider.

Core record states: Draft → Validation required → Saved locally → Waiting to sync → Synced → Reconciled/Archived/Deleted as applicable. External states: Not checked → Requested → Provider pending → Provider-confirmed/Failed/Unknown. A timeout or local save is never a provider confirmation.

## 5. Inputs, validation and outputs

**Candidate inputs:** User-entered principal, rate/type, dates, instalments, fees, lender/borrower label, payment records and optional supporting documents.

Validate numeric precision, currency, date/time zones, units, tax year/jurisdiction, file size/type, duplicate records and account ownership. Preserve original source files or user-entered values according to retention policy. Outputs may include itineraries, reminder schedules, progress summaries, occasion drafts, repayment schedules, transaction reports, tax preparation summaries, stock reports or supplier records. Show assumptions, freshness, provenance and limitations.

## 6. Data classification and lifecycle

| Data class | Examples | Controls |
|---|---|---|
| User records | User-entered principal, rate/type, dates, instalments, fees, lender/borrower label, payment records and optional supporting documents. | Purpose limitation, correction, export and deletion |
| Sensitive data | Highly sensitive financial obligations, counterparties, bank references and payment evidence; encryption, strict access, masking, explicit export/share consent and audit. | Encryption, masking, least privilege, consent and bounded retention |
| Imported files | Statements, receipts, contracts, tickets or quotations where applicable | Malware-safe parsing, isolated processing, secure temporary cleanup and source preservation |
| Derived data | Calculations, forecasts, categories, itinerary estimates and summaries | Formula/assumption visibility, provenance and correction trail |
| Operational | Opaque IDs, status, timestamps, sync metadata | No raw sensitive content, credentials or full payment references in logs |

Retention, legal basis, data residency, backup expiry and deletion propagation require privacy/legal review. No model-training reuse by default. Account or business sharing is not inherited automatically by family or staff members.

## 7. Roles, permissions and consent

The owner controls access. Business roles such as owner, manager, accountant or staff must be explicitly assigned and scoped; personal/family membership does not imply access to financial records. Imported statements and documents require explicit file selection and processing consent. Sharing, export, contact import, messaging and external account connections require separate, revocable consent. Sensitive actions are audited and re-authorised where appropriate.

## 8. Offline, sync and recovery

**Offline classification:** Local calculations and records work offline; bank/provider verification, current rates and payment status require authorised integrations or user evidence.

Use opaque IDs, versioned mutations, idempotency keys and account-scoped queues. Conflicting financial or inventory changes must be visible and resolved without silent overwrite. Preserve import provenance and original files where retention is approved. Account switching/logout isolates pending data. Show cached route/source age and notification delays. No offline calculation or draft implies a ticket, payment, purchase or external booking has succeeded.

## 9. External sources and integrations

**Dependencies:** Secure storage, financial calculator, permissions, audit, backup/restore, import/export and optional authorised financial-data adapters; providers unapproved.

No map, booking, bank-data, tax authority, accounting, messaging, POS, supplier or payment provider is approved. Each integration requires legal/permitted-use review, explicit consent, security assessment, sandbox evidence, data minimisation, source freshness, rate/cost limits, monitoring, incident contact and fallback. Financial data adapters must be authorised for the relevant jurisdiction and user consent. Do not store third-party credentials.

## 10. Shared platform capabilities

WP-07 Batch 07 records the following proposed mapping for user-controlled personal loan and debt records, calculations and reminders:

- **Required:** 02, 03, 09, 10, 16, 17, 18, 34, 36, 37.
- **Optional:** 01, 04, 07, 13, 19, 31, 32.
- **Conditional:** 27, 33.
- **Not applicable:** 05, 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 35, 38.

Capabilities 11 and 26 (UPI payment integration/gateway) are not applicable because automatic payment is explicitly excluded; 35 is not applicable because no fraud/risk-detection workflow is specified. Capability 27 is conditional on user-enabled reminder delivery; 33 is conditional on a defined, user-authorised import/export contract. No bank-data, payment, tax, accounting or other provider is approved. Preserve user-entered/imported/provider-confirmed provenance and never imply payment completion without attributable evidence.

## 11. AI Mitra boundaries

AI Mitra may explain workflows, organise user-provided information, summarise records and help prepare draft plans. It must show uncertainty and assumptions, preserve source data and never bypass access controls. It must not recommend loans/investments, determine tax liability or legal debt rights, initiate bank transfers, submit tax returns, commit purchases, message contacts or book travel without exact-content/action review and explicit confirmation. It must not expose one account's data to another user.

## 12. UX, accessibility and localisation

Provide Android and responsive web workflows with clear totals, units, date ranges, source freshness, privacy controls and accessible charts/tables. Support Bengali, Banglish, Hindi, Hinglish and English with locale-aware number/date/currency formatting; never silently convert currency or measurement units. Offer readable summaries for low-literacy users and screen-reader labels for financial and itinerary data. Users can correct classifications and turn off reminders.

## 13. Safety and threat controls

**Module-specific safety focus:** Show assumptions, formulas and rounding; distinguish user-entered from provider-confirmed payment; no credentials/OTP/PIN/CVV; no threatening collection messages or investment/credit recommendation.

| Threat | Control |
|---|---|
| Financial or personal data exposure | Encryption, masking, account isolation, scoped roles and audit |
| Misleading calculation or stale information | Transparent formulas, assumptions, dates, units and source labels |
| Import/parser manipulation or malformed files | Isolated parsing, size/type limits, malware scanning where available and review |
| Unauthorised external action | Exact action preview, explicit confirmation, idempotency and provider receipt |

## 14. Observability and operations

Use privacy-safe metrics for calculation errors, import failures, sync conflicts, source freshness, notification outcomes and provider failures. Do not log raw statements, tax documents, debt details, precise travel history, private notes, account credentials or full contact/payment details. Audit imports, exports, sharing, permission changes, financial corrections and external actions. Define support escalation, incident response, retention and rollback before production.

## 15. Acceptance criteria

| ID | Given / When / Then | Test level |
|---|---|---|
| AC-001 | Authorised users can create, inspect, correct and export permitted records; unauthorised access is denied. | Unit / integration / E2E as appropriate |
| AC-002 | Calculations or summaries expose inputs, assumptions, units, date range and rounding where applicable. | Unit / integration / E2E as appropriate |
| AC-003 | Imported or external data retain source and retrieval/import timestamp; parsing errors are reviewable. | Unit / integration / E2E as appropriate |
| AC-004 | Offline, sync conflict, duplicate retry, account switch and recovery behaviour are tested with synthetic data. | Unit / integration / E2E as appropriate |
| AC-005 | Sensitive data are encrypted, minimised and excluded from ordinary logs; no unsupported official or provider success is claimed. | Unit / integration / E2E as appropriate |

Use synthetic financial, travel and business records. Include locale/date/currency edge cases, malformed imports, duplicate transactions, concurrent inventory edits, offline conflicts, access-denial and provider-timeout tests. No tests are claimed as executed.

## 16. Dependencies and open decisions

- **Primary risks:** Show assumptions, formulas and rounding; distinguish user-entered from provider-confirmed payment; no credentials/OTP/PIN/CVV; no threatening collection messages or investment/credit recommendation.
- **Shared capability mapping:** Pending module-specific WP-03 reconciliation; mod_71 pilot mapping retained for review.
- **Open decisions:** owners/reviewers; final risk tier; jurisdiction/currency/unit support; schemas and calculation rules; data retention; provider eligibility; role model; import formats; UX/accessibility review; synthetic evidence; release placement.
- **Blockers:** domain and financial specialist review, privacy/security review, capability/API reconciliation, provider legal checks and accountable ownership.
- **Risk acceptance:** none recorded.

## 17. Release recommendation and readiness

**Release recommendation:** Open. This draft does not select Stable Release, Advanced or Supreme Ultra placement and is not implementation approval.

### Definition of Ready
- [ ] Product/domain and engineering owners assigned.
- [ ] Specialist reviewers and risk tier confirmed.
- [ ] Data classification, consent, retention and roles approved.
- [ ] Financial calculations, jurisdiction and source rules independently reviewed where relevant.
- [ ] Provider eligibility and data-processing terms approved.
- [ ] API and shared capability mappings approved.
- [ ] UX, accessibility, localisation and synthetic test plan approved.

### Definition of Done for this draft
- [x] Purpose, scope and exclusions recorded.
- [x] Functional requirements and acceptance criteria drafted.
- [x] Data, permissions, offline, AI Mitra and safety boundaries recorded.
- [ ] Formal domain, security/privacy and accessibility reviews complete.
- [ ] WP-03 capability mapping and API/data contracts approved.
- [ ] Implementation, tests and release evidence linked.

**Current disposition:** Draft for review; not approved, implemented, tested or released.
