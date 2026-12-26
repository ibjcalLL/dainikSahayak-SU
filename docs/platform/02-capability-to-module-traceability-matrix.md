# Shared Capability-to-Module Traceability Matrix

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-03 — Shared capability mapping
- Version: 0.3
- Status: Eight WP-02 pilot mappings plus WP-07 proposed module-level Batches 01–11; all 102/102 module rows and 3,876 classifications recorded; independent review and evidence acceptance pending
- Source registers: `docs/platform/01-shared-platform-capability-register.md`, `docs/modules/01-master-service-module-catalogue.md`
- Important: Capability inclusion and mapping are planning statements, not proof of implementation, provider availability, release inclusion or approval to process data.

## 1. Mapping rules

1. Preserve all 38 capability IDs and exact names.
2. A module mapping indicates a plausible consumer, not an unconditional dependency.
3. "mod_01–mod_102" means the shared platform function is broadly available as a common service, not that every module must invoke every feature.
4. Modules remain authoritative for their own data, business rules, permissions and external-action state.
5. Cross-module orchestration must call authenticated, versioned module contracts; no direct database coupling.
6. External adapters are Proposed / Not verified until provider eligibility, legal basis, contract, consent, security and sandbox evidence are approved.
7. Mapping is to be refined when module specifications are drafted. Empty or uncertain relationships must remain explicit rather than inferred.

## 2. Capability mapping register

