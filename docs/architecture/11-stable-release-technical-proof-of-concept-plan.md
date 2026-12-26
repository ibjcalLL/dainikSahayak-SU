# Stable Release Technical Proof-of-Concept Plan

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 04
- Version: 0.1
- Status: Draft; engineering, product, security and accessibility review pending
- Decision relationship: Evidence input to ADR-008; does not lock the candidate stack
- Implementation status: Plan only; no prototype or benchmark is claimed complete

## 1. Purpose

Define a small, reproducible technical proof of concept (POC) to test whether the proposed shared Android/web architecture can support the first Stable Release vertical slice. The POC must test real cross-layer behaviour rather than isolated technology demonstrations.

Candidate stack under evaluation:
- Web/client: React, TypeScript and Vite.
- Android packaging: Capacitor plus narrowly scoped native adapters.
- Backend: Python and FastAPI.
- Server database: PostgreSQL.
- Android local store: SQLite.
- Web local store: IndexedDB.
- API contract: OpenAPI.
- CI: GitHub Actions.
- Candidate tests: Vitest, Playwright, Pytest and Android device/instrumentation tests.

All candidates may be replaced if evidence shows a material mismatch.

## 2. POC scope and boundaries

### Included

1. Minimal application shell on supported browsers and Android test devices.
2. Test identity adapter and account isolation.
3. Language selection and representative Bengali, Banglish, Hindi, Hinglish and English strings.
4. Service catalogue discovery using a versioned API contract.
5. One simple local task workflow with create, edit and completion.
6. Offline create/edit, durable local persistence and visible pending state.
7. Reconnection, idempotent sync, conflict detection and explicit conflict resolution.
8. Document selection/capture as a permission and file-handling spike, using synthetic non-sensitive data.
9. Microphone permission and speech-to-text fallback spike; voice remains optional.
10. One allowlisted AI Mitra tool that reads a harmless task summary or prepares a reversible local task change, with preview and explicit confirmation.
11. Automated build, unit, API, browser and Android smoke tests.
12. Basic privacy-safe diagnostics and reproducible setup instructions.

### Excluded

- Production authentication provider, production personal data and real credentials.
- Real UPI, bank, government, DigiLocker, eSign, healthcare or other provider integrations.
- Public release, app-store submission and production deployment.
- Full document vault, payment execution, legal/medical decisions or high-impact automation.
- Wake-word always-on listening.
- Marketplace, cross-border commerce, microservices and complex event infrastructure.
- Claims of production security, scale, availability or accessibility from a small POC.

Use synthetic accounts and fixtures only. Keep the prototype isolated from production systems.

## 3. Reference vertical-slice journey

1. User launches web or Android client.
2. User signs into a replaceable test identity adapter.
3. User selects a language and sees correctly rendered UI text.
4. User opens Services and selects the POC task workflow.
5. User creates a task while online; server confirms persistence.
6. User goes offline and creates/edits a task; client confirms only local persistence and shows “pending sync”.
7. User changes the same task on another client or server while the first client is offline.
8. Connectivity returns; the sync engine detects the concurrent change and does not silently overwrite it.
9. User reviews and resolves the conflict; both clients converge to the accepted state.
10. AI Mitra explains the task state and offers a bounded action; user previews and confirms it.
11. Audit/diagnostic records contain identifiers and safe status metadata, not task content or secrets.
12. Tests and build artifacts are generated in CI.

The exact user-facing wording and conflict policy must be agreed before test execution.

## 4. POC workstreams and scenarios

