# Platform Ownership and Responsibility Matrix

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-03 — Shared capability ownership
- Version: 0.1
- Status: Draft / provisional; review pending
- Important: Dr. Patitpaban Pal is the named application/programme owner across all platform domains. Specialist platform role-holders, independent reviewers and operational deputies are not thereby appointed. This document does not authorise implementation, provider access or release.

## Application-wide accountable ownership

Dr. Patitpaban Pal is the named application owner and accountable owner for all 38 shared capabilities and all 102 service modules (140 total). This includes overall product/design direction, design authority, editorial/content ownership, approval of ordinary product-content changes and permission-governance ownership. Module and capability-specific engineering delivery, privileged operational access, specialist security/privacy/legal reviews and independent acceptance remain governed by least privilege and their separate review requirements. This ownership assignment does not grant automatic access to user data, provider credentials or production secrets and does not waive independent controls.

## 1. Ownership principles

1. Each shared capability has one accountable platform-domain role.
2. Module product/domain owners retain ownership of module business rules, data meaning, permissions, user outcomes and acceptance criteria.
3. Platform owners own reusable service contracts, security controls, compatibility, reliability and operations—not module data.
4. Specialist security, privacy, legal, clinical, financial, accessibility and language review remains independent where required.
5. Support/admin access is limited to operational metadata by default; private content requires an authorised, audited exception.
6. The named application owner is Dr. Patitpaban Pal across all platform domains. Specialist platform role-holders and deputies remain Unassigned until separately appointed.

## 2. Platform domain ownership

| Platform domain | Capability IDs | Accountable platform role | Named application owner | Responsible delivery roles | Consulted / independent review | Operational responsibility |
|---|---|---|---|---|---|
| AI Mitra and speech | 01, 04, 07, 29 | AI Platform Owner | Dr. Patitpaban Pal | AI/application and speech engineering | Module owners, privacy/security, language and accessibility reviewers | Model/provider configuration, tool registry, safety evaluation, speech adapter health and disable switch |
| Experience, localisation and accessibility | 02, 16, 19 | Product Experience Owner | Dr. Patitpaban Pal | UX/design system, frontend and localisation engineering | Module owners, native-language reviewers, accessibility specialist, user research | Design system, locale catalogue, accessibility standards and dashboard shell |
| Discovery and search | 12, 13 | Discovery Platform Owner | Dr. Patitpaban Pal | Search/geospatial engineering | Module owners, privacy/security, data governance | Index freshness, permission filtering, location precision, cache expiry and deletion propagation |
| Offline, client data and sync | 03, 10, 34 | Client Data & Sync Owner | Dr. Patitpaban Pal | Android/web client and data engineering | Module owners, security/key management, privacy, QA | Local persistence, encryption integration, durable queue, conflict/recovery, bandwidth budgets |
| Document intelligence and rendering | 05, 06 | Document Platform Owner | Dr. Patitpaban Pal | Document/OCR engineering | Module owners, privacy/security, accessibility, legal as needed | Templates, OCR quality/retention, file validation and export pipeline |
| Identity, family access and consent | 08 | Identity & Access Owner | Dr. Patitpaban Pal | Identity/backend engineering | Module owners, privacy/legal, safeguarding specialist | Invitations, record-level grants, consent, revocation, session controls and access audit |
| Reminder scheduling and notification delivery | 09, 27, 28 | Notification & Safety Owner | Dr. Patitpaban Pal | Scheduling and channel-adapter engineering | Source-module owners, privacy/security, safeguarding/emergency-safety reviewer | Local scheduler, channel routing, delivery receipts, retries, opt-outs and emergency-flow limits |
| Privacy rights and lifecycle | 17 | Privacy Platform Owner | Dr. Patitpaban Pal | Privacy workflow and data engineering | Data owners, legal/privacy counsel, security | Export/deletion orchestration, retention/hold policy and request evidence |
| Architecture and extensibility | 14, 15, 18, 20 | Platform Architecture Owner | Dr. Patitpaban Pal | Architecture and workflow engineering | Module owners, security, operations, product | Module registry, contracts, orchestration, plugin sandbox/revocation and ADRs |
| Forms and workflow assistance | 21 | Forms Platform Owner | Dr. Patitpaban Pal | Forms/workflow engineering | Module owners, privacy/security, accessibility, legal as applicable | Schema registry, provenance, autofill scope, preview and submission boundary |
| Trust, verification and government adapters | 22, 24, 25 | Trust & Government Integration Owner | Dr. Patitpaban Pal | Integration engineering | Legal/regulatory, privacy/security, agency/provider owners, modules | Eligibility, authorisation, token lifecycle, evidence provenance and adapter suspension |
| eSign and signature evidence | 23 | Trust & Government Integration Owner | Dr. Patitpaban Pal | Signature integration engineering | Legal counsel, security, module owners | Signer/consent flow, document hash, provider receipt, validation and revocation |
| Payments | 11, 26 | Payments Platform Owner | Dr. Patitpaban Pal | Payment product/backend and adapter engineering | Finance/compliance, security, legal, commerce modules | Merchant onboarding, payment intents, signed callbacks, reconciliation, refunds and incidents |
| Recommendations and personalisation | 30 | Personalisation Platform Owner | Dr. Patitpaban Pal | Data/product engineering | Product owners, privacy, fairness reviewer | Purpose-bound signals, explanations, opt-out, model/version review and retention |
| Feedback, helpdesk and support | 31, 32 | Trust & Support Operations Owner | Dr. Patitpaban Pal | Support product/backend and moderation operations | Module owners, privacy/security, consumer protection | Case lifecycle, redaction, attachment consent, moderation and escalation |
| Data import/export | 33 | Data Exchange Platform Owner | Dr. Patitpaban Pal | Import/export and file-processing engineering | Module data owners, privacy/security, records governance | Format allowlists, malware checks, preview, mapping, provenance and job recovery |
| Fraud/risk signals | 35 | Risk Governance Owner | Dr. Patitpaban Pal | Risk engineering/analyst function | Module owners, legal/compliance, privacy, fairness/appeal reviewer | Signal quality, human review, false-positive monitoring, appeals and kill switch |
| Backup and disaster recovery | 36 | Reliability & Recovery Owner | Dr. Patitpaban Pal | Infrastructure/SRE and data engineering | Data owners, security/key management, privacy | Backup isolation, integrity, restore drills, key recovery, RPO/RTO and expiry alignment |
| Service quality monitoring | 37 | Reliability & Observability Owner | Dr. Patitpaban Pal | SRE/operations engineering | Security/privacy, platform and module owners | SLOs, alerts, incident linkage, trace/log redaction and capacity |
| Admin/control plane | 38 | Platform Operations Owner | Dr. Patitpaban Pal | Admin-console and operations engineering | Security, privacy, compliance, moderation owners | RBAC/MFA, privileged access reviews, break-glass approval/audit and separation of duties |