| ID | Exact approved capability | Candidate consuming modules / scope | Responsibility boundary | Proposed platform owner | Minimum contract / control | Delivery gate |
|---|---|---|---|---|---|---|
| 01 | Multilingual voice assistant | mod_01–mod_102 (via AI Mitra entry point) | Shared AI Mitra experience; modules own intents, validation and execution. | AI Mitra platform | Voice input/output, locale, transcript policy, confidence, handoff and confirmation contract. | All tiers; voice provider and on-device support gated. |
| 02 | Bengali, Banglish, Hindi, Hinglish and English interface | mod_01–mod_102 | Shared locale catalogue and translation resources; modules own domain terminology and validation. | Experience platform | Locale negotiation, message keys, formatting, fallback and translation-review metadata. | Stable foundation; full language QA staged. |
| 03 | Offline and online operating modes | mod_01–mod_102 | Shared offline policy, queue and sync framework; each module declares action-level offline class. | Client data/sync platform | Offline capability manifest, operation UUID, idempotency, conflict, retry and visible state. | Stable foundation; online-only actions never queued. |
| 04 | AI-powered question-answering assistant | mod_01–mod_102 (permission-filtered) | AI Mitra retrieval/tool layer; module APIs enforce access and data scope. | AI Mitra platform | Scoped context, source provenance, tool schema, consent, confirmation and refusal contract. | Staged; sensitive content off by default. |
| 05 | Document creation, editing and PDF export | mod_01, mod_04–mod_06, mod_09, mod_16–mod_28, mod_30–mod_36, mod_44, mod_50, mod_93–mod_98 | Shared document renderer/export pipeline; module owns templates and content rules. | Document platform | Template version, locale, source data, preview, export job and output metadata. | Core local export first; specialised templates staged. |
| 06 | OCR and document scanning | mod_29, mod_43, mod_51, mod_63, mod_83, mod_98, mod_101 | Shared capture/OCR pipeline; consuming module owns field confirmation and retention. | Document intelligence platform | File validation, extraction confidence, field provenance, consent and secure deletion. | Local/online provider choice pending; never auto-commit extraction. |
| 07 | Speech-to-text and text-to-speech | mod_01–mod_102 through AI Mitra and accessibility flows | Shared speech adapters; modules receive confirmed structured input only. | AI Mitra platform | Locale, audio permission, transcript correction, retention and speech output contract. | Basic device capability first; cloud speech gated. |
| 08 | Family profiles and controlled sharing | mod_37–mod_40, mod_45, mod_62–mod_66, mod_84; other modules only where explicitly designed | Shared identity/relationship/grant service; each module defines its own record-level ACL. | Identity and access platform | Invitation, subject consent, role/scope, expiry, revocation and audit. | Stable foundation; relationship alone grants no access. |
| 09 | Daily reminders and intelligent notifications | mod_01, mod_22–mod_26, mod_32, mod_37, mod_38–mod_41, mod_43–mod_44, mod_47, mod_56, mod_62, mod_67–mod_69, mod_82, mod_84, mod_86, mod_92 | Shared scheduler/delivery; source module owns schedule and truth of event. | Notification platform | Schedule, timezone, channel permission, idempotency, delivery/acknowledgement distinction. | Local reminders first; push/SMS/email provider approval pending. |
| 10 | Secure local database and backup | mod_01–mod_102 | Shared encrypted storage primitives; module owns schema, classification and retention. | Data platform | Account partition, encryption/key reference, schema version, backup/restore and deletion lifecycle. | Foundational; key management design gate. |
| 11 | Verified UPI payment integration | mod_33, mod_60, mod_102 (only after provider approval) | Payment adapter only; commerce modules own order state; payment service owns payment state. | Payments platform | Merchant onboarding, payment intent, signed callback, idempotency, refund and reconciliation. | Not available until eligibility, provider, legal and security approvals. |
| 12 | Location-aware service discovery | mod_42, mod_46, mod_55–mod_61, mod_67, mod_87–mod_91, mod_96, mod_102 | Shared geospatial search; modules own service/product relevance and user-selected region. | Discovery platform | Coarse location, explicit permission, manual region, precision minimisation and cache freshness. | Optional; manual location alternative required. |
| 13 | Search across all services | mod_01–mod_102 | Shared catalogue and permission-aware search; module owns indexed fields and visibility. | Search platform | Index schema, access filter, freshness, deletion propagation and safe snippets. | Catalogue search first; private-record search separately gated. |
| 14 | One-command workflows across multiple services | mod_01–mod_102 where a reviewed workflow exists | Orchestration engine calls module APIs; no direct cross-domain database writes. | Workflow platform | Typed steps, permission re-check, preview, confirmation, idempotency, compensation and audit. | Advanced; high-impact workflows require stepwise confirmation. |
| 15 | Plugin architecture for future expansion | Platform and eligible modules | Extension registry with sandboxed contracts; no arbitrary code execution in trusted core. | Platform architecture | Manifest, permissions, version compatibility, signing, sandbox, revocation and audit. | Advanced; plugin security review required. |
| 16 | Accessibility support for senior citizens | mod_01–mod_102 | Shared design system and assistive patterns; modules provide accessible semantics and flows. | Experience platform | Semantic labels, keyboard/focus, text scaling, contrast, voice and simplified-mode contract. | Baseline requirement across releases. |
| 17 | Data export, deletion and privacy controls | mod_01–mod_102 | Shared privacy request orchestration; data-domain owners execute scoped export/delete. | Privacy platform | Data inventory, subject request, re-auth, export format, deletion status and legal hold. | Foundational; per-module retention and backup rules required. |
| 18 | Modular architecture for future expansion to 100+ services | mod_01–mod_102 | Shared module registry, contracts and versioned boundaries; each module owns domain logic. | Architecture platform | Module manifest, API/event contracts, schema ownership, dependency and lifecycle metadata. | Foundational; no shared mega-domain or unrestricted coupling. |
| 19 | Personalised Smart Dashboard | mod_01–mod_102 (user-selected/pinned modules) | Dashboard aggregates permission-safe summaries; source modules own data and metrics. | Experience platform | Widget manifest, user preference, summary API, cache policy and permission checks. | Stable shell; module widgets staged. |
| 20 | Intelligent Task Automation | mod_01–mod_102 only for explicitly approved actions | Automation scheduler and policy engine; module APIs validate all actions. | Workflow platform | Trigger, scope, allowed action, preview, confirmation policy, expiry, audit and kill switch. | Advanced; no autonomous high-impact execution. |
| 21 | Universal Form Autofill Engine | mod_01–mod_02, mod_16–mod_17, mod_19, mod_22, mod_24–mod_25, mod_29, mod_31–mod_36, mod_43, mod_49, mod_92–mod_93 | Shared local field mapping; target module owns schema and applicant review. | Forms platform | Schema version, field provenance, local secure profile, preview and explicit submit boundary. | Assisted draft/autofill first; portal submission not implied. |
| 22 | Document Authenticity & Verification Adapter | mod_02, mod_19, mod_29, mod_31–mod_32, mod_36, mod_43, mod_63, mod_83, mod_102 | Adapter reports provider verification evidence; consuming module presents status without overstating authenticity. | Trust/integration platform | Authorised provider, evidence type, issuer, timestamp, response signature and uncertainty. | Not available until provider/legal approval; storage/OCR is not verification. |
| 23 | Digital Signature & eSign Integration | mod_04, mod_16, mod_31–mod_36, mod_49, mod_93–mod_94 | Signature adapter; module owns document content and recipient/transaction intent. | Trust/integration platform | Signer identity, document hash, consent, provider receipt, revocation/validation and audit. | Not available until provider eligibility and legal review. |
| 24 | Government Integration Gateway | mod_02, mod_16–mod_17, mod_19, mod_29, mod_31–mod_32, mod_36, mod_43, mod_49, mod_93, mod_96 | Gateway routes only authorised public-service APIs; manual official-link guidance remains fallback. | Government integration platform | Agency registry, jurisdiction, authorisation, consent, request/receipt IDs, status provenance and fallback. | Not assumed available; each agency integration separately approved. |
| 25 | DigiLocker Integration Adapter | mod_02, mod_19, mod_29, mod_31–mod_32, mod_36, mod_43, mod_63, mod_83 | Adapter obtains only user-authorised documents/metadata; destination module enforces retention and access. | Trust/integration platform | User consent, requested document scope, issuer/source metadata, token lifecycle and deletion policy. | Not assumed available; eligibility and API terms must be verified. |
| 26 | UPI Payment Gateway Adapter | mod_33, mod_60, mod_102 | Payment execution adapter separate from orders, invoices and seller ledgers. | Payments platform | Intent, merchant, amount, signed callback, idempotency, refund, settlement and reconciliation. | Not available until provider approval; never store UPI PIN. |
| 27 | Smart Notification Delivery (push, SMS, email) | mod_01, mod_05, mod_08, mod_22, mod_24–mod_26, mod_32, mod_38–mod_41, mod_43, mod_47, mod_56, mod_62, mod_67–mod_69, mod_82, mod_84, mod_86, mod_92, mod_102 | Shared channel router; source module owns notification meaning and acknowledgement. | Notification platform | Consent, template, locale, redaction, provider receipt, retry and opt-out. | Provider gated; local notifications may operate without cloud delivery. |
| 28 | Family Emergency Alert Engine | mod_45, mod_62, mod_84; optional user-configured emergency contact flows elsewhere | Dedicated alert workflow; module/user owns trigger and contact list. | Safety/notification platform | Trigger confirmation, recipient consent, delivery state, escalation, abuse prevention and audit. | High-risk; no guarantee of emergency response or automatic emergency-service dispatch. |
| 29 | Voice Command Workflow Engine | mod_01–mod_102 via AI Mitra | Intent router maps to typed module actions; modules retain final validation and permission. | AI Mitra platform | Intent confidence, target action, payload preview, confirmation, cancellation and execution receipt. | Staged; consequential actions require explicit confirmation. |
| 30 | Intelligent Recommendation Engine | mod_01–mod_102 only using permitted signals | Recommendation service; module owns domain eligibility and explanations. | Personalisation platform | Purpose-bound signals, opt-out, explanation, fairness checks and retention. | Optional; no consequential eligibility/credit/health/legal decision. |
| 31 | User Feedback & Rating Engine | mod_01–mod_102 | Shared feedback service; module context passed as non-sensitive reference. | Trust/support platform | Consent, context ID, moderation, abuse handling, retention and response state. | Stable basic feedback; public ratings require moderation. |
| 32 | Helpdesk & Support Engine | mod_01–mod_102 | Shared support case service; module may attach user-approved diagnostics only. | Trust/support platform | Case ID, consented attachments, redaction, access roles, escalation and closure. | Stable support intake; no routine staff access to private module content. |
| 33 | Data Import & Export Engine | mod_10, mod_14, mod_16, mod_33, mod_37, mod_39, mod_51, mod_63, mod_65, mod_70–mod_76, mod_83, mod_87–mod_91, mod_97–mod_101 | Shared parser/export jobs; module defines schema, validation and provenance. | Data platform | Format allowlist, malware checks, preview, mapping, provenance, export scope and deletion. | Staged; local export first; imports always preview before commit. |
| 34 | Low-Bandwidth Optimisation Engine | mod_01–mod_102 | Shared transport/cache/media policy; modules define minimum viable offline content. | Client/network platform | Payload budget, compression, cache TTL, resumable transfer and degraded-state UI. | Foundational; do not hide stale data. |
| 35 | Advanced Fraud & Risk Detection | mod_02–mod_03, mod_28–mod_29, mod_31–mod_33, mod_43, mod_53, mod_60, mod_63, mod_70–mod_76, mod_85, mod_90, mod_93, mod_102 | Risk signals for human review; source modules retain decisions, explanations and appeal. | Trust/risk platform | Signal provenance, explainability, false-positive review, appeal, access control and audit. | Advanced; never silently deny rights or autonomously accuse users. |
| 36 | Automated Backup & Disaster Recovery | mod_01–mod_102 | Shared backup/restore orchestration; each data owner defines RPO/RTO, retention and restore validation. | Reliability platform | Encrypted snapshots, isolation, integrity, restore drill, key recovery and deletion lifecycle. | Foundational for production; targets set per data class. |
| 37 | Service Quality & Availability Monitoring | mod_01–mod_102 | Shared telemetry; module emits privacy-safe operational metrics only. | Reliability platform | SLO, health endpoint, error taxonomy, alert, trace redaction and incident link. | Foundational; never collect private payloads in telemetry. |
| 38 | Admin & Platform Management Console | Platform operations and approved module moderation only | Privileged control plane separated from user data plane; break-glass access audited. | Platform operations | RBAC, MFA, approval separation, session recording/metadata, break-glass and audit. | Operationally gated; no default access to user document/health/financial content. |

