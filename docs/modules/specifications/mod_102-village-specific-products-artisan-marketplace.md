# Village-Specific Products & Artisan Marketplace — Detailed Module Specification

- Module ID: `mod_102`
- Exact catalogue name: Village-Specific Products & Artisan Marketplace
- Specification version: 0.1
- Status: Draft — pilot specification; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R4 — Critical (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Canonical catalogue: `docs/modules/01-master-service-module-catalogue.md`
- Governance: `docs/governance/08-module-specification-governance-and-risk-rubric.md`

## 1. Purpose and outcomes

**Domain:** Domestic-first multi-party commerce marketplace.

Enable discovery and sale of authentic village-specific products and artisan goods with transparent seller identity, provenance claims, pricing, fulfilment and dispute handling. International capabilities remain gated by the approved phased rollout.

**Intended users:** Artisans, SHGs, cooperatives, village producers, domestic buyers, marketplace moderators and authorised fulfilment/payment operators.

**Target outcomes:** users can complete the supported local workflow, understand data provenance and limitations, correct their records, and know when an external or professional process remains outstanding. Product metrics should measure task completion, error recovery and user comprehension—not sensitive content or unnecessary personal profiling.

Assumptions: account identity, consent, permissions, audit, localisation, storage and offline contracts are supplied by shared platform services. No external provider is assumed available merely because a candidate integration is named.

## 2. Scope and exclusions

### In scope
- Phase 1 domestic seller onboarding, product listings, discovery, enquiry and order workflow after operational gates.
- Seller verification, consent-based provenance and culturally respectful product storytelling.
- Moderation, reporting, buyer support, cancellations, returns and disputes.
- Separate feature gates for international storefront, payments/shipping, export compliance and global wholesale.

### Explicitly out of scope
- Promise of international availability before phase approval.
- Unverified claims of origin, tribal/community affiliation, handmade status, GI protection or authenticity.
- Holding funds, payment processing, export brokerage or customs advice without approved providers and legal controls.

### Boundaries with adjacent modules
mod_60 Farmer Marketplace may share discovery/search primitives but must not silently merge seller identities or category rules. mod_74 Supplier & Vendor Management may support internal procurement only. Shared commerce domain owns listing/order state; payments remain a separate ledger/provider boundary.

Canonical data ownership stays with this module for its domain entities. Cross-module links are references or explicit exports, not permission to read or mutate another module's records.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
| --- | --- | --- | --- | --- | --- |
| FR-001 | Seller | Apply for seller account | Seller identity and business/community details collected proportionately | Explain verification purpose; collect only required evidence; status remains pending until verified. | Must |
| FR-002 | Seller | Create listing | Seller has listing permission | Capture item details, materials, process, origin claim, price, stock, dispatch estimate and image rights/consent. | Must |
| FR-003 | Moderator | Review listing | Listing submitted | Check prohibited goods, misleading claims, image rights, provenance evidence and policy compliance; record decision. | Must |
| FR-004 | Buyer | Discover products | Marketplace phase and region enabled | Filter by product, region, maker/cooperative and availability; distinguish verified facts from seller claims. | Must |
| FR-005 | Buyer | Place domestic order | Phase 1 operational gates passed; checkout provider approved | Show seller, item, total, fees, delivery estimate, cancellation/return terms; require exact order confirmation. | Conditional |
| FR-006 | Buyer/seller | Resolve issue | Order exists | Record evidence, messages, timeline and resolution; prevent moderator conflicts of interest. | Must |
| FR-007 | Platform owner | Enable later rollout phase | Previous phase gates and formal approval passed | Enable only phase-specific capabilities with audit and rollback. | Must |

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
| seller_profile | Yes | Person/entity record | Proportionate verification; restricted access | Sensitive | Seller |
| product_listing | Yes | Structured listing | Required fields, prohibited category checks | Commercial | Seller |
| origin_claim | Conditional | Region/community/method statement | Evidence level and claim source recorded | Potentially sensitive cultural data | Seller/community consent |
| images | Yes | Image files and rights declaration | Malware scan, consent/rights and moderation | Personal/commercial | Seller |
| price_stock | Yes | Decimal/currency/quantity | Price transparency and stock validation | Commercial | Seller |
| order | Conditional | Buyer/seller/item/amount/state | Idempotent state machine and audit | Financial/personal | Buyer/provider |
| provenance_evidence | Conditional | Evidence references | Access restricted; no public exposure without consent | Sensitive/commercial | Seller/community |

**Outputs:** on-screen result/record and user-requested export where listed in requirements. Exports include generation time, scope, provenance, relevant assumptions and a clear distinction between user-created and provider-confirmed data.

**Accessibility:** labels must remain visible, errors tied to fields, focus order predictable, large text supported and primary actions keyboard/screen-reader accessible. Avoid colour-only state indicators.

## 6. Data classification, ownership and lifecycle

| Data entity | Subject/owner | Classification | Purpose | Storage | Retention | Rights |
| --- | --- | --- | --- | --- | --- | --- |
| SellerProfile | Seller | Sensitive/commercial | Seller onboarding and trust | Encrypted DB/object storage | Legal/operational retention policy | Access/correct/delete subject to obligations |
| ProductListing | Seller/community | Commercial | Product discovery | Server + cache | Listing lifecycle and dispute hold | Edit/archive |
| ProvenanceRecord | Seller/community | Sensitive cultural/commercial | Substantiate claims and consent | Restricted storage | Policy/legal review | Correct/withdraw where possible |
| Order | Buyer and seller | Financial/personal | Order fulfilment and support | Server authoritative | Legal/accounting retention review | Access/export; deletion subject to obligations |
| DisputeCase | Buyer/seller | Sensitive | Fair issue resolution | Restricted server store | Policy/legal review | Access/correct with audit |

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
| Draft listing | Offline-assisted | Encrypted local draft and images | Yes, draft sync only | Listing UUID + version | Conflict copy; no automatic publish | Saved locally / waiting to sync |
| Browse cached catalogue | Offline-assisted | Last synced listing cache | No | Catalogue version | Show last-updated time; hide expired availability | Cached / possibly stale |
| Publish listing | Online-required | Current seller status and moderation decision | No | Listing submission UUID | Server authoritative | Pending moderation / published / rejected |
| Checkout/payment/order | Online-required | Approved payment/order services and current inventory | Never queue payment or order capture | Order idempotency key and provider transaction ID | Server/provider authoritative | Pending / confirmed / failed |
| International phase features | Online-required and phase-gated | Phase-specific legal/provider approvals | Never queue | Provider-specific IDs | Phase gate and provider reconciliation | Unavailable until approved |

Local sensitive data is encrypted using platform-appropriate key protection. Pending operations are account-scoped and must not cross account switching. Retry only idempotent local data sync; never automatically retry or submit an external consequential action. Expired sessions, revoked grants, schema changes, storage exhaustion and corrupted local state must produce actionable recovery rather than silent data loss.

## 9. External sources and integrations

Phase 1 payment, shipping, seller identity verification and tax integrations are Proposed / Not verified; launch must use a legally reviewed operational model and authorised providers. Phases 2–5 remain disabled until separate approvals: international storefront/discovery; international payments/shipping; export/customs/returns; global wholesale expansion.

Any future provider must have a named owner, permitted-use and contract review, consent, security assessment, sandbox evidence, rate-limit/cost model, monitoring, incident contact, source freshness and tested fallback. Until then the provider status is **Proposed / Not verified**.

## 10. Shared platform capabilities and dependencies

| Capability ID | Exact capability name | Use / contract |
| --- | --- | --- |
| 12 | Location-aware service discovery | Optional region-based product discovery with manual region option. |
| 13 | Search across all services | Marketplace catalogue search. |
| 11 | Verified UPI payment integration | Only after domestic payment-provider approval; not assumed available. |
| 27 | Smart Notification Delivery | Order and seller updates with privacy-safe content. |
| 35 | Advanced Fraud & Risk Detection | Seller/order risk signals with human review and appeal. |
| 36 | Automated Backup & Disaster Recovery | Order and seller operational continuity. |
| 38 | Admin & Platform Management Console | Seller verification, moderation, disputes and phase gates. |
| 31 | User Feedback & Rating Engine | Verified-purchase feedback with anti-abuse controls. |
| 32 | Helpdesk & Support Engine | Buyer/seller issue resolution. |

Capability names are copied from the approved 38-capability planning register; the exact service/API contract and mapping remain subject to WP-03. Other module dependencies: mod_60 Farmer Marketplace may share discovery/search primitives but must not silently merge seller identities or category rules. mod_74 Supplier & Vendor Management may support internal procurement only. Shared commerce domain owns listing/order state; payments remain a separate ledger/provider boundary.

## 11. AI Mitra assistance and tool contract

Allowed: assist sellers with listing drafts, translate descriptions, explain listing requirements and summarise public product attributes. Prohibited: invent provenance/tribal affiliation/GI certification, set deceptive prices, approve sellers, decide disputes autonomously or initiate payment/order. AI-generated copy must be seller-reviewed; image generation/editing must not misrepresent actual product.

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
| Counterfeit or false origin claims | Buyer/artisan harm and cultural exploitation | Evidence levels, seller attestation, moderation, report/appeal and claim takedown | Sampling and complaint monitoring | Marketplace trust owner |
| Seller identity/document breach | Fraud and privacy harm | Restricted verification store, encryption, least privilege and retention limits | Access audit and incident response | Security/privacy |
| Payment/order replay or mismatch | Financial loss | Idempotency, signed callbacks, reconciliation and immutable order events | Payment integration tests | Payments/security owner |
| Cultural appropriation or image misuse | Community harm | Seller/community consent, rights declaration, moderation and takedown | Community feedback and review | Marketplace governance |
| Dispute bias or moderator abuse | Unfair outcomes | Role separation, evidence timeline, appeal and audit | Moderator audit and appeals | Operations owner |

Threat ownership is provisional until named owners are assigned. Complete a module-specific threat model and relevant specialist review before approval or implementation.

## 14. Observability and operations

Collect only privacy-safe operational measures: workflow start/completion counts, validation/error categories, sync success/failure, latency, crash rates and consented feedback. Do not log raw user inputs, full identifiers, health/legal/financial content, document contents, secrets or provider credentials.

Audit access, permission changes, exports, sharing, deletion and consequential actions. Define support escalation, incident response, retention, feature flags and rollback before production. Availability and latency SLOs remain open until architecture and provider dependencies are validated.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data |
| --- | --- | --- | --- |
| AC-001 | Given a seller application, then it remains pending until the defined verification checks are completed and recorded. | E2E | Seller onboarding fixtures |
| AC-002 | Given a listing with unsupported provenance claims, then it is flagged for review and not shown as verified. | Moderation | Claim test set |
| AC-003 | Given seller/community withdrawal of optional story/image consent, then affected public content is hidden or reviewed under a documented process. | Privacy/E2E | Consent withdrawal fixture |
| AC-004 | Given an order, then price, fees, seller, delivery/return terms and exact payload are shown before confirmation. | E2E | Domestic checkout fixture |
| AC-005 | Given duplicate payment callbacks, then one order/payment outcome is recorded and reconciled. | Integration | Replay callback fixture |
| AC-006 | Given international phase not approved, then storefront/payment/shipping/export controls remain disabled. | Release gate | Feature flag matrix |
| AC-007 | Given a dispute, then buyer and seller can submit evidence and appeal under an auditable process. | E2E | Dispute lifecycle |
| AC-008 | Given offline catalogue data, then stale timestamp is visible and checkout is unavailable. | E2E | Offline catalogue fixture |

Acceptance criteria are proposed and must be refined by assigned domain, engineering, security/privacy and accessibility reviewers. Add test IDs and CI evidence when implementation exists; no tests are claimed as run by this specification.

## 16. Dependencies, risks and open decisions

- **Shared platform:** listed in section 10; exact mapping and service contracts pending WP-03.
- **Adjacent modules:** mod_60 Farmer Marketplace may share discovery/search primitives but must not silently merge seller identities or category rules. mod_74 Supplier & Vendor Management may support internal procurement only. Shared commerce domain owns listing/order state; payments remain a separate ledger/provider boundary.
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
