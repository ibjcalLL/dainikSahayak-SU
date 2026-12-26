# WP-08 — Technical POC Vertical-Slice Implementation Package

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Implementation readiness and delivery transition
- Revision: 01
- Date: 2026-12-26
- Status: Engineering package prepared; POC authorisation and implementation gates remain pending
- Governing references: first technical vertical-slice blueprint, engineering checklist, issue/PR breakdown, technology validation plan and WP-08 decision checklist

## 1. Purpose and scope boundary

This package translates the POC into an implementation-ready engineering sequence. The project owner's approved direction is prototype-led progression: where necessary, build and validate a functional prototype representative of the intended Stable Version; if it operates successfully and meets the approved acceptance criteria, use the evidence and required governance decisions to authorise the Stable Version development phase. This is a progression pathway, not automatic Stable Release approval or public-launch approval.

The POC should be treated as a **functional Stable Version prototype**, not merely a toy demonstration. The task workflow below remains a technical harness for proving identity, persistence, offline sync and conflict controls; it is not by itself proof that the complete Stable Version is ready. Once the Stable Release candidate scope is formally selected, the prototype must include at least one representative, user-valued end-to-end Stable candidate workflow alongside the shared-platform technical harness. Until that scope is approved, do not invent or silently select a production module.

The shared-platform technical harness includes:
- one shared client experience delivered to web and an Android wrapper;
- synthetic test identity with at least two isolated test accounts;
- a small task workflow with server persistence;
- local persistence, durable outbox, sync and explicit conflict handling;
- language selection and the five supported language/script modes as a rendering test, with human review still required;
- bounded AI Mitra assistance, with preview and explicit confirmation for any permitted write;
- no production identity, payment, government, health or external-provider integration.

The task demo is a technical test fixture only. It is not a decision to include a task-management module in Stable Release.

## 2. Entry gates — do not start implementation until satisfied

| Gate | Required evidence | Authority |
|---|---|---|
| P-01 POC scope | Written acceptance of prototype-led Stable Version progression, selected representative workflow, synthetic-only test data, exclusions and stop conditions | Product + architecture authority |
| P-02 Owners | Named engineering lead, QA lead, security/privacy reviewer and architecture reviewer | Project authority |
| P-03 Targets | Redmi 13C 5G exact hardware/Android build plus exact Chrome, Firefox, Edge and Safari version/OS combinations | Engineering + QA |
| P-04 Stack | Evidence-backed ADR disposition for web, Android packaging, backend, database and local persistence | Architecture authority |
| P-05 Threat review | POC threat model, test identity design, local data handling, log redaction and cleanup | Security/privacy authority |
| P-06 Test evidence | Synthetic fixtures, acceptance thresholds, test plan, evidence retention/access and cleanup plan | QA + security/privacy |
| P-07 Execution | Completed POC execution authorisation record | Required multi-role approvers |

A missing gate is a stop condition. Documentation preparation may continue, but source implementation and POC execution must not be represented as authorised.

## 3. Proposed repository layout

The following is a bounded proposal, subject to the POC stack decision. Avoid generating unused packages or prematurely scaffolding all 102 modules.

```text
apps/
  web/                  # React/Vite POC client
  android/              # Capacitor Android host and native adapters
services/
  api/                  # FastAPI POC service
packages/
  contracts/            # OpenAPI source, generated/validated types
  domain-task/          # Task rules and state transitions
  client-core/          # Shared API client and workflow state
  i18n/                 # Locale resources and formatting
  ui/                   # Shared accessible UI primitives
  sync-contracts/       # Operation, cursor and conflict schemas
  test-fixtures/        # Synthetic identities and deterministic fixtures
infra/
  dev/                  # Local-only development services/configuration
docs/
  development/          # Setup, build, test and evidence instructions
```

The exact package manager, workspace tool, database migration tool and code-generation strategy remain decisions for the POC. Keep platform-specific storage and native adapters behind interfaces; do not force SQLite and IndexedDB into a single implementation.

## 4. Dependency and toolchain decision record

| Layer | Candidate from current architecture | Evidence required before pinning |
|---|---|---|
| Web client | React + TypeScript + Vite | Browser target tests, accessibility, bundle/performance baseline |
| Android host | Capacitor + native Android adapters | Native plugin coverage, Android lifecycle, storage and permission tests |
| Android build | Gradle wrapper and Android Gradle Plugin | Compatible JDK, Gradle, Android SDK/build-tools and Capacitor versions |
| Backend | Python + FastAPI | API validation, async behaviour, auth middleware and maintainability |
| Server database | PostgreSQL | Migration, transaction, uniqueness and concurrency tests |
| Android local persistence | SQLite | Transactional outbox, migration, encryption/security approach and restart tests |
| Web local persistence | IndexedDB | Transaction, quota, browser compatibility and recovery tests |
| API contract | OpenAPI | Schema validation, compatibility and generated-client tests |
| Tests | Vitest, Playwright, Pytest and Android smoke/instrumentation tests | Fit to actual selected toolchain and target matrix |
| CI | GitHub Actions | Reproducible clean build, least-privilege permissions and artifact provenance |

