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
