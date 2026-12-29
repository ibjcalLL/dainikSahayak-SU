# Architecture Decision Register

This register records decisions and proposals for Dainik Sahayak Supreme Ultra. A planning approval does not automatically approve implementation details.

## ADR-001 — Product identity and integrated experience

- **Status:** Approved
- **Decision:** Build Dainik Sahayak | Daily Helper as one integrated digital assistance platform, with one user account and many independent services.
- **Rationale:** Users should reach everyday services through one coherent experience rather than a collection of unrelated apps.
- **Consequences:** Shared identity, navigation, permissions, design system and service discovery are platform concerns.

## ADR-002 — Expanded planning scope

- **Status:** Approved for planning; subject to detailed review
- **Decision:** Plan for 102 service modules (mod_01–mod_102) and 38 shared platform capabilities.
- **Rationale:** Establish the intended expansion envelope.
- **Consequences:** Preserve stable IDs. Review duplication, dependencies, feasibility, safety, legal requirements and release priority before implementation.

## ADR-003 — Android-first with web compatibility

- **Status:** Approved
- **Decision:** Prioritise Android delivery while designing shared backend, contracts and reusable packages for a responsive web client.
- **Rationale:** Support Android-first launch without forcing a separate backend rebuild for web.
- **Consequences:** Validate browser and Android-specific UX, storage, permissions and notifications separately.

## ADR-004 — Dainik Sahayak AI Mitra

- **Status:** Approved as a product requirement
- **Decision:** Include a first-class multilingual voice-and-text assistant for onboarding, training, navigation, contextual help and guided workflows.
- **Rationale:** Reduce digital-literacy barriers and unify access to the service catalogue.
- **Consequences:** AI must respect permissions, disclose uncertainty and obtain confirmation for consequential actions. Provider and model choices remain open.

## ADR-005 — Offline-first essential workflows

- **Status:** Approved as a product requirement
- **Decision:** Essential supported functions should remain useful offline, with safe synchronisation when connectivity returns.
- **Rationale:** Provide resilience on unreliable or expensive networks.
- **Consequences:** Each feature needs an explicit offline classification, local data policy and conflict strategy. Online-required provider actions must be clearly identified.

## ADR-006 — Multilingual experience

- **Status:** Approved as a product requirement
- **Decision:** Plan Bengali, Banglish, Hindi, Hinglish and English experiences.
- **Rationale:** Serve users with different language and script preferences.
- **Consequences:** Define locale, transliteration, speech recognition, text-to-speech, fallback and script-rendering tests.

## ADR-007 — Village Products marketplace rollout

- **Status:** Approved
- **Decision:** Use a staged rollout: (1) domestic marketplace, (2) international storefront and overseas discovery, (3) international payments and shipping, (4) export compliance, customs and returns, (5) global wholesale and marketplace expansion.
- **Rationale:** Validate domestic operations before taking on cross-border complexity.
- **Consequences:** Each phase has independent legal, operational, trust and readiness gates.

## ADR-008 — Candidate technology stack

- **Status:** Proposed; not locked
- **Decision under evaluation:** React + TypeScript + Vite, Capacitor candidate for Android, Python + FastAPI, PostgreSQL, SQLite on Android, IndexedDB on web, OpenAPI and GitHub Actions.
- **Rationale:** A practical shared-client and API-first starting point.
- **Consequences:** Validate with a proof of concept, including accessibility, native integrations, offline sync, performance, security and maintainability before locking.

## ADR-009 — Modular delivery and release scope

- **Status:** Approved as delivery principle
- **Decision:** Develop modules in dependency-aware, independently reviewable PRs and release batches; do not force a fixed PR count or ship all 102 modules in the first stable release.
- **Rationale:** Reduce integration risk and preserve quality.
- **Consequences:** Maintain a dependency matrix, acceptance criteria, automated checks and explicit release gates.


## ADR-010 — Shared API and event contract governance

- **Status:** Proposed; architecture review required
- **Decision under evaluation:** Adopt the versioned contract inventory, owner boundaries, REST/JSON conventions, idempotent command lifecycle, at-least-once event semantics and contract approval lifecycle in `docs/platform/03-shared-api-and-event-contract-standards.md`.
- **Rationale:** Establish consistent cross-module integration without direct database coupling or ambiguous retry/confirmation behaviour.
- **Consequences:** Contract registry tooling, transport, authentication model, numeric SLOs and accountable owners remain open. No runtime is implied.

