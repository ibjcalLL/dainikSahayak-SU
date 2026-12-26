# First Technical Vertical-Slice Issue and Pull-Request Breakdown

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 05
- Version: 0.1
- Status: Proposed backlog; no issues or pull requests created by this document
- Source blueprint: docs/delivery/12-first-technical-vertical-slice-blueprint.md
- Engineering checklist: docs/architecture/12-first-vertical-slice-engineering-checklist.md

## 1. Purpose

Provide an independently reviewable backlog for implementing the technical POC vertical slice after the POC design gate, technology decision and ownership assignment. Work items are proposed issue/PR units, not commitments or evidence of implementation.

The preferred batch size is up to 10 PRs where practical. Dependencies, security review and independent testability take precedence over batch size.

## 2. Preconditions

Do not start implementation PRs until:
- POC scope and synthetic-data boundary are approved.
- Named technical owner, reviewers and security contact are assigned.
- Target Android device/OS and browser matrix is agreed.
- Technology choices are approved or explicitly authorised for a time-boxed experiment.
- Conflict policy, account-switch/reset behaviour and test identity approach are agreed.
- CI baseline and branch/review policy are established.

## 3. Proposed issues

| Issue ID | Proposed title | Scope / output | Depends on | Acceptance evidence |
|---|---|---|---|---|
| VS-01 | Bootstrap POC monorepo and reproducible developer setup | Minimal apps/backend/packages layout, pinned tooling, setup/reset docs | Preconditions | Clean checkout build |
| VS-02 | Add shared task and sync contract definitions | Typed domain/API schemas and OpenAPI contract | VS-01 | Contract validation tests |
| VS-03 | Implement synthetic test identity and account isolation | Test-only auth adapter and server-side owner derivation | VS-01, VS-02 | Two-user negative access tests |
| VS-04 | Implement task API and persistence | Task CRUD/status operations and migrations | VS-02, VS-03 | API and persistence tests |
| VS-05 | Build shared app shell and multilingual navigation | Web/Android shell, locale selector and test-account banner | VS-01 | Browser/Android smoke tests |
| VS-06 | Implement task feature screens and client repository | List/detail/editor and API client | VS-02, VS-04, VS-05 | Component and E2E tests |
| VS-07 | Implement local storage and durable outbox | SQLite/IndexedDB adapters, atomic local writes | VS-02, VS-05, VS-06 | Offline restart tests |
| VS-08 | Implement idempotent sync and conflict resolution | Operation IDs, cursor, concurrency, user conflict screen | VS-04, VS-07 | Retry/concurrency/convergence tests |
| VS-09 | Add AI Mitra constrained help/tool preview | Allowlisted task tool, preview/confirm/cancel boundary | VS-03, VS-04, VS-06, VS-08 | Deny/cancel/payload-binding tests |
| VS-10 | Complete security, accessibility, localisation and POC evidence | Cross-cutting hardening and evidence dossier | VS-01–VS-09 | Gate review dossier |

## 4. Proposed PR decomposition

### Batch A — Engineering skeleton (up to 4 PRs)
1. PR-A1: VS-01 repository and reproducible setup.
2. PR-A2: VS-02 contracts and schema validation.
3. PR-A3: VS-03 synthetic identity and isolation middleware.
4. PR-A4: CI baseline and test fixtures (may be separate from VS-01 if reviewable).

### Batch B — Online vertical slice (up to 3 PRs)
1. PR-B1: VS-04 task API, persistence and migrations.
2. PR-B2: VS-05 app shell, locale resources and navigation.
3. PR-B3: VS-06 task list/detail/editor and online workflow.

### Batch C — Offline and sync (up to 2 PRs)
1. PR-C1: VS-07 local persistence and outbox.
2. PR-C2: VS-08 idempotent sync, conflict handling and resolution.

### Batch D — Safety and evidence (up to 2 PRs)
1. PR-D1: VS-09 AI Mitra allowlisted read/prepare tool and confirmation.
2. PR-D2: VS-10 security, accessibility, language, performance and evidence dossier.

The four proposed batches contain up to 11 PR units. Merge and review sequencing may change. If a PR becomes too large or crosses ownership boundaries, split it; if two units cannot be independently tested, combine them with explicit rationale. Do not force a target PR count.

## 5. Mandatory PR checklist

Every PR must include:
- Linked issue and exact acceptance criteria.
- Scope and non-goals.
- Tests run and results, including negative cases.
- API/schema compatibility and migration impact.
- Security, privacy, permissions and data-handling impact.
- Accessibility and localisation impact.
- Offline/sync impact where applicable.
- Screenshots or request/response examples where useful.
- Rollback or mitigation plan.
- Known limitations and follow-up issue references.

Sensitive identity, sync, encryption, AI tool and workflow-confirmation changes require qualified review by the designated owner. No reviewer is currently assigned.

## 6. Dependency and merge rules

- Contracts precede server/client implementations.
- Identity and ownership enforcement precede task endpoint exposure.
- Server task semantics precede full client workflow.
- Local outbox precedes sync/conflict implementation.
- AI write tools remain disabled until authorisation, preview, exact-payload confirmation and cancellation tests pass.
- Cross-cutting quality PRs may be developed in parallel, but final evidence depends on integrated code.
- Do not merge failing required checks or unresolved critical security findings.
- Avoid simultaneous incompatible changes to API schema, task versioning or sync cursor semantics.

## 7. Issue tracking fields

Each GitHub issue should record:
- Issue key and WBS mapping.
- Problem statement and user/test impact.
- In-scope and out-of-scope behaviour.
- Acceptance criteria.
- Predecessor issues and blockers.
- Owner and reviewer.
- Risk tier and data classification.
- Estimate, unit, confidence and assumptions (TBD until team estimates).
- Test plan and evidence links.
- Status and release/POC target.

## 8. Status and completion

All proposed issues currently have status **Not created / Not started**. No assignees, estimates, milestones, labels or dates are asserted. An issue is complete only when its acceptance evidence is reviewed and linked; a merged PR alone is insufficient.

## 9. Next execution step

After preconditions are met, create the first issue set in GitHub, assign owners, estimate work and open PR-A1. Do not open implementation PRs directly against main or represent this backlog as an approved schedule.
