# Master System Architecture

- **Project:** Dainik Sahayak | Daily Helper
- **Edition:** Supreme Ultra
- **Document status:** Approved planning baseline; detailed design and validation remain in progress
- **Architecture posture:** Android-first, web-compatible, modular, API-first and offline-aware

## 1. Purpose

Define the system boundaries and architectural principles for a single integrated digital assistance platform serving individuals, families, students, employees, shopkeepers, farmers, artisans and communities.

The product promise is: **one app, one account, one intelligent assistant, many independent services.**

This document is a system-level baseline. It is not a complete implementation specification, and it does not mean that any application feature has already been built.

## 2. Approved scope baseline

| Area | Planning baseline | Qualification |
|---|---:|---|
| Service modules | 102 (mod_01–mod_102) | Approved for planning; detailed review required |
| Shared platform capabilities | 38 | Approved for planning; dependencies and feasibility to be reviewed |
| Primary launch client | Android | Android-first |
| Additional client | Web | Shared backend and reusable core; responsive web UX required |
| Languages | Bengali, Banglish, Hindi, Hinglish, English | Exact locale, script and transliteration rules to be specified |
| Assistant | Dainik Sahayak AI Mitra | Voice and text; permission-aware and transparent |
| Operating modes | Online and offline | Capability-specific offline guarantees |
| Marketplace | Village Products | Domestic first, then staged international expansion |

The original mod_01–mod_61 catalogue must be transcribed from the approved source material without changing IDs or names. Proposed mod_62–mod_102 entries must also be reconciled against the master catalogue before detailed specifications are frozen.

## 3. Product and architecture principles

1. **Standalone user experience:** built-in utilities and workflows should be usable without requiring users to navigate unrelated apps.
2. **Honest external dependency model:** external providers remain necessary for certain live data, payments, identity/document verification, government services, communications, logistics and international commerce.
3. **Offline-first for essential workflows:** local reads and supported writes continue offline; synchronisation is explicit, observable and recoverable.
4. **One platform, modular services:** each service has clear ownership, contracts, permissions, data boundaries and tests.
5. **Shared foundation, multiple clients:** Android and web share APIs, domain rules, validation contracts and design tokens where appropriate.
6. **Privacy and security by design:** collect the minimum data, explain its use, enforce access controls and provide user controls.
7. **Accessible and multilingual:** support language choice, readable layouts, assistive technologies and different levels of digital literacy.
8. **AI with boundaries:** assistant suggestions are distinguishable from verified facts; sensitive actions require user confirmation.
9. **Progressive delivery:** architecture scope does not imply all modules belong in the first stable release.
10. **Provider independence:** integrate external AI, payment, messaging and other providers through adapters so providers can be changed without rewriting domain workflows.

## 4. Logical system context

```mermaid
flowchart TB
  U[People and organisations]
  subgraph Clients[Client applications]
    A[Android application]
    W[Responsive web application]
  end
  subgraph Core[Shared platform services]
    API[API and identity boundary]
    MOD[Service module layer]
    AI[Dainik Sahayak AI Mitra]
    DOC[Document and media services]
    VOICE[Voice and language services]
    WF[Workflow and automation engine]
    OFF[Offline sync and conflict handling]
    NOTIF[Notification engine]
    PRIV[Privacy, consent and audit]
  end
  DB[(Platform data stores)]
  EXT[Authorised external providers]
  U --> A
  U --> W
  A --> API
  W --> API
  API --> MOD
  API --> AI
  MOD --> DOC
  MOD --> WF
  MOD --> NOTIF
  MOD --> PRIV
  AI --> VOICE
  API --> DB
  OFF <--> DB
  MOD <--> EXT
  AI <--> EXT
```

This is a logical view, not a deployment topology. Physical services may be combined initially and separated later when scale, security or operational needs justify it.

## 5. Proposed logical layers

### 5.1 Client layer

- Android application: touch-first, native device integration where required, local database and background synchronisation subject to OS permissions.
- Web application: responsive layouts, keyboard navigation, browser storage and web-compatible notifications where supported.
- Shared packages: design tokens, API client, domain types, validation contracts, language utilities and reusable UI components.

### 5.2 API and identity boundary

- Versioned API contracts.
- Authentication and session management.
- Authorisation checks on every protected resource.
- Rate limiting, input validation and abuse protection.
- Consistent error, pagination and idempotency conventions.
- API documentation generated from reviewed contracts.

### 5.3 Domain and module layer

Each service module should define:
- Stable module ID and catalogue metadata.
- User roles and permission requirements.
- Inputs, validation and outputs.
- Domain rules and workflow states.
- Data ownership and retention requirements.
- External dependencies and offline capability.
- Audit events, failure modes and acceptance tests.

Different module types (calculator, document workflow, marketplace, reminder, directory, etc.) may use different internal patterns. Do not force all services into one generic implementation template.

### 5.4 Shared platform layer

Shared services include AI, voice, language, document/OCR, workflow automation, search, notifications, family sharing, payments adapters, privacy, audit, backup, monitoring and administration. The numbered 38-capability catalogue is maintained separately and must remain traceable.

### 5.5 Data layer

Use domain ownership and explicit data boundaries. Candidate server-side PostgreSQL is the recommended starting point. Local persistence is expected to use SQLite on Android and IndexedDB on web, subject to proof-of-concept validation.

Sensitive records require encryption, access controls, retention rules and auditable sharing. Public marketplace data must be separated from private user and family records.