## ADR-011 — Shared capability responsibility boundaries

- **Status:** Proposed; product and architecture review required
- **Decision under evaluation:** Separate reminder scheduling (capability 09) from channel delivery (27); separate payment experience/policy (11) from the technical UPI adapter (26); and define distinct responsibilities for AI Mitra voice interaction (01), Q&A (04), speech adapters (07) and workflow command routing (29).
- **Rationale:** Avoid duplicate ownership, overlapping implementations and unclear module contracts.
- **Consequences:** The proposed boundaries in the shared contract standards must be validated against capability owners and pilot specifications before approval.

## ADR-012 — External provider eligibility gate

- **Status:** Proposed governance requirement
- **Decision under evaluation:** No external provider integration may enter sandbox or production use without recorded eligibility, official documentation, legal/privacy review, security approval, consent design, operational fallback and named accountable owners.
- **Rationale:** Prevent unsupported assumptions about access to regulated, government, payment, identity, health and communication systems.
- **Consequences:** Provider status and evidence must be maintained in `docs/platform/04-external-provider-eligibility-and-integration-register.md`. Provider names and access remain unapproved until evidence exists.


## ADR-013 — Evidence-gated technical stack approval

- **Status:** Proposed; architecture and engineering review required
- **Decision under evaluation:** Do not lock ADR-008 candidate technologies until a bounded cross-client proof of concept has been executed, its evidence dossier reviewed, and functional, offline/data-integrity, security/privacy, accessibility/localisation and reproducibility gates passed.
- **Rationale:** A technology choice must be supported by measurable evidence from the intended Android-first, web-compatible and offline-capable product context.
- **Consequences:** POC scope, target devices/browsers, thresholds, ownership and evidence retention must be agreed before execution. A POC pass does not imply production security certification, legal approval, scale readiness or release approval. ADR-008 must record Approved, Approved with conditions, Rejected or Superseded only after authorised review.
- **Related document:** `docs/architecture/11-stable-release-technical-proof-of-concept-plan.md`


## ADR-014 — Bounded technical POC scope and execution authorisation

- **Status:** Proposed; product, engineering, security and architecture approval required
- **Decision under evaluation:** Reconcile the technical POC into one core synthetic task vertical slice, with file/camera and microphone/speech experiments treated as separately gated optional spikes. Use a local demo navigation fixture rather than claiming a production service-catalogue API. Keep AI Mitra read-only by default; enable a reversible write tool only after exact-payload confirmation and backend authorisation tests pass.
- **Rationale:** Keep the first experiment bounded, reproducible and independently testable while preventing optional device capabilities or AI write behaviour from expanding the core scope.
- **Consequences:** Task lifecycle, tombstone/retention, conflict resolution, account-switch/logout, API/idempotency/cursor semantics, target matrix, thresholds, owners and evidence controls must be decided before execution. The execution authorisation record must be completed and signed before implementation begins. ADR-008 remains Proposed until POC evidence is reviewed.
- **Related documents:** `docs/governance/15-wp-04-technical-poc-architecture-review.md`, `docs/governance/16-wp-04-poc-architecture-decision-checklist.md`, `docs/governance/17-poc-execution-authorisation-template.md`


## ADR-015 — Trust-first Android experience, compatibility and least-privilege permissions

- **Status:** Approved as an architecture and product requirement
- **Decision:** Retain the existing React + TypeScript + Vite + Capacitor Android client rather than requiring a wholesale Kotlin/Jetpack Compose rewrite. Set Android 12 (API 31) as the minimum supported OS. Adopt a clarity-first, accessible, multilingual unified experience and contextual least-privilege permission policy. Keep `INTERNET` and the already-declared `RECORD_AUDIO` permission; add `POST_NOTIFICATIONS` and `CAMERA` only with their implemented feature flows; prefer Android Photo Picker/Storage Access Framework over broad `READ_MEDIA_IMAGES` access.
- **Rationale:** Preserve the existing shared client and 140-capability delivery investment while meeting Android platform needs and reducing unnecessary access, user friction and privacy risk.
- **Consequences:** Native Kotlin components remain selective, evidence-backed adapters rather than a mandatory rewrite. Permission denial/revocation, Android 12+ compatibility, offline/error states, accessibility, secure local data, user-controlled notifications and explicit voice activation require implementation and tests. This decision does not claim those flows are complete. The detailed policy and adoption gates are in `docs/architecture/18-trust-first-android-experience-and-permission-policy.md`.