## 3. Module versus platform responsibility

| Concern | Platform owner | Module owner |
|---|---|---|
| Identity and permissions | Authentication primitives, grant/consent APIs, enforcement hooks and audit mechanism | Record/action grants, business meaning and module access policy |
| Data and sync | Secure storage primitives, queue, idempotency, conflict framework and recovery tools | Domain schema, canonical record, merge semantics, retention and user correction |
| AI Mitra | Model adapter, retrieval/tool framework, safety controls and confirmation envelope | Allowed intents/actions, domain validation, exact payload and final business outcome |
| Documents/OCR | Capture, file validation, rendering and extraction infrastructure | Field mapping, accuracy threshold, user confirmation, source meaning and retention |
| Notifications | Scheduling/delivery infrastructure, channel consent and receipt states | Event meaning, schedule correctness, message sensitivity and acknowledgement |
| Payments | Payment intent/adapter, callback verification, reconciliation and refund primitives | Order/invoice state, price, fulfilment and user-visible order outcome |
| Government/legal/health | Secure provider adapter and provenance controls where authorised | Jurisdiction, content correctness, professional boundaries and final user decision |
| Marketplace trust | Moderation, support, risk and admin primitives | Seller/listing eligibility, authenticity evidence, order/dispute policy and appeal outcome |
| Privacy rights | Request orchestration, status and evidence framework | Locate/process records in the module domain, subject to lawful holds |
| Observability | Safe telemetry pipeline, access controls, SLO/incident framework | Domain error taxonomy and operational signals without private payloads |

## 4. RACI conventions

- **A — Accountable:** exactly one role owns the outcome.
- **R — Responsible:** performs design, implementation, testing or operation.
- **C — Consulted:** gives specialist/domain input.
- **I — Informed:** receives status and material changes.
- A module-level change normally has the module owner as A for business behaviour and the platform owner as A for the shared service contract. Record linked decisions for cross-boundary changes rather than assigning two A roles to one deliverable.
- Independent security/privacy/legal review cannot be waived by product delivery.

## 5. Minimum ownership record before implementation

Every capability must have a named accountable role-holder and deputy, contract owner, data steward, security/privacy reviewer, operational support route, provider owner where relevant, SLO, incident and rollback procedure, consumer list and compatibility evidence.

## 6. Open decisions

- The application owner for every platform domain is Dr. Patitpaban Pal. This assignment covers application/programme ownership and does not replace independent specialist review or specialist operational roles.

1. Assign actual people/teams and deputies to every role.
2. Decide whether domains should be combined/split after staffing and scale are known.
3. Confirm local-device versus hosted-service operational ownership.
4. Define RACI for shared changes across multiple modules and architecture decision authority.
5. Set capability-specific SLOs, support hours and incident severity.
6. Approve specialist review and escalation roster.
7. Reconcile roles with the final organisation and delivery structure.

**Disposition:** Named application owner: Dr. Patitpaban Pal for all 19 platform domains. Specialist platform role-holders, deputies and independent reviewers remain unassigned pending separate appointment; formal architecture, security/privacy and product review remain pending.


## 4. App ownership and development attribution

- **App Owner:** Dr. Patitpaban Pal
- **Developed by:** Owner

These are the project-level ownership and attribution labels supplied by the app owner. “Developed by: Owner” is retained verbatim as the requested attribution; it does not imply that separate engineering staff have been appointed. The named app owner is not automatically the independent security/privacy approver, QA lead, engineering lead or architecture reviewer. Those role assignments and acceptance records remain separately required under WP-08 gates P-02 and P-07.


## Application-owner sign-off record

- Date: 2026-12-28
- Application/programme owner: Dr. Patitpaban Pal
- Scope approved: all 38 SR-03 shared capabilities and all 102 SR-04 service modules (140 items total).
- Effect: application/programme owner sign-off only. This is not formal technical acceptance, does not waive any implementation, test, integration, security, privacy, domain or release evidence gate, and does not authorise external provider access or production release.