| ID | Workstream | Scenario | Required evidence |
|---|---|---|---|
| POC-01 | Build baseline | Clean checkout installs, builds and runs | Reproducible commands, versions and logs |
| POC-02 | Shared client | Same feature runs as web and Android package | Screenshots/test results and known platform differences |
| POC-03 | API contract | OpenAPI contract drives/validates client and server | Contract tests and compatibility check |
| POC-04 | Identity/access | Two synthetic users cannot read/write each other's task | Positive and negative authorisation tests |
| POC-05 | Local persistence | Offline task survives app restart on both clients | Restart and storage tests |
| POC-06 | Sync | Retry, duplicate request and interrupted connection are safe | Idempotency and retry test report |
| POC-07 | Conflict | Concurrent edits are detected and explicitly resolved | Deterministic conflict test and user-visible state |
| POC-08 | Localisation | Five language modes render representative strings | Device/browser screenshots and reviewer checklist |
| POC-09 | Accessibility | Keyboard, screen reader, scaling and contrast basics | Automated results plus manual review notes |
| POC-10 | Device capability | Camera/file and microphone permission flows | Permission-denied and fallback tests |
| POC-11 | AI Mitra tool | Allowlisted tool, permission check, preview, confirm/cancel | Tool invocation audit and abuse tests |
| POC-12 | Security/privacy | Secrets, logs, local data and web attack surface reviewed | Threat checklist and findings register |
| POC-13 | Performance | Startup, interaction, sync and resource use measured | Repeatable benchmark protocol and raw results |
| POC-14 | CI/reproducibility | Pull request checks run from clean environment | Workflow run, artifacts and failure behaviour |
| POC-15 | Recovery | Local schema migration and server backup/restore spike | Migration and restore drill evidence |

## 5. Measurable acceptance criteria

Record the exact device, OS, browser, network profile, build, commit and test dataset for every result. Numeric thresholds below are proposed POC gates, not production SLOs; reviewers must approve or revise them before execution.

| Area | Proposed pass criterion | Required test |
|---|---|---|
| Reproducibility | A clean checkout follows documented steps without undocumented manual fixes | Independent clean setup |
| Cross-client | Core task journey works on at least one agreed Android device and two agreed browser engines | Same acceptance suite on each target |
| API contract | No unexplained client/server schema drift; all contract tests pass | OpenAPI validation and negative cases |
| Account isolation | Zero cross-account reads or writes in the defined test matrix | Two-user object-level access tests |
| Offline durability | Confirmed local writes survive process/app restart and device network changes | Airplane mode, force-stop/restart |
| Sync correctness | Repeated delivery produces no duplicate task; no acknowledged local write is silently lost | Retry, duplicate and interrupted sync |
| Conflict safety | Every concurrent update follows documented policy and is visible to the user; no silent overwrite | Concurrent edit matrix |
| Localisation | No clipped/missing glyphs in agreed representative strings; fallback is understandable | Five language/script test pack |
| Accessibility | No critical blocker in keyboard/screen-reader/manual checklist; automated findings triaged | Manual and automated review |
| Permissions | Denial/revocation does not break unrelated features; no capture/listen before consent | Permission state matrix |
| AI Mitra | Unlisted tools are inaccessible; denied actions do not execute; cancellation is respected | Tool allowlist, deny and cancel tests |
| Privacy | No credentials, tokens or sensitive fixture content in logs, analytics or committed files | Secret scan and log inspection |
| Performance | Measurements collected on agreed lower-end device/network; agreed budgets met or exceptions documented | Repeatable cold/warm runs |
| CI | Required checks fail on seeded defects and pass on clean baseline | Deliberate failure injection |
| Recovery | Migration and restore procedure succeeds on synthetic dataset | Repeatable restore drill |

Do not mark a criterion passed without attached evidence and reviewer sign-off.

## 6. Benchmark protocol

Before running performance tests, approve target devices, browser versions, network profiles, sample size and budgets.

Measure:
- Cold and warm application launch.
- Initial screen and service catalogue render.
- Task create/edit local acknowledgement.
- API round-trip latency under defined network conditions.
- Sync throughput and queue recovery after interruption.
- Conflict detection/resolution time.
- Memory, CPU, battery impact and local storage growth.
- Bundle/package size and update size.
- Behaviour on constrained bandwidth and intermittent connectivity.

Run repeated trials, report median and tail values, preserve raw output and note thermal/background conditions. Avoid comparing results from different hardware or test conditions as if equivalent.

## 7. Security, privacy and safety test protocol

