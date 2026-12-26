# Land Unit Converter & Mutation Draft — Detailed Module Specification

- Module ID: mod_30
- Exact catalogue name: Land Unit Converter & Mutation Draft
- Specification version: 0.1
- Status: Draft — first-pass WP-07 R3 High Wave D semantic review complete; independent land/revenue-domain/legal/security/privacy approval pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Specialist reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and outcomes

**Domain:** Land measurement conversion and land-record correspondence preparation.

Convert user-selected land units using transparent, region-specific conversion factors and prepare a factual mutation-request draft/checklist.

The module is an assistance and preparation workflow. It does not replace an official authority, regulated provider, qualified professional or verified external transaction.

## 2. Scope and exclusions

### In scope
Numeric area, source and target units, location/context, factor provenance, parcel references entered by user, event/ownership details for a draft, supporting-document checklist.

### Explicitly out of scope
Survey, title search, ownership verification, cadastral boundary determination, mutation approval, legal opinion, revenue-record alteration or submission.

## 3. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-001 | Explain purpose, data use, assumptions, limitations and offline/online status before collecting data. | Must |
| FR-002 | Allow user correction, cancellation and deletion of entered data and drafts. | Must |
| FR-003 | Separate user-entered information, calculated estimates, cached reference content and verified provider responses. | Must |
| FR-004 | Show validation errors in plain language and preserve user input during recoverable failures. | Must |
| FR-005 | Require explicit confirmation before export, sharing or any future external action. | Must |
| FR-006 | Convert user-selected land units using transparent, region-specific conversion factors and prepare a factual mutation-request draft/checklist. | Must |
| FR-007 | Numeric area, source and target units, location/context, factor provenance, parcel references entered by user, event/ownership details for a draft, supporting-document checklist. | Must |

## 4. User journey and workflow states

1. User selects a task and sees the module's scope, limitations and data notice.
2. User selects applicable locality/context and enters minimum required facts.
3. The module validates inputs and identifies missing or inconsistent information.
4. Calculations, reference information or draft content are displayed with provenance and uncertainty.
5. User reviews, edits and confirms the result.
6. User chooses local save, export or explicitly authorised share; no external action is implied.

States: New → Editing → Validation required → Review → Saved locally → Waiting to sync → Synced. Where external status is supported in a future release, use Requested → Provider pending → Provider confirmed/failed only with an approved integration and attributable receipt. Manual status notes must be labelled user-reported.

## 5. Inputs, validation and outputs

**Candidate inputs:** Land parcel identifiers and ownership documents are sensitive; minimise identifiers, mask references, restrict access and distinguish user claims from verified records.

Validation must cover type, length, numeric bounds, units, dates, jurisdiction applicability, required/optional status and contradictory values. Preserve original user-entered values alongside any normalised representation. Do not silently convert or infer identifiers. Outputs may include editable drafts, checklists, calculations, comparison summaries or image exports as applicable, with generation timestamp and source/assumption labels.

## 6. Data classification and lifecycle

| Data class | Examples | Controls |
|---|---|---|
| Personal/business | Names, contact, address, institution/provider and account references | Purpose limitation, minimisation, correction/export/deletion |
| Sensitive | Land parcel identifiers and ownership documents are sensitive; minimise identifiers, mask references, restrict access and distinguish user claims from verified records. | Encryption, masking, least privilege, no raw content in analytics |
| Reference | Conversion factors, scheme rules, provider details, prices | Source, geography, effective date, retrieval date and expiry |
| Operational | Opaque IDs, timestamps, sync state, error codes | Minimise; no secrets or full identifiers in logs |

Retention, legal basis, backup expiry, data residency and cross-border processing require privacy/legal review. Do not use user content for model training by default.

## 7. Roles, permissions and consent

The account owner controls personal records. Family or business sharing is opt-in and granular by record/action. Guardian or delegated authority must be established where relevant; relationship alone does not grant access. Re-check permissions on read, edit, export and share. External data access requires explicit consent, permitted provider scope and revocation handling.

## 8. Offline, sync and recovery

**Offline classification:** Basic conversions may work offline only when factor and applicability are known; region-specific units/factors must be sourced, dated and shown. Mutation drafts can be prepared offline; official rules and status require current authority confirmation.

Use stable opaque IDs, versioned mutations, idempotency keys and account/device-scoped queues. Show cached content age and stale status. Do not present cached rules, prices, provider details or application status as current. Conflicts must be visible and recoverable; never silently overwrite. Account switch/logout must isolate queued records. Storage exhaustion, interrupted exports and revoked permissions require safe recovery.

## 9. External sources and integrations

**Dependencies:** Localised units, document generation, source registry, consent, secure file handling; land-record APIs not approved.

No provider or government integration is approved. Any official rule, conversion factor, scheme, fee, price, service availability or deadline must show authoritative source, geography, effective date and retrieval date. Future integration requires legal/permitted-use review, consent, security assessment, sandbox evidence, monitoring, rate/cost limits, incident contact and fallback. Manual user updates remain distinct from verified provider status.

