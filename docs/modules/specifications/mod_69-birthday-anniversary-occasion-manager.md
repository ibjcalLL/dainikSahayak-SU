# Birthday, Anniversary & Occasion Manager — Detailed Module Specification

- Module ID: mod_69
- Exact catalogue name: Birthday, Anniversary & Occasion Manager
- Specification version: 0.1
- Status: Draft — WP-05 Batch 09; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Specialist reviewers: Pending assignment
- Risk tier: R2 — Elevated (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and outcomes

**Domain:** Private occasion dates and reminder organisation.

Help users record occasions, choose reminder timing and prepare optional greetings while respecting contact privacy and cultural preferences.

The module is a user-controlled planning or recordkeeping assistant. It does not replace official providers, qualified professionals, statutory records or the user's own verification.

## 2. Scope and exclusions

### In scope
Occasion label, date, calendar system, relationship label optional, reminder schedule, language and optional greeting preferences.

### Explicitly out of scope
Inferring sensitive relationships or beliefs, sending messages without review, scraping contacts or guaranteed delivery.

## 3. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-001 | Explain purpose, scope, data use and limitations before the user enters records. | Must |
| FR-002 | Validate dates, amounts, units, currency, jurisdiction and account/business ownership where applicable. | Must |
| FR-003 | Preserve original inputs and an attributable correction history for material changes. | Must |
| FR-004 | Distinguish user-entered, imported, calculated, externally sourced and provider-confirmed data. | Must |
| FR-005 | Require explicit confirmation before export, sharing, messaging, purchase commitment or other consequential action. | Must |
| FR-006 | Help users record occasions, choose reminder timing and prepare optional greetings while respecting contact privacy and cultural preferences. | Must |
| FR-007 | Occasion label, date, calendar system, relationship label optional, reminder schedule, language and optional greeting preferences. | Must |

## 4. User journey and workflow states

1. User selects a planning or recordkeeping task and reviews the privacy notice and module limits.
2. User supplies minimum required inputs or selects a file/source for import.
3. Module validates formats, ownership, units, dates, jurisdiction and permissions as relevant.
4. The system calculates, organises or retrieves information with source/assumption labels.
5. User reviews, corrects and confirms the record, plan or report.
6. User chooses whether to save, export, share or proceed to an external provider.

Core record states: Draft → Validation required → Saved locally → Waiting to sync → Synced → Reconciled/Archived/Deleted as applicable. External states: Not checked → Requested → Provider pending → Provider-confirmed/Failed/Unknown. A timeout or local save is never a provider confirmation.

## 5. Inputs, validation and outputs

**Candidate inputs:** Occasion label, date, calendar system, relationship label optional, reminder schedule, language and optional greeting preferences.

Validate numeric precision, currency, date/time zones, units, tax year/jurisdiction, file size/type, duplicate records and account ownership. Preserve original source files or user-entered values according to retention policy. Outputs may include itineraries, reminder schedules, progress summaries, occasion drafts, repayment schedules, transaction reports, tax preparation summaries, stock reports or supplier records. Show assumptions, freshness, provenance and limitations.

## 6. Data classification and lifecycle

| Data class | Examples | Controls |
|---|---|---|
| User records | Occasion label, date, calendar system, relationship label optional, reminder schedule, language and optional greeting preferences. | Purpose limitation, correction, export and deletion |
| Sensitive data | Names, dates of birth, relationships and contact details; minimise collection, private defaults, contact import opt-in and scoped family sharing. | Encryption, masking, least privilege, consent and bounded retention |
| Imported files | Statements, receipts, contracts, tickets or quotations where applicable | Malware-safe parsing, isolated processing, secure temporary cleanup and source preservation |
| Derived data | Calculations, forecasts, categories, itinerary estimates and summaries | Formula/assumption visibility, provenance and correction trail |
| Operational | Opaque IDs, status, timestamps, sync metadata | No raw sensitive content, credentials or full payment references in logs |

Retention, legal basis, data residency, backup expiry and deletion propagation require privacy/legal review. No model-training reuse by default. Account or business sharing is not inherited automatically by family or staff members.

## 7. Roles, permissions and consent

The owner controls access. Business roles such as owner, manager, accountant or staff must be explicitly assigned and scoped; personal/family membership does not imply access to financial records. Imported statements and documents require explicit file selection and processing consent. Sharing, export, contact import, messaging and external account connections require separate, revocable consent. Sensitive actions are audited and re-authorised where appropriate.

## 8. Offline, sync and recovery

**Offline classification:** Saved dates and reminders work offline; notification delivery depends on device settings and provider availability.

Use opaque IDs, versioned mutations, idempotency keys and account-scoped queues. Conflicting financial or inventory changes must be visible and resolved without silent overwrite. Preserve import provenance and original files where retention is approved. Account switching/logout isolates pending data. Show cached route/source age and notification delays. No offline calculation or draft implies a ticket, payment, purchase or external booking has succeeded.

## 9. External sources and integrations

**Dependencies:** Calendar, reminders, family permissions, localisation, secure storage, AI Mitra and optional messaging adapter; messaging providers unapproved.

No map, booking, bank-data, tax authority, accounting, messaging, POS, supplier or payment provider is approved. Each integration requires legal/permitted-use review, explicit consent, security assessment, sandbox evidence, data minimisation, source freshness, rate/cost limits, monitoring, incident contact and fallback. Financial data adapters must be authorised for the relevant jurisdiction and user consent. Do not store third-party credentials.

## 10. Shared platform capabilities

Candidate dependencies include multilingual UI, AI Mitra, offline/sync, secure storage, role-based permissions, consent, notifications, source registry, location, document import/export, audit, backup/recovery, data deletion and fraud detection. Exact capability IDs and required/conditional status remain pending module-specific WP-03 reconciliation. Preserve existing pilot mappings for mod_71 pending formal review.

## 11. AI Mitra boundaries

AI Mitra may explain workflows, organise user-provided information, summarise records and help prepare draft plans. It must show uncertainty and assumptions, preserve source data and never bypass access controls. It must not recommend loans/investments, determine tax liability or legal debt rights, initiate bank transfers, submit tax returns, commit purchases, message contacts or book travel without exact-content/action review and explicit confirmation. It must not expose one account's data to another user.

## 12. UX, accessibility and localisation

Provide Android and responsive web workflows with clear totals, units, date ranges, source freshness, privacy controls and accessible charts/tables. Support Bengali, Banglish, Hindi, Hinglish and English with locale-aware number/date/currency formatting; never silently convert currency or measurement units. Offer readable summaries for low-literacy users and screen-reader labels for financial and itinerary data. Users can correct classifications and turn off reminders.

## 13. Safety and threat controls

**Module-specific safety focus:** Do not infer religion/caste or sensitive identity from dates/names; review greeting and recipient before sending; distinguish scheduled from delivered.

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

- **Primary risks:** Do not infer religion/caste or sensitive identity from dates/names; review greeting and recipient before sending; distinguish scheduled from delivered.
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
