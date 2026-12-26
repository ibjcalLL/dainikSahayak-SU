# WP-04 Batch 08 — Core POC GitHub Issue Creation Package

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 08
- Version: 0.1
- Status: Proposed issue payloads; no GitHub issues or pull requests created
- Repository: https://github.com/ibjcalLL/dainikSahayak-SU
- Scope: Core synthetic task POC only

## 1. Preconditions

Do not create or start implementation issues until:
- The bounded core POC is authorised.
- D-01 through D-23 have recorded safe dispositions.
- API/sync contract baseline is approved.
- Owners, reviewers, target matrix, environment and evidence controls are assigned.
- Technology stack is approved or a time-boxed comparative experiment is explicitly authorised.

These issue drafts do not bypass the execution authorisation gate.

## 2. Proposed GitHub labels

- `poc`
- `architecture-approved`
- `security-review`
- `offline-sync`
- `api-contract`
- `android`
- `web`
- `qa-evidence`
- `blocked-on-decision`

Create labels only if absent; do not duplicate repository labels.

## 3. Issue drafts

### POC-01 — Bootstrap isolated POC repository and reproducible setup
**Labels:** poc, blocked-on-decision

**Goal:** Create the minimum approved source layout and deterministic local setup for the synthetic task POC.

**Scope:**
- Minimal client/backend/shared-contract structure.
- Runtime and dependency version pinning.
- Safe environment examples and startup validation.
- Developer setup and safe reset instructions.
- Synthetic fixture seed and clean-checkout verification.

**Acceptance criteria:**
- A new contributor can follow documented steps from a clean checkout.
- No production secrets or real personal data are present.
- Reset is constrained to an explicitly identified POC environment.
- Toolchain versions and command output are recorded.

**Dependencies:** signed execution authorisation; technology experiment scope; owner assignment.

### POC-02 — Freeze task and sync OpenAPI contract
**Labels:** poc, api-contract, blocked-on-decision

**Goal:** Implement reviewed schemas only after product/API/security approval.

**Scope:** Task, transition, sync operation, result, cursor, conflict, resolution and error schemas; versioning and contract validation.

**Acceptance criteria:**
- Owner identity and server version are server-controlled.
- Request/response examples and error semantics are documented.
- Idempotency and cursor semantics are deterministic.
- Contract tests validate positive, negative and stale-version cases.

**Dependencies:** POC-01; approved contract review.

### POC-03 — Implement synthetic identity and object-level authorisation
**Labels:** poc, security-review

**Goal:** Enforce test-account isolation across all task and sync surfaces.

**Acceptance criteria:**
- Server derives owner from authenticated test session.
- Cross-account task, operation and conflict access is denied.
- Client-supplied owner IDs cannot change scope.
- Negative tests and security review evidence are attached.

**Dependencies:** POC-01, POC-02; security reviewer assigned.

### POC-04 — Implement task persistence, lifecycle and API
**Labels:** poc, api-contract

**Goal:** Implement approved task states and server-authoritative persistence.

**Acceptance criteria:**
- Create/list/read/update/complete/archive work.
- Invalid state transitions are rejected.
- Owner and version constraints are enforced.
- Migrations work from an empty database.
- Mutation, idempotency record and minimal audit metadata have a reviewed transaction boundary.

**Dependencies:** POC-02, POC-03.

### POC-05 — Build shared web/Android shell and locale selection
**Labels:** poc, web, android

**Goal:** Provide a clearly labelled synthetic technical demo shell on agreed targets.

**Acceptance criteria:**
- Test account is visibly identified as synthetic.
- Locale selection covers Bengali, Banglish, Hindi, Hinglish and English.
- Demo navigation does not imply production services or family sharing.
- Agreed browser and Android smoke tests pass.

**Dependencies:** POC-01; target matrix approved.

### POC-06 — Implement online task screens
**Labels:** poc, web, android

**Goal:** Deliver list, detail, editor and task transitions.