## 10. Shared platform capability dependencies — WP-07 first-pass review

**Proposed Required (R):** 02, 03, 05, 10, 16, 17, 18, 34, 36, 37

**Proposed Optional (O):** 01, 04, 07, 13, 19, 29, 31, 32

**Proposed Conditional (C):** None

**Proposed Not applicable (N):** 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38

Rationale: The module converts locally entered land units using disclosed region-specific factors and prepares a factual mutation draft/checklist. It does not autofill official forms, authenticate documents, eSign, call government APIs, retrieve DigiLocker records or run fraud scoring. Official handoff and user-supplied parcel references do not justify those adapters. Privacy, accessibility, audit, offline and recovery remain platform-wide controls; these are not a grant of module-level authority to perform external actions. All classifications remain proposals pending specialist and architecture approval.
## 11. AI Mitra boundaries

AI Mitra may explain workflows, translate user-provided content, help interpret displayed fields and draft text from explicit user instructions. It must not invent facts, certify eligibility/ownership, claim external completion, bypass permissions or present uncertain estimates as authoritative. Before export/share or a consequential action, show the exact content and obtain confirmation. Offline guidance must be deterministic/local where available.

## 12. UX, accessibility and localisation

Provide equivalent Android and responsive web flows, accessible labels, keyboard and screen-reader support, scalable text, high contrast and status indicators not based on colour alone. Bengali, Banglish, Hindi, Hinglish and English require reviewed terminology and task-based testing. Preserve original names, addresses and identifiers; transliteration or normalisation must be user-confirmed.

## 13. Safety and threat controls

**Module-specific safety focus:** Never infer ownership, boundary or title from conversion or uploaded papers; no legal conclusion or guaranteed mutation; show factor, units, rounding and uncertainty.

| Threat | Control |
|---|---|
| Incorrect or stale reference information | Source provenance, applicability, effective/retrieval dates and visible uncertainty |
| False official or provider status | Separate user-reported, cached and provider-confirmed states |
| Sensitive data exposure | Minimisation, encryption, masking, least privilege and privacy-safe logs |
| Unauthorised external action | No baseline submission/payment/booking; future actions require permission and confirmation |

## 14. Observability and operations

Collect privacy-safe metrics: workflow completion, validation categories, calculation failures, source freshness, export outcomes and sync status. Do not log identity numbers, financial details, household records, document contents or full location history. Audit access, permission changes, exports, sharing, deletion and consequential actions. Define support escalation, retention, incident ownership, feature flags and rollback before production.

## 15. Acceptance criteria

| ID | Given / When / Then | Test level |
|---|---|---|
| AC-001 | All calculations or generated drafts show inputs, assumptions, units, source/version and relevant date. | Unit / integration / E2E as appropriate |
| AC-002 | No official registration, approval, ownership, payment, booking or service outcome is claimed without attributable provider confirmation. | Unit / integration / E2E as appropriate |
| AC-003 | Sensitive fields are minimised, masked where practical and excluded from ordinary logs/analytics. | Unit / integration / E2E as appropriate |
| AC-004 | Offline states and stale reference data are visible; sync failures never silently discard or overwrite user changes. | Unit / integration / E2E as appropriate |
| AC-005 | User can review and correct the final output before export or sharing. | Unit / integration / E2E as appropriate |

Use synthetic fixtures only. Add jurisdiction/provider-specific examples, edge cases, language variants and evidence links before implementation. No tests are claimed as executed.

## 16. Dependencies and open decisions

- **Primary risks:** Never infer ownership, boundary or title from conversion or uploaded papers; no legal conclusion or guaranteed mutation; show factor, units, rounding and uncertainty.
- **Shared capability mapping:** Pending module-specific WP-03 reconciliation.
- **Open decisions:** owners/reviewers; final risk tier; source/provider eligibility; schema/API; retention/legal basis; jurisdictional content; UX/language review; test vectors; release tier.
- **Blockers:** specialist review, privacy/security review, capability/API reconciliation and accountable owners.
- **Risk acceptance:** none recorded.

## 17. Release recommendation and readiness

**Release recommendation:** Open. This draft does not select Stable Release, Advanced or Supreme Ultra placement and is not implementation approval.

### Definition of Ready
- [ ] Product/domain and engineering owners assigned.
- [ ] Specialist reviewer and risk tier confirmed.
- [ ] Data classification, permissions and retention reviewed.
- [ ] API and shared capability mappings approved.
- [ ] Offline, source freshness and recovery behaviour reviewed.
- [ ] UX, accessibility and language acceptance criteria approved.
- [ ] Synthetic tests and evidence plan approved.

### Definition of Done for this draft
- [x] Purpose, scope and exclusions recorded.
- [x] Functional requirements and acceptance criteria drafted.
- [x] Data, permissions, offline, AI Mitra and risk boundaries recorded.
- [ ] Formal domain, security/privacy and accessibility reviews complete.
- [ ] WP-03 capability mapping and API/data contracts approved.
- [ ] Implementation, tests and release evidence linked.

**Current disposition:** Draft for review; not approved, implemented, tested or released.
