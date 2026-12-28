# Dainik Sahayak Supreme Ultra — Daily Helper

**Dainik Sahayak Supreme Ultra — Daily Helper** is a planned, multilingual, Android-first digital assistance platform with a web-compatible architecture.

- **Owner and Developer:** Dr. Patitpaban Pal
- **English app name:** Daily Helper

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

## Documentation

Start with the [documentation index](docs/README.md).

Key documents:
- [Master system architecture](docs/architecture/01-master-system-architecture.md)
- [Architecture decision register](docs/architecture/02-architecture-decision-register.md)
- [Master service module catalogue: mod_01–mod_102](docs/modules/01-master-service-module-catalogue.md)
- [Shared platform capability register: 38 capabilities](docs/platform/01-shared-platform-capability-register.md)

## Project status

**Current phase: WP-08 prototype implementation and Stable Release foundation hardening.** The repository contains a React/TypeScript web prototype under `apps/web/src/`, 102 module specification drafts, a committed Capacitor Android project and Gradle wrapper, and GitHub Actions workflows that build an unsigned debug APK. The prototype remains synthetic-data-oriented and does not implement all 102 planned service modules or an integrated production backend. A successful debug APK build is not a signed Stable Release or physical-device acceptance.

## Repository and security guidance

- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Support and issue guidance](SUPPORT.md)
- [WP-08 complementary file register](docs/delivery/25-wp-08-prototype-and-stable-release-complementary-file-register.md)

## Working agreements

See [CONTRIBUTING.md](CONTRIBUTING.md) for documentation, review, security and pull-request conventions.

## Repository participation

- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Pull request checklist](.github/PULL_REQUEST_TEMPLATE.md)


## Implementation workspaces

- [Web prototype and Android build guide](apps/web/README.md)
- [Generated Android native project and Gradle wrapper](apps/web/android/)
- [Backend API foundation](apps/api/README.md)
- [102-module API/data-policy catalogue requirements](apps/api/MODULE_CATALOG.md)
- [First Stable Release programme baseline — all 102 modules and 38 shared capabilities](docs/delivery/26-first-stable-release-program-baseline.md)
- [PostgreSQL schema migration](apps/api/db/migrations/0001_core_foundation.sql)
- [Backend API contract](apps/api/openapi.yaml)
- [Android debug APK checksum](docs/delivery/android-debug-apk-SHA256SUMS.txt)
- [Prototype and Stable Release complementary-file register](docs/delivery/25-wp-08-prototype-and-stable-release-complementary-file-register.md)

The current APK is an unsigned prototype/debug build. The API and database files are an initial engineering foundation, not a production Stable Release backend.