## 3. Cross-cutting platform ownership

| Platform domain | Capabilities | Accountable owner role (to assign) | Canonical responsibility |
|---|---|---|---|
| AI Mitra | 01, 04, 07, 29 | AI platform owner | Speech, intent, retrieval, safe tool routing and confirmation; no bypass of module APIs |
| Experience and discovery | 02, 12, 13, 16, 19, 30 | Product experience owner | Localisation, accessibility, catalogue search, discovery and user-selected dashboard |
| Data, privacy and sync | 03, 06, 10, 17, 33, 34, 36 | Data platform owner + privacy owner | Secure local data, sync, import/export, lifecycle, backup and low-bandwidth operation |
| Workflow and extensibility | 14, 15, 20, 21, 18 | Architecture/workflow owner | Typed workflow contracts, plugin governance, form mapping and module boundaries |
| Trust and integrations | 22, 23, 24, 25 | Trust/integration owner | Provider registry, authorisation, evidence provenance, consent and revocation |
| Payments | 11, 26 | Payments owner | Payment intents, signed callbacks, reconciliation and provider-specific compliance |
| Notifications and safety | 09, 27, 28 | Notification/safety owner | Scheduling, channel delivery, consent, redaction and emergency escalation limitations |
| Support and operations | 31, 32, 37, 38 | Operations owner | Feedback, helpdesk, privacy-safe monitoring and privileged control plane |
| Risk and trust signals | 35 | Risk governance owner | Explainable risk signals, human review, appeal and audit |

