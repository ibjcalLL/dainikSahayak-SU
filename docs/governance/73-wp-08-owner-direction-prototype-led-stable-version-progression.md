# WP-08 — Owner Direction: Prototype-Led Stable Version Progression

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Implementation readiness and delivery transition
- Date: 2026-12-26
- Status: Owner direction and bounded prototype-bootstrap authorisation recorded; independent gate approvals and execution evidence remain outstanding
- App Owner: Dr. Patitpaban Pal
- Developed by: Owner

## 1. Owner direction

The project owner has directed that, if needed, the team should build a functional prototype of the intended Stable Version. If that prototype functions successfully and passes the agreed acceptance criteria, its evidence should be used to seek approval to proceed to Stable Version development.

This replaces a narrow interpretation in which the task-management technical demo alone would be treated as the complete POC. The task workflow remains a technical harness for validating shared platform foundations; it is not, by itself, a representative Stable Version product prototype.

## 2. Required progression

1. Close the POC governance gates and formally select the Stable Release candidate scope.
2. Build a functional prototype containing the shared-platform technical harness and at least one representative, user-valued end-to-end workflow from the formally selected Stable candidate scope.
3. Use synthetic data and isolated test environments unless a separately approved, privacy-safe test arrangement explicitly permits otherwise.
4. Validate functionality, account isolation, offline durability, sync, conflict handling, idempotency, security, privacy, accessibility, localisation, performance and recovery against approved criteria.
5. Test on the selected physical Android device and required browser families recorded in the target matrix.
6. Produce a traceable evidence dossier tied to source commit, environment, test fixtures and artifact checksums.
7. Present results to the required authorities. Only an explicit recorded decision may authorise progression into Stable Version development.

A successful prototype is evidence for a decision; it does not automatically approve the Stable Version scope, production release, signing, public distribution or launch.

## 3. Selected physical and browser targets

The project owner selected:
- Physical Android device: **Redmi 13C 5G**.
- Browsers: **Google Chrome, Mozilla Firefox, Microsoft Edge and Safari**.

The exact Redmi hardware/RAM/storage variant and Android build/API level must be captured. For every browser, capture exact version, OS and device class. Safari testing must explicitly identify macOS Safari, iOS Safari or both. Chrome and Edge cover Chromium-family behaviour, Firefox covers Gecko, and Safari covers WebKit. Browser family selection is not proof of compatibility; all named targets require execution evidence.

See `docs/delivery/18-wp-08-poc-target-device-and-toolchain-compatibility-matrix.md`.

## 4. Scope guardrails

- Do not assume all 102 planned modules belong in the first Stable Version.
- Do not choose a Stable candidate module without the required scope decision.
- Keep payment, banking, government, DigiLocker, eSign, health and other external integrations out of the prototype unless separately authorised, technically verified and safely testable.
- Do not use real personal or financial data in the synthetic POC.
- Do not create GitHub Actions YAML before a clean-checkout local Android debug build succeeds. Android minSdk must be at least API 31 for the owner-selected Android 12+ support floor.
- Keep prototype, Stable Version development, production release and public launch as separate decisions.

## 5. Gate impact and current disposition

| Gate / item | Updated disposition |
|---|---|
| P-01 scope | Owner-approved Android 12+ lightweight/security-first direction recorded; exact representative workflow, exclusions and stop conditions still require formal scope approval |
| P-02 owners | Open; named accountable roles and independent reviewers required |
| P-03 targets | Redmi 13C 5G, Android 12/API 31+ floor and four browser families selected; exact OS/build/version inventory pending |
| P-04 stack | Open; compatibility experiment and architecture decision pending |
| P-05 security/privacy | Open; independent review and implemented-control evidence pending |
| P-06 QA | Open; thresholds, test methods and evidence policy require approval |
| P-07 execution | Open; multi-role authorisation required |
| Prototype implementation | Not started in repository |
| Android build / APK | Not created / not built |
| GitHub Actions | No workflow YAML created or run |

## 5A. Additional owner direction — Android 12+, lightweight and smooth UX\n\nThe App Owner has confirmed permission to proceed with prototype implementation/build preparation. The primary Android support floor is Android 12 / API 31+. Redmi 13C 5G remains the selected physical device; Chrome, Safari, Firefox and Edge remain required browser families. The prototype must prioritise lightweight installation, low unnecessary memory/CPU/network/battery use, fast startup, responsive navigation, accessibility, simple user journeys and reliable offline behaviour. Optimisation must not weaken security, encryption, authentication, integrity or privacy controls. See `docs/governance/74-wp-08-owner-authorization-android12-lightweight-prototype-bootstrap.md`.\n\n## 6. Decision record

This document records the project owner's direction for the delivery approach. It does not forge or substitute for independent engineering, QA, security/privacy or architecture approvals. All gate states must be changed only against actual decision and evidence records.

**Next milestone:** update the POC scope and acceptance baseline to distinguish the technical harness from the representative Stable Version prototype, then close the remaining target/environment and governance evidence.