**Acceptance criteria:**
- Online create/read/edit/complete/archive work end-to-end.
- Validation, empty, loading and error states are accessible.
- Server-confirmed state is distinguishable from local state.
- Automated component and end-to-end tests are attached.

**Dependencies:** POC-02, POC-04, POC-05.

### POC-07 — Implement account-scoped local persistence and outbox
**Labels:** poc, offline-sync, security-review

**Goal:** Evaluate the approved Android and web local-store candidates.

**Acceptance criteria:**
- Local mutation and outbox operation persist atomically.
- Offline changes survive app restart.
- Outbox/cache are account-scoped.
- Account switch/logout behaviour follows approved policy.
- Local storage threat assumptions and limitations are documented.

**Dependencies:** POC-02, POC-05, POC-06; local protection decision.

### POC-08 — Implement idempotent sync and explicit conflict resolution
**Labels:** poc, offline-sync, security-review

**Goal:** Demonstrate durable, replay-safe sync and user-visible conflict handling.

**Acceptance criteria:**
- Duplicate operation replay produces one effect.
- Timeout after commit is reconciled with the same operation ID.
- Stale writes do not overwrite server state.
- Conflict resolution requires a fresh current version.
- Cursor advances only after client changes are durably persisted.
- Deterministic concurrency and convergence tests pass.

**Dependencies:** POC-04, POC-07; approved sync semantics.

### POC-09 — Add constrained AI Mitra read-only assistance
**Labels:** poc, security-review

**Goal:** Explain navigation/task sync state without introducing a permission bypass.

**Acceptance criteria:**
- Tool access is allowlisted and read-only.
- Server enforces current user scope.
- No unrelated task content or secrets are exposed.
- Model/tool failure cannot mutate state.
- Audit records contain minimal safe metadata.

**Dependencies:** POC-03, POC-04, POC-06; explicit AI scope approval.

### POC-10 — Complete POC quality and evidence dossier
**Labels:** poc, qa-evidence, security-review

**Goal:** Produce reproducible evidence across functional, offline, security, localisation, accessibility, performance, CI and recovery gates.

**Acceptance criteria:**
- Full approved test matrix has explicit results.
- Critical findings are remediated and retested.
- Performance method and raw results are retained.
- Evidence identifies exact commit, environment and synthetic fixture.
- Architecture review recommends ADR-008 outcome without self-approving it.

**Dependencies:** POC-01 through POC-09; assigned reviewers.

## 4. Suggested PR sequencing

| Batch | PR units | Merge condition |
|---|---|---|
| A — foundation | POC-01; POC-02; POC-03 | Clean setup, approved contracts, isolation tests |
| B — online slice | POC-04; POC-05; POC-06 | Online workflow and cross-client smoke tests |
| C — offline core | POC-07; POC-08 | Restart, retry, conflict and convergence tests |
| D — safety/evidence | POC-09; POC-10 | Security/UX review and evidence gates |

Split or combine PRs according to independent reviewability. Up to 10 PRs per batch is a preference, not a target that overrides quality. Optional file/microphone spikes are separate issue proposals only if explicitly authorised.

## 5. Issue creation tracking

| Issue | Created? | URL | Assignee | Milestone |
|---|---|---|---|---|
| POC-01 | No | — | Unassigned | Unassigned |
| POC-02 | No | — | Unassigned | Unassigned |
| POC-03 | No | — | Unassigned | Unassigned |
| POC-04 | No | — | Unassigned | Unassigned |
| POC-05 | No | — | Unassigned | Unassigned |
| POC-06 | No | — | Unassigned | Unassigned |
| POC-07 | No | — | Unassigned | Unassigned |
| POC-08 | No | — | Unassigned | Unassigned |
| POC-09 | No | — | Unassigned | Unassigned |
| POC-10 | No | — | Unassigned | Unassigned |

## 6. Current disposition

The package is ready for issue creation after formal POC authorisation. No GitHub issues, branches, pull requests, code or CI workflows have been created by this document.