Owners above are roles, not assigned people. No role assignment is implied.

## 4. Pilot module traceability

| Pilot module | Capability IDs | Rationale / implementation boundary |
|---|---|---|
| mod_10 Loan EMI & Total Interest Calculator | 02, 03, 10, 13, 17, 19; 05 conditional for PDF/report rendering | Local deterministic calculation and encrypted local scenario handling; catalogue search and optional pinned dashboard; export/deletion. No lender adapter. Capability 34 and universal monitoring 37 are platform-wide NFRs, not pilot-specific dependencies. |
| mod_37 Family Budget & Expense Manager | 02, 03, 08, 09, 10, 17; 33 conditional for supported import/export; 35 optional | Scoped household access, encrypted offline ledger, local reminders and user rights. Import/export jobs require preview and provenance. Fraud signals, if enabled, are explainable review aids only. No payment or bank-feed dependency. |
| mod_38 Medicine & Health Reminder | 02, 03, 07, 08 optional, 09, 10, 16, 17; 27 conditional for approved remote channel delivery | Local reminders and accessible speech; caregiver access only by explicit grant. Capability 27 is conditional on remote push/SMS/email delivery. Capability 28 is excluded: the draft does not define an emergency-alert workflow. No clinical decision support. |
| mod_49 Online Application Assistant | 02, 03, 04, 06, 17, 21; 22 and 24 conditional on authorised provider/agency approval | Offline-assisted checklists and drafts, user-confirmed OCR and field mapping. Verification and government gateway functions are future gated adapters only. No DigiLocker, eSign, credential/OTP capture or automated submission dependency is approved by this pilot draft. |
| mod_63 Family Document Vault | 02, 03, 04 conditional, 06 conditional, 08, 10, 13, 17, 18, 36 | Encrypted vault, granular grants, metadata search and recovery. AI access and OCR require per-document consent; capability 18 supplies modular boundaries, not a separate user-facing dependency. No verification or DigiLocker integration is approved. |
| mod_71 Bank Transaction & Account Book | 02, 03, 06 conditional, 10, 13, 17, 33, 35 optional | Manual records and user-selected statement import with preview/reconciliation; optional OCR and explainable anomaly review. No bank aggregation, credentials, OTP, payment execution or admin-console dependency. |
| mod_95 Legal Notice & Reply Draft Assistant | R: 02, 03, 05, 10, 13, 16, 17, 18, 34, 36, 37; O: 01, 04, 07, 19, 31, 32; C: 27; N: all remaining capabilities | Preliminary legal drafting and PDF export only; capability 27 is conditional for a separately approved, user-confirmed lawyer-share channel. OCR, reminders, payments, authenticity verification, eSign, government gateway, DigiLocker and structured import/export are not in current scope. |
| mod_102 Village-Specific Products & Artisan Marketplace | 02, 03, 12, 13, 17, 27, 31, 32, 35, 36, 38; 11 and 26 conditional | Domestic-first catalogue, cached discovery, seller moderation, support and operational controls. Capabilities 11 (payment policy/experience) and 26 (technical UPI adapter) are distinct and both gated. International phases remain separately disabled pending approvals. |

