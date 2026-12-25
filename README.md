# Dainik Sahayak Supreme Ultra

**Dainik Sahayak | Daily Helper** is a planned, multilingual, Android-first digital assistance platform with a web-compatible architecture.

Its product direction is: **one app, one account, one intelligent assistant, many independent services.**

## Approved planning baseline

- 102 planned service modules (mod_01–mod_102), subject to detailed specification, feasibility, safety, legal and release review.
- 38 shared platform capabilities.
- **Dainik Sahayak AI Mitra**: central voice-and-text assistant for onboarding, navigation, guided workflows, contextual help and accessibility.
- Android-first delivery with a shared backend and web-ready client architecture.
- Offline-first support for essential local workflows, with synchronisation when connectivity returns.
- Bengali, Banglish, Hindi, Hinglish and English language support.
- Privacy, consent, security, accessibility and transparent AI behaviour as platform-wide requirements.
- Village Products marketplace: domestic-first, followed by the approved five-phase international expansion.

These are approved architecture-planning requirements, not claims that the features are already implemented.

## Product principles

1. **Useful independently:** core local tools should not require unrelated apps or continuous connectivity.
2. **Honest about dependencies:** live information, payments, government services and shipping may require authorised external providers and internet access.
3. **User in control:** sensitive actions require clear explanations and appropriate confirmation.
4. **Offline-aware:** local changes are stored safely and synchronised with visible status and conflict handling.
5. **Modular:** services can be developed, tested, released and maintained independently behind shared platform contracts.
6. **Inclusive:** design for different levels of digital literacy, language, age and accessibility needs.
7. **Trustworthy:** explain data use, permissions, AI limitations, charges and completion status.

## Planned technical direction

The current recommended direction is a shared TypeScript client foundation for Android and web, a Python/FastAPI backend, PostgreSQL for server data, and platform-appropriate local storage (SQLite on Android and IndexedDB on web). Capacitor is a candidate Android delivery layer. These choices remain subject to architecture validation and a technical proof of concept before implementation.

## Repository map

The architecture and delivery documentation will be maintained under `docs/`. The repository will progressively add:

- `docs/architecture/` — system boundaries, decisions and technical architecture.
- `docs/product/` — product requirements and user journeys.
- `docs/modules/` — catalogue, specifications and dependency matrix.
- `docs/security/` — privacy, threat modelling and security requirements.
- `docs/ux/` — design system, screens and accessibility.
- `docs/quality/` — testing and acceptance strategy.
- `docs/delivery/` — roadmap, release policy and PR workflow.
- `apps/`, `backend/`, `packages/`, `modules/`, `platform/` — implementation areas to be introduced after the architecture baseline is reviewed.

## Project status

**Current phase: repository foundation and architecture planning.** No production application implementation is implied by this documentation.

## Working agreements

See [CONTRIBUTING.md](CONTRIBUTING.md) for documentation, review, security and pull-request conventions.