No concrete version is pinned in this package. Version selection must be recorded as a compatible, tested toolchain set in an ADR and lockfiles; do not invent version pins before compatibility checks.

## 5. Implementation sequence and acceptance evidence

| Sequence | Work unit | Required output | Acceptance evidence |
|---:|---|---|---|
| 0 | Gate approval | Completed P-01–P-07 records | Signed/recorded approvals |
| 1 | VS-01 repository bootstrap | Minimal workspace, lockfiles, environment examples, clean setup | Clean-checkout setup/build record |
| 2 | VS-02 shared contracts | Task, sync, conflict and error schemas; OpenAPI | Schema and contract tests |
| 3 | VS-03 test identity | Synthetic test sessions; server-derived owner | Two-account negative authorisation tests |
| 4 | VS-04 API and persistence | Task create/list/read/update/complete/archive | API, migration and ownership tests |
| 5 | VS-05 app shell | Web client, Capacitor Android host, locale selector and test banner | Browser and Android smoke evidence |
| 6 | VS-06 task workflow | List/detail/editor and API client | Component and end-to-end tests |
| 7 | VS-07 offline persistence | Account-scoped local store and atomic outbox | Airplane-mode, restart and account-switch tests |
| 8 | VS-08 sync/conflict | Idempotent operations, cursor and explicit conflict resolution | Retry, duplicate, concurrency and convergence tests |
| 9 | VS-09 AI Mitra boundary | Allowlisted help/tool schema, exact preview and confirmation | Denial/cancel/payload-binding and prompt-injection tests |
| 10 | VS-10 assurance | Security, privacy, accessibility, localisation and evidence dossier | Reviewed POC exit dossier |

## 6. Android build foundation — minimum requirements

Before the first APK workflow:
- create the Android host from the approved Capacitor/native packaging decision;
- commit the Gradle wrapper and wrapper checksum/distribution policy;
- define application ID, namespace, min/target/compile SDK policy and Java/Kotlin compatibility;
- record Android Gradle Plugin, Gradle, JDK, Node/package manager and Capacitor compatibility as one tested set;
- make the debug build work from a clean checkout without local machine secrets;
- ensure web assets are built and synchronised into the Android host deterministically;
- define debug versus release build variants and artifact naming;
- add a documented local command and verify the resulting APK's package ID, version and checksum;
- keep signing credentials out of Git and out of logs; production signing is a separate authorised gate.

A YAML workflow must call the proven build command; it must not be used to discover an unknown or incomplete project setup.

## 7. CI workflow acceptance specification

Once the Android project passes the clean local build:
1. Trigger on pull requests and explicitly permitted manual runs.
2. Use least-privilege workflow permissions and pinned/recorded actions.
3. Set up the exact tested JDK, Node/package manager and Android SDK toolchain.
4. Install dependencies using lockfile-enforced commands.
5. Run formatting, lint, type, unit, API/contract and applicable web checks.
6. Build the Android debug APK using the documented Gradle task.
7. Upload the artifact with repository, commit SHA, version and debug designation.
8. Publish checksum and retain logs/test reports.
9. Fail on any missing artifact, failed check or untrusted build configuration.
10. Do not sign a production APK or publish to an app store in this POC workflow.

## 8. Out of scope

- Selecting Stable Release modules or public launch functionality.
- Real user accounts, production personal data or live provider credentials.
- UPI, banking, DigiLocker, government, health, eSign, marketplace or payment integrations.
- Production key management, disaster recovery certification or security certification.
- All 102 module implementations.
- Production AI model selection or unrestricted agent execution.
- App-store publication, production signing and release approval.

## 9. Ownership and status

All proposed work units remain Not started. No issue, branch or PR is created by this document. Engineering, QA, architecture and security/privacy owners remain to be named. No test has been executed and no Android project has been created.

## 10. Exit criteria

The POC engineering package may move to implementation only after P-01–P-07 are satisfied. The APK workflow may be created only after the Android host produces a reproducible debug APK from a clean checkout. A successful debug APK is only one part of the evidence. A successful functional prototype, passing the approved acceptance suite on the selected targets, may support a formal decision to begin Stable Version development. It does not itself approve a production release, production signing, public distribution or launch.

**Disposition:** Implementation sequence and evidence criteria are prepared. Mandatory POC authorisation, target selection, named owners and technology decisions remain open.