## 5. Pilot reconciliation notes

- Pilot mappings list only capabilities directly supported by the draft or clearly conditional workflows. Accessibility, localisation, secure telemetry, low-bandwidth behaviour, backup policy and other cross-cutting NFRs may apply without being module-specific integrations.
- Capability 09 owns reminder scheduling and reminder semantics; capability 27 owns remote channel delivery. Capability 11 owns payment experience/policy; capability 26 owns the technical UPI adapter. Neither pair is interchangeable.
- Capabilities 22–25 are authorised evidence/integration adapters, not blanket assurances of authenticity or government access. A future adapter reference does not make it available.

## 6. High-risk integration controls

- **Payments (11, 26):** never store UPI PIN; verify provider eligibility and merchant onboarding; use signed callbacks, idempotency, refund and settlement reconciliation. Order confirmation and payment confirmation are separate states.
- **Government/DigiLocker/eSign/document verification (22–25):** verify each agency/provider, permitted use, jurisdiction, user consent and token lifecycle. A saved/OCR-read document is not an authenticated document.
- **Emergency alerts (28):** require explicit trigger policy, consented contacts, delivery status, abuse controls and visible limitation that delivery does not guarantee response.
- **AI and automation (01, 04, 14, 20, 29, 30):** enforce module permission checks, exact-payload confirmation, opt-out, source provenance and prohibition on autonomous high-impact decisions.
- **Family sharing (08):** relationship does not grant access. Each module defines record-level grants, data subject rights and revocation.
- **Risk detection (35):** use explainable signals for human review; include false-positive handling and appeal. No silent denial, accusation or eligibility decision.
- **Admin console (38):** separate operational metadata from private content; use least privilege, MFA, approval separation and audited break-glass.

## 7. Module-to-capability completeness rules

For each module specification, the author must record:
- capability IDs actually consumed;
- whether each is Required, Optional, Conditional or Not applicable;
- data exchanged and canonical owner;
- API/event contract and version;
- permission/consent required;
- online/offline behaviour and failure state;
- provider status and release gate;
- test evidence and accountable reviewer.

A generic "uses AI" or "uses notifications" label is not sufficient. Map only the actual feature and explain why.

## 8. Open decisions and work remaining

1. Assign accountable people to platform owner roles.
2. Review every capability mapping with product/domain and architecture owners.
3. Define versioned API/event contracts and service-level objectives for each platform domain.
4. Confirm and approve the proposed responsibility split between capabilities 11 and 26 (payment experience/policy vs technical adapter), and 09 and 27 (reminder scheduling vs remote channel delivery).
5. Define exact ownership and boundaries for capabilities 01/04/07/29 across AI Mitra.
6. Define capability-level security/privacy assessments, data retention and telemetry controls.
7. Add exact capability mapping to all 102 module specifications as each is drafted; pilot mapping in this document is provisional.
8. Decide Stable/Advanced/Supreme Ultra placement only through WP-04 release-scope approval.

## 9. WP-07 module-level mapping progress

- [WP-07 Module-to-Capability Traceability — Batch 01](07-module-to-capability-traceability-batch-01.md): proposed full 38-capability disposition for mod_01–mod_10.
- Batch 01 classifies all 38 capabilities once per module as Required, Optional, Conditional or Not applicable, and records module-specific rationale and approval gates.
- The eight original WP-03 pilot mappings remain provisional and are not silently replaced by this batch.
- Remaining scope: mod_11–mod_102; mapping review, owners, API/event contracts, security/privacy review and test evidence remain open.

## 10. WP-07 module-level mapping progress

- [Batch 01 — mod_01–mod_10](07-module-to-capability-traceability-batch-01.md): 10 modules × 38 capability classifications.
- [Batch 02 — mod_11–mod_20](08-module-to-capability-traceability-batch-02.md): 10 modules × 38 capability classifications.
- Current proposed coverage: 20/102 modules; all 38 capability IDs are classified once per module in each completed batch.
- Remaining scope: mod_21–mod_102. Product/domain, architecture, security/privacy and specialist approvals remain pending.

## 11. WP-07 module-level mapping progress

- [Batch 01 — mod_01–mod_10](07-module-to-capability-traceability-batch-01.md): 10 modules × 38 classifications.
- [Batch 02 — mod_11–mod_20](08-module-to-capability-traceability-batch-02.md): 10 modules × 38 classifications.
- [Batch 03 — mod_21–mod_30](09-module-to-capability-traceability-batch-03.md): 10 modules × 38 classifications.
- Current proposed coverage: 40/102 modules; all 38 capability IDs are classified once per module in each completed batch.
- Remaining scope: mod_41–mod_102. Product/domain, architecture, security/privacy and specialist approvals remain pending.

