# Loan EMI & Total Interest Calculator — Detailed Module Specification

- Module ID: `mod_10`
- Exact catalogue name: Loan EMI & Total Interest Calculator
- Specification version: 0.1
- Status: Draft — pilot specification; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R2 — Elevated (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Canonical catalogue: `docs/modules/01-master-service-module-catalogue.md`
- Governance: `docs/governance/08-module-specification-governance-and-risk-rubric.md`

## 1. Purpose and outcomes

**Domain:** Personal finance calculation.

Estimate periodic loan instalments and total interest from user-supplied principal, annual rate, term and repayment frequency so users can compare scenarios and understand assumptions. It is an educational calculator, not a lender quote or credit recommendation.

**Intended users:** Individuals, household budget users and small-business owners calculating a hypothetical or disclosed loan.

**Target outcomes:** users can complete the supported local workflow, understand data provenance and limitations, correct their records, and know when an external or professional process remains outstanding. Product metrics should measure task completion, error recovery and user comprehension—not sensitive content or unnecessary personal profiling.

Assumptions: account identity, consent, permissions, audit, localisation, storage and offline contracts are supplied by shared platform services. No external provider is assumed available merely because a candidate integration is named.

## 2. Scope and exclusions

### In scope
- Fixed-rate reducing-balance EMI calculation with disclosed assumptions.
- Scenario comparison for principal, rate and term; repayment summary and amortisation schedule.
- Optional fees/charges as separately itemised user inputs; export/share of a clearly labelled estimate.

### Explicitly out of scope
- Loan approval, eligibility, credit scoring or lender matching.
- Variable-rate forecasting unless a separately specified model is approved.
- Advice to take, refinance or avoid a loan; binding lender quotation.

### Boundaries with adjacent modules
mod_37 Family Budget & Expense Manager (optional export/linked planning only; no shared ledger writes); mod_70 Personal Loan & Debt Manager (possible later handoff; keep calculator formula engine independent).

Canonical data ownership stays with this module for its domain entities. Cross-module links are references or explicit exports, not permission to read or mutate another module's records.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
| --- | --- | --- | --- | --- | --- |
| FR-001 | Borrower | Enter principal, annual nominal rate and term | All values valid and currency selected | Calculate EMI, total paid and total interest using a documented formula and rounding policy. | Must |
| FR-002 | Borrower | Choose repayment frequency and rate convention | Supported frequency and convention selected | Show the convention and apply matching periodic rate/number of periods; do not silently assume monthly. | Must |
| FR-003 | Borrower | Add fees or charges | Non-negative amount and fee type supplied | Show fees separately and state whether excluded from EMI/interest formula. | Should |
| FR-004 | Borrower | Compare scenarios | At least two valid scenarios | Display side-by-side results and changed inputs; do not label a scenario best. | Should |
| FR-005 | Borrower | Export or share estimate | User reviews preview | Export a report marked estimate, with timestamp, inputs, formula version and disclaimer. | Could |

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
| principal | Yes | Decimal + currency | Greater than zero; configured precision and upper bound | Financial | User |
| annual_rate | Yes | Percentage decimal | Non-negative; upper bound; clarify nominal/effective | Financial | User |
| term | Yes | Integer + unit | Positive and within supported range | Personal/financial | User |
| frequency | Yes | Enumerated | Only tested periods per year | Low | User |
| fees | No | Decimal + currency | Non-negative; itemised | Financial | User |

**Outputs:** on-screen result/record and user-requested export where listed in requirements. Exports include generation time, scope, provenance, relevant assumptions and a clear distinction between user-created and provider-confirmed data.

**Accessibility:** labels must remain visible, errors tied to fields, focus order predictable, large text supported and primary actions keyboard/screen-reader accessible. Avoid colour-only state indicators.

## 6. Data classification, ownership and lifecycle

| Data entity | Subject/owner | Classification | Purpose | Storage | Retention | Rights |
| --- | --- | --- | --- | --- | --- | --- |
| CalculationScenario | User | Personal/financial | Reproducible scenario and history | Local; optional sync | User-configurable; default 12 months | Export/delete |
| CalculationResult | User | Personal/financial | Display calculation | Local; optional sync | With scenario | Recalculate/export/delete |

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
| Calculate and compare | Offline-ready | Validated local formula and inputs | No | N/A | Immutable scenario versions; new revision on edit | Saved on this device |
| Sync scenarios | Offline-assisted | Account session | Yes, data sync only | Scenario UUID + version | Conflict copy; never overwrite silently | Waiting / synced / conflict |
| Fetch live lender rates (if ever approved) | Online-required | Verified source | No automatic action | Provider request ID | Show unavailable/stale state | Online verification required |

Local sensitive data is encrypted using platform-appropriate key protection. Pending operations are account-scoped and must not cross account switching. Retry only idempotent local data sync; never automatically retry or submit an external consequential action. Expired sessions, revoked grants, schema changes, storage exhaustion and corrupted local state must produce actionable recovery rather than silent data loss.

## 9. External sources and integrations

No lender integration in this specification. Future rate feeds are Proposed / Not verified and must show provider, effective date, geography, rate type and eligibility. No credentials or bank access.

Any future provider must have a named owner, permitted-use and contract review, consent, security assessment, sandbox evidence, rate-limit/cost model, monitoring, incident contact, source freshness and tested fallback. Until then the provider status is **Proposed / Not verified**.

## 10. Shared platform capabilities and dependencies

| Capability ID | Exact capability name | Use / contract |
| --- | --- | --- |
| 03 | Offline and online operating modes | Run calculation locally; sync saved scenarios optionally. |
| 02 | Multilingual interface | Localised labels and number/currency formatting. |
| 13 | Search across all services | Discover calculator. |
| 17 | Data export, deletion and privacy controls | Export/delete saved scenarios. |
| 19 | Personalised Smart Dashboard | Optional user-pinned calculator shortcut. |

Capability names are copied from the approved 38-capability planning register; the exact service/API contract and mapping remain subject to WP-03. Other module dependencies: mod_37 Family Budget & Expense Manager (optional export/linked planning only; no shared ledger writes); mod_70 Personal Loan & Debt Manager (possible later handoff; keep calculator formula engine independent).

## 11. AI Mitra assistance and tool contract

Allowed: explain inputs, formula assumptions and compare user-selected scenarios. May populate a draft scenario from explicit user-provided values. Prohibited: recommend borrowing, assert lender approval/rates, infer affordability from unrelated family data, or initiate a loan. Confirmation: user reviews any saved/exported scenario. Offline: deterministic help text only; calculation remains local.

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
| Incorrect formula/rounding | Misleading cost estimate | Versioned formula, independent test vectors, precision policy | Reconciliation tests against reviewed examples | Engineering + finance-domain reviewer |
| Misleading lender-like presentation | User mistakes estimate for offer | Persistent estimate label and no lender branding | UX/content review | Product owner |
| Sensitive financial leakage | Privacy harm | Local minimisation, access controls, no sensitive analytics | Access and log inspection | Security/privacy |

Threat ownership is provisional until named owners are assigned. Complete a module-specific threat model and relevant specialist review before approval or implementation.

## 14. Observability and operations

Collect only privacy-safe operational measures: workflow start/completion counts, validation/error categories, sync success/failure, latency, crash rates and consented feedback. Do not log raw user inputs, full identifiers, health/legal/financial content, document contents, secrets or provider credentials.

Audit access, permission changes, exports, sharing, deletion and consequential actions. Define support escalation, incident response, retention, feature flags and rollback before production. Availability and latency SLOs remain open until architecture and provider dependencies are validated.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data |
| --- | --- | --- | --- |
| AC-001 | Given valid inputs, when calculate is selected, then EMI, total paid and total interest match approved test vectors. | Unit | Principal/rate/term boundary matrix |
| AC-002 | Given invalid, zero or out-of-range values, when calculated, then no result is presented and field-level errors explain correction. | Unit/E2E | Invalid input set |
| AC-003 | Given fees are entered, then fees are separately itemised and formula treatment is explicit. | E2E | Fee scenarios |
| AC-004 | Given two scenarios, then each input and result is compared without a recommendation label. | E2E | Two scenario fixture |
| AC-005 | Given airplane mode, then calculation and saved local scenarios remain usable and sync state is truthful. | E2E | Offline device |
| AC-006 | Given export, then report includes estimate disclaimer, formula version, timestamp and input assumptions. | Integration | Export fixture |

Acceptance criteria are proposed and must be refined by assigned domain, engineering, security/privacy and accessibility reviewers. Add test IDs and CI evidence when implementation exists; no tests are claimed as run by this specification.

## 16. Dependencies, risks and open decisions

- **Shared platform:** listed in section 10; exact mapping and service contracts pending WP-03.
- **Adjacent modules:** mod_37 Family Budget & Expense Manager (optional export/linked planning only; no shared ledger writes); mod_70 Personal Loan & Debt Manager (possible later handoff; keep calculator formula engine independent).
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