### 5.6 Integration layer

Use adapters for external services. Every integration must document provider, permitted use, consent, credentials handling, availability, cost, data exchanged, error handling and fallback behaviour. Do not assume an API or government integration is available until its eligibility and terms are verified.

## 6. Dainik Sahayak AI Mitra

AI Mitra is the primary conversational interface across modules, not a substitute for module-level validation or authorisation.

Required capabilities:
- Voice and text interaction.
- Bengali, Banglish, Hindi, Hinglish and English support.
- Onboarding and progressive user training.
- Navigation and contextual help.
- Step-by-step workflow guidance.
- User-approved preferences and memory controls.
- Clear disclosure of AI-generated content and uncertainty.
- Explicit confirmation for payments, submissions, sharing, deletion and other consequential actions.
- Safe hand-off when a human professional or official provider is required.

AI Mitra must not bypass backend permissions, fabricate transaction outcomes, silently submit forms, or present legal, medical or financial outputs as professional determinations.

## 7. Offline and synchronisation model

Classify each feature as:
- **Offline-capable:** core operation works locally.
- **Offline-assisted:** drafts, cached data or queued changes are available; completion may require connectivity.
- **Online-required:** depends on live provider data, remote verification, payment, messaging or marketplace services.

Synchronisation requirements:
- Durable local change queue.
- Stable client-generated operation identifiers.
- Retry with backoff and duplicate-submission protection.
- Server-authoritative validation for protected actions.
- Explicit conflict detection and resolution rules.
- Visible pending, synced, failed and conflict states.
- No silent overwriting of user data.

## 8. Security, privacy and trust

Minimum design requirements:
- Least-privilege access and role-based/resource-level authorisation.
- Secure transport and encryption at rest where supported.
- Secure credential and key management.
- Consent and permission explanations in plain language.
- Audit trails for sensitive access and actions.
- User data export and deletion workflows.
- Backup, restore and disaster-recovery planning.
- Abuse prevention, fraud signals and incident response.
- Separation of private documents from public profile and marketplace data.
- Clear pricing, subscription status and payment receipts.

Threat modelling and jurisdiction-specific legal review are required before production release.

## 9. Proposed technology direction (not yet locked)

| Concern | Current recommendation | Validation required |
|---|---|---|
| Web client | React + TypeScript + Vite | Accessibility, performance, maintainability |
| Android delivery | Capacitor candidate | Native APIs, background work, offline storage, distribution |
| Backend | Python + FastAPI | API performance, security and operational fit |
| Server database | PostgreSQL | Schema, backup, migration and scale |
| Android local store | SQLite | Encryption, migrations and sync behaviour |
| Web local store | IndexedDB | Browser support, quota and recovery |
| API contract | OpenAPI | Versioning and compatibility |
| Testing | Vitest, Playwright, Pytest | Coverage and CI execution |
| CI | GitHub Actions | Secure workflows and release controls |

The stack is a proposal until a documented proof of concept and architecture decision record approve it.

## 10. Release strategy

- Architecture baseline and documentation.
- Repository and technical proof of concept.
- Development preview and internal alpha.
- Prioritised stable release with selected high-value modules.
- Beta, security review and operational readiness.
- Stable Release 1.0.
- Advanced releases and Supreme Ultra expansion.
- International marketplace phases only after domestic readiness and compliance gates.

All 102 modules are not assumed to be part of the first stable release.

## 11. Village Products international rollout

Preserve the approved sequence:
1. Phase 1 — Domestic artisan marketplace.
2. Phase 2 — International storefront and overseas customer discovery.
3. Phase 3 — International payments and shipping.
4. Phase 4 — Export compliance, customs and returns.
5. Phase 5 — Global wholesale and marketplace expansion.

Each phase requires readiness checks for artisan verification, product authenticity/provenance, fair pricing, fulfilment, consumer protection, payment disputes, tax and export obligations.

## 12. Architecture quality attributes

| Attribute | Required outcome |
|---|---|
| Reliability | Graceful failure and recoverable workflows |
| Security | Least privilege, secure storage and auditable actions |
| Privacy | Purpose limitation, consent and user control |
| Accessibility | Usable across ability, age and language differences |
| Offline resilience | Local capability and safe synchronisation |
| Maintainability | Modular contracts and automated tests |
| Extensibility | New modules and providers without destabilising core |
| Observability | Structured logs, metrics, traces and service health |
| Performance | Responsive interactions on constrained devices/networks |
| Portability | Avoid unnecessary provider lock-in |

## 13. Open architecture decisions

The following remain open until detailed review:
- Exact catalogue names and specifications for all mod_01–mod_102.
- Final mapping and acceptance criteria for all 38 shared capabilities.
- Modular monolith versus independently deployed services at launch.
- Authentication provider and account recovery model.
- AI provider strategy and feasibility of on-device models.
- Supported offline data scope and encryption approach.
- Payment, government, identity, messaging and logistics provider eligibility.
- Data residency, retention and applicable legal requirements.
- Hosting, monitoring, backup and recovery targets.
- Stable Release module selection and subscription entitlements.

## 14. Definition of architecture readiness

Architecture is ready for implementation only when:
- The master catalogue and capability register are reconciled.
- Module dependencies and ownership are documented.
- Key data flows and threat models are reviewed.
- API and data contracts are versioned.
- Offline behaviour and conflict rules are specified.
- The technology proof of concept passes agreed tests.
- Release scope, acceptance criteria and operational responsibilities are approved.