## 12. Acceptance criteria for WP-03

- [x] All 38 capability IDs are present; names remain copied from the source register (structural check).
- [ ] Each capability has candidate consumers, responsibility boundary, owner role, minimum contract and delivery gate.
- [x] Eight pilot mapping rows reconciled against draft specifications; product/architecture approval remains pending.
- [x] External integrations are explicitly unverified until approved.
- [x] Security/privacy and offline constraints are represented.
- [x] Proposed capability boundaries and API/event governance are recorded; formal approval remains pending.
- [ ] Product/architecture owners review and approve mapping.
- [x] Tracker and documentation index updated with accurate provisional status.

**Current disposition:** Pilot mappings reconciled at draft level. All 38 capability rows remain planning-level; the eight pilot mappings are provisional and await product/domain, architecture, security/privacy and specialist review. Not an approved implementation architecture, API specification, provider integration or release commitment.


## 13. WP-07 module-level mapping progress

- [Batch 01 — mod_01–mod_10](07-module-to-capability-traceability-batch-01.md): 10 modules × 38 classifications.
- [Batch 02 — mod_11–mod_20](08-module-to-capability-traceability-batch-02.md): 10 modules × 38 classifications.
- [Batch 03 — mod_21–mod_30](09-module-to-capability-traceability-batch-03.md): 10 modules × 38 classifications.
- [Batch 04 — mod_31–mod_40](10-module-to-capability-traceability-batch-04.md): 10 modules × 38 classifications.
- Current proposed coverage: 40/102 modules; 1,520 module-capability classifications across the four batches.
- Remaining scope: mod_41–mod_102. Product/domain, architecture, security/privacy and specialist approvals remain pending.

**Disposition:** Batch 04 extends proposed coverage only. WP07-R005 remains Open; no mapping is approved for implementation or release planning.


## 5. WP-07 proposed module-level traceability — Batch 05

| Batch | Module coverage | Proposed classifications | Status |
|---|---|---:|---|
| 05 | mod_41–mod_50 | 380 (10 × 38) | Complete proposed mapping; review pending |

Batch 05 adds ten module rows to the compact 38-capability classification set. See `docs/platform/11-module-to-capability-traceability-batch-05.md` for the full R/O/C/N partitions and module-specific rationale. Coverage after this batch: 50/102 modules (1,900 proposed classifications). The mapping remains provisional; WP07-R005 stays Open until all 102 rows and required reviews are complete.


## 6. WP-07 proposed module-level traceability — Batch 06

| Batch | Module coverage | Proposed classifications | Status |
|---|---|---:|---|
| 06 | mod_51–mod_60 | 380 (10 × 38) | Complete proposed mapping; review pending |

See `docs/platform/12-module-to-capability-traceability-batch-06.md` for the full R/O/C/N partitions and module-specific rationale. Cumulative coverage after this batch: 60/102 modules (2,280 proposed classifications). WP07-R005 remains Open pending all module mappings and reviews.


## 5. WP-07 proposed module-level classifications — Batch 07 (mod_61–mod_70)

| Module | Required (R) | Optional (O) | Conditional (C) | Not applicable (N) |
|---|---|---|---|---|
| mod_61 Fisheries & Poultry Manager | 02, 03, 09, 10, 12, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 06, 27, 33, 35 | 05, 08, 11, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 38 |
| mod_62 Family Emergency Contact Manager | 02, 03, 08, 09, 10, 16, 17, 18, 28, 34, 36, 37 | 01, 07, 19, 29, 31, 32 | 27, 33, 35 | 04, 05, 06, 11, 12, 13, 14, 15, 20, 21, 22, 23, 24, 25, 26, 30, 38 |
| mod_63 Family Document Vault | 02, 03, 08, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 31, 32 | 05, 06, 22, 25, 27, 33 | 09, 11, 12, 14, 15, 20, 21, 23, 24, 26, 28, 29, 30, 35, 38 |
| mod_64 Household Maintenance Manager | 02, 03, 09, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 31, 32 | 27, 33, 35 | 05, 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 38 |
| mod_65 Home Inventory Manager | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 07, 19, 31, 32 | 05, 06, 08, 09, 27, 33, 35 | 04, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 38 |
| mod_66 Family Task & Responsibility Manager | 02, 03, 08, 09, 10, 16, 17, 18, 34, 36, 37 | 01, 07, 19, 20, 29, 31, 32 | 27, 33, 35 | 04, 05, 06, 11, 12, 13, 14, 15, 21, 22, 23, 24, 25, 26, 28, 30, 38 |
| mod_67 Travel & Journey Planner | 02, 03, 10, 12, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 29, 30, 31, 32 | 09, 20, 27, 33, 35 | 05, 06, 08, 11, 14, 15, 21, 22, 23, 24, 25, 26, 28, 38 |
| mod_68 Personal Goal & Habit Tracker | 02, 03, 09, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 20, 29, 31, 32 | 27, 33 | 05, 06, 08, 11, 12, 13, 14, 15, 21, 22, 23, 24, 25, 26, 28, 30, 35, 38 |
| mod_69 Birthday, Anniversary & Occasion Manager | 02, 03, 09, 10, 16, 17, 18, 34, 36, 37 | 01, 07, 19, 29, 31, 32 | 27, 33 | 04, 05, 06, 08, 11, 12, 13, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 35, 38 |
| mod_70 Personal Loan & Debt Manager | 02, 03, 09, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 31, 32 | 11, 26, 27, 33, 35 | 05, 06, 08, 12, 14, 15, 20, 21, 22, 23, 24, 25, 28, 29, 30, 38 |