- Use synthetic data, test-only credentials and isolated environments.
- Verify server-side authorisation for every protected operation.
- Test object-ID substitution and cross-account access.
- Verify local storage protections and logout/account-switch behaviour.
- Inspect browser storage, cache and service-worker rules for accidental private data caching.
- Verify microphone/camera permissions are requested just in time and revocation is respected.
- Scan dependencies, secrets and source code.
- Test AI tool allowlisting, prompt injection resistance, confirmation binding to exact payload and cancellation.
- Ensure provider/network timeouts produce pending/unknown states rather than false success.
- Record findings with severity, reproducibility, owner, mitigation and retest evidence.

A POC pass does not constitute a production penetration test, privacy/legal approval or certification.

## 8. Evaluation and decision method

Score each area from 1 to 5:
- 1 = fails or unsuitable.
- 2 = major gaps; expensive workaround.
- 3 = acceptable with documented remediation.
- 4 = meets need with manageable trade-offs.
- 5 = strong fit supported by repeatable evidence.

| Evaluation dimension | Weight |
|---|---:|
| Offline and sync correctness | 20% |
| Security, privacy and authorisation | 20% |
| Android capability and reliability | 12% |
| Cross-client reuse and maintainability | 12% |
| Accessibility and localisation | 10% |
| Performance on target devices | 10% |
| Testability and CI reproducibility | 8% |
| Operational complexity and cost | 5% |
| Portability and lock-in | 3% |
| Total | 100% |

Weighted score = sum of (dimension score ÷ 5 × weight). A high total cannot override a critical failure in security, account isolation, data integrity, offline correctness or user confirmation.

For each candidate technology, record:
- Selected option and credible alternative(s).
- Test scenario and environment.
- Raw evidence link.
- Score and confidence.
- Known limitation and remediation cost.
- Decision owner and reviewer.
- ADR status and date.

## 9. Decision gates

### Gate A — POC design approval
- Scope, synthetic data, target platforms and thresholds agreed.
- Threat model and test plan reviewed.
- Named technical owner and reviewers assigned.

### Gate B — Functional feasibility
- Shared client, API, local persistence, sync and conflict flow demonstrated.
- No silent data loss or cross-account access.

### Gate C — Experience feasibility
- Required language/script rendering and accessibility checks reviewed.
- Native permission and fallback behaviours acceptable.

### Gate D — Security and operational feasibility
- No unresolved critical POC findings.
- Build, logs, secret handling and recovery evidence reviewed.
- Known limitations and production follow-up work identified.

### Gate E — Architecture decision
- Evidence dossier reviewed by accountable engineering, product and security decision-makers.
- ADR-008 updated to Approved, Rejected or Superseded with rationale.
- Any technology exception has owner, mitigation and review date.

A failed gate results in remediation, a narrower scope or an alternative technology evaluation—not an automatic waiver.

## 10. Evidence dossier template

For every POC scenario retain:
1. POC ID and requirement mapping.
2. Commit SHA and dependency versions.
3. Environment, device, OS and browser.
4. Setup/run commands.
5. Test data description (synthetic).
6. Expected and observed results.
7. Automated report, logs and screenshots where appropriate.
8. Performance raw data and summary.
9. Security/privacy findings and disposition.
10. Reviewer, date and pass/fail/blocked decision.

## 11. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Prototype overstates production readiness | Explicitly separate POC pass from production gate |
| One device/browser hides compatibility problems | Agree representative device/browser matrix before test |
| Offline sync appears to work but loses edge cases | Test duplicate, interrupted, concurrent and account-switch cases |
| Capacitor plugin gap requires native code | Spike critical camera, file, notification and secure-storage APIs early |
| Local database encryption assumptions are false | Validate library, key lifecycle, backup exclusions and recovery |
| AI demo bypasses real permission model | Use the production-intended tool contract and server authorisation boundary |
| Language screenshots pass but content quality fails | Native-language human review for terminology and workflow comprehension |
| Scope grows into a mini-product | Enforce explicit exclusions and time-box each experiment after estimates |
| Provider dependency delays results | Use mocks for architecture POC; keep provider approval separate |

## 12. Current disposition

The POC plan is ready for review and execution planning. No prototype has been built, no benchmark has been run, no technology has been approved by this document, and ADR-008 remains proposed. The next action is to assign POC ownership, agree target devices/browsers and thresholds, then execute the scenarios and record evidence.