## 6. Batch 07 rationale and review boundaries

### mod_61 — Fisheries & Poultry Manager
Capabilities 02/03/10/16/17/18/34/36/37 are baseline controls. Local reminders support husbandry schedules; location is useful for local context but must be user-selected. OCR/import and remote alerts/risk signals remain optional or gated; no veterinary diagnosis or treatment prescription.

### mod_62 — Family Emergency Contact Manager
Family access controls, local reminders and a dedicated emergency-alert workflow are core. Remote delivery is conditional on channel/provider approval and recipient consent; delivery states must distinguish queued, accepted and delivered. Never imply dispatch or guaranteed response.

### mod_63 — Family Document Vault
Encrypted storage, controlled grants and privacy lifecycle are core. Search is limited to authorised metadata. OCR and PDF export are conditional on user request; authenticity and DigiLocker adapters are separate, gated services. Revoke server access and disclose limitations of previously downloaded/offline copies.

### mod_64 — Household Maintenance Manager
Local maintenance records and reminders are core. AI explanations, speech and search are optional; remote notification, data exchange and fraud signals are gated. Never provide hazardous electrical/gas/structural repair instructions or certify work.

### mod_65 — Home Inventory Manager
Inventory records need secure local persistence, privacy controls and export/deletion. Search and dashboard summaries are optional. Document/PDF, OCR, family sharing, reminders, remote delivery, import/export and risk flags apply only when explicitly enabled; value estimates are not appraisals.

### mod_66 — Family Task & Responsibility Manager
Task assignment requires explicit family grants and local reminder scheduling. Task automation is optional and must remain user-confirmed; remote notifications and data exchange are conditional. Completion is an attributed user report, not proof of work.

### mod_67 — Travel & Journey Planner
Destination discovery and itinerary planning use user-selected location/region and search. AI guidance is optional; voice workflow and dashboard summaries are optional. Booking/provider notifications, import/export and risk signals are gated; no booking or travel status is claimed without provider confirmation.

### mod_68 — Personal Goal & Habit Tracker
Private goal/habit records require offline support, secure storage, privacy rights and accessible interaction. Reminders are core; AI coaching, task automation and dashboard summaries are optional. Remote delivery/import-export are conditional; no health diagnosis or coercive family monitoring.

### mod_69 — Birthday, Anniversary & Occasion Manager
Occasion dates and reminder scheduling are core; contact sharing is only with explicit grants. Voice and dashboard features are optional. Remote delivery and data import/export are conditional; message preparation does not send messages automatically.

### mod_70 — Personal Loan & Debt Manager
Private debt records, scenario calculations and due-date reminders require secure local data, privacy and offline support. AI explanations and search are optional; remote reminders/import-export are gated. Payment adapters are conditional only for a separately authorised payment workflow; no credit scoring, lender access or automatic repayment.

All ten rows classify the 38 capability IDs exactly once. These proposed relationships do not establish implementation, release inclusion, provider availability or approval. Product/domain, architecture, security/privacy and specialist review remain pending.


## 7. WP-07 proposed module-level traceability — Batch 08 (mod_71–mod_80)

| Batch | Module coverage | Proposed classifications | Status |
|---|---|---:|---|
| 08 | mod_71–mod_80 | 380 (10 × 38) | Complete proposed mapping; review pending |

See `docs/platform/14-module-to-capability-traceability-batch-08.md` for full R/O/C/N partitions and module-specific rationale. Cumulative coverage after this batch: 80/102 modules (3,040 proposed classifications). WP07-R005 remains Open pending all module mappings and reviews.


## 8. WP-07 proposed module-level traceability — Batch 09 (mod_81–mod_90)

| Batch | Module coverage | Proposed classifications | Status |
|---|---|---:|---|
| 09 | mod_81–mod_90 | 380 (10 × 38) | Complete proposed mapping; review pending |

See `docs/platform/15-module-to-capability-traceability-batch-09.md` for full R/O/C/N partitions and module-specific rationale. Cumulative coverage after this batch: 90/102 modules (3,420 proposed classifications). WP07-R005 remains Open pending all module mappings and reviews.


## 9. WP-07 proposed module-level traceability — Batch 10 (mod_91–mod_100)

| Batch | Module coverage | Proposed classifications | Status |
|---|---|---:|---|
| 10 | mod_91–mod_100 | 380 (10 × 38) | Complete proposed mapping; review pending |

See `docs/platform/16-module-to-capability-traceability-batch-10.md` for full R/O/C/N partitions and module-specific rationale. Cumulative coverage after this batch: 100/102 modules (3,800 proposed classifications). WP07-R005 remains Open pending all module mappings and reviews.


## 10. WP-07 proposed module-level traceability — Batch 11 (mod_101–mod_102)

| Batch | Module coverage | Proposed classifications | Status |
|---|---|---:|---|
| 11 | mod_101–mod_102 | 76 (2 × 38) | Complete proposed mapping; review pending |

See `docs/platform/17-module-to-capability-traceability-batch-11.md` for full R/O/C/N partitions and module-specific rationale. Cumulative coverage: 102/102 modules (3,876 proposed classifications across eleven batches). WP07-R005 remains Open pending independent review and evidence acceptance.


## 11. WP-07 final structural reconciliation audit

The final structural audit checked all eleven batch documents against the canonical module catalogue and 38-capability register. It verified 102 unique module IDs with no missing or duplicate rows; each row contains exactly 38 distinct capability IDs, with no overlap or omission across Required, Optional, Conditional and Not applicable. Six module labels that differed from the canonical catalogue were corrected in their source batch documents. The module specification tracker now records the proposed mapping batch for every module.

This is a structural and naming reconciliation, not a semantic approval of each classification. Capability contracts, module dependencies, source evidence, owners, specialist review, security/privacy review, acceptance tests and release decisions remain subject to their respective gates. WP07-R005 remains Open until independent review and evidence acceptance.


## 12. WP-07 R4 Critical semantic review — Wave A

First-pass semantic review covered mod_02, mod_03, mod_16, mod_19 and mod_28. Proposed classification refinements were made where optional/conditional capabilities were not justified by current module scope: capability 35 is Not applicable for mod_02, mod_03 and mod_28; capabilities 23 and 24 are Not applicable for mod_16; capabilities 22, 24 and 25 are Not applicable for mod_19. Updated source rows remain complete 38-ID partitions. See `docs/governance/53-wp-07-r4-critical-semantic-review-wave-a.md`. Independent domain, security/privacy and specialist approval remains pending; WP07-R005 and new findings WP07-R082–R084 remain Open.


## 13. WP-07 R4 Critical semantic review — Wave B

First-pass semantic review covered mod_29, mod_32, mod_36, mod_55 and mod_63. Unsupported current-scope assignments were refined: mod_29 — 21/22/24/25/35 N; mod_32 — 06/21/22/24/25/35 N; mod_36 — 06/21/22/24/25/35 N; mod_55 — 06/27/35 N; mod_63 — 22/25 N. Conditional capabilities remain only where the module has a bounded workflow and explicit gate. All five rows retain 38 unique IDs. See `docs/governance/54-wp-07-r4-critical-semantic-review-wave-b.md`. Independent domain, security/privacy and specialist approval remains pending; WP07-R005 and WP07-R085–R089 remain Open.


## 14. WP-07 R4 Critical semantic review — Wave C

First-pass semantic review covered mod_70, mod_72, mod_81, mod_82, mod_83, mod_84, mod_85, mod_90, mod_100 and mod_102. Proposed refinements: mod_70 — 11/26/35 N; mod_72 — 21/35 N; mod_81 — 08 R and 35 N; mod_82 — 35 N; mod_83 — 22/25 N; mod_84 — 22/25/35 N; mod_85 — 22/24/25/35 N; mod_90 — 22/24/25/35 N; mod_100 — 06/33/35 N; mod_102 — 21/23/24/25 N. All ten rows retain 38 unique capability IDs. See `docs/governance/55-wp-07-r4-critical-semantic-review-wave-c.md`. Independent specialist and security/privacy approval remains pending; WP07-R005 and WP07-R090–R099 remain Open.
