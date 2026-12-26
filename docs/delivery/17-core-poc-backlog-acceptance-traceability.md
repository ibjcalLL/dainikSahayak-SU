# Core POC Backlog-to-Acceptance Traceability Matrix

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 09
- Version: 0.1
- Status: Proposed traceability baseline; QA/product/security review pending
- Backlog source: docs/delivery/16-core-poc-github-issue-creation-package.md
- Test source: docs/architecture/13-poc-test-matrix-evidence-and-signoff.md

## 1. Purpose

Connect each proposed implementation issue to outcomes, tests, evidence and blocking decisions. This matrix prevents issue completion from being mistaken for end-to-end POC acceptance. It does not create or authorise GitHub issues.

## 2. Traceability matrix

| Draft issue | Primary outcome | Required acceptance evidence | Test areas | Critical dependency / gate |
|---|---|---|---|---|
| POC-01 Repo/toolchain | Reproducible isolated setup | Clean checkout log, pinned versions, safe reset proof, secret scan | T-01, T-15, T-16 | Signed scope, approved toolchain experiment |
| POC-02 API contract | Versioned task/sync contract | Reviewed OpenAPI, schema validation, examples, contract test report | T-03, T-06, T-07 | D-07–D-14 and API approval |
| POC-03 Synthetic identity | Server-enforced account isolation | Positive/negative authorisation tests, security review | T-02, T-12 | D-11, D-15, security reviewer |
| POC-04 Task service | Server-authoritative task lifecycle | API tests, migration test, invalid transition tests, transaction review | T-03, T-04, T-16 | POC-02/03, lifecycle approval |
| POC-05 Shared shell | Agreed web/Android demo shell | Browser/device smoke logs, five-language string review | T-01, T-08, T-09 | D-17–D-19, target matrix |
| POC-06 Online screens | Online task workflow | End-to-end create/read/edit/complete/archive evidence | T-03, T-04, T-08, T-09 | POC-02/04/05 |
| POC-07 Local store/outbox | Durable account-scoped offline state | Restart/offline tests, account-switch tests, storage threat review | T-05, T-12, T-13, T-16 | D-11, D-16, local-store evaluation |
| POC-08 Sync/conflicts | Replay-safe convergence | Duplicate replay, timeout-after-commit, stale-write and concurrent conflict evidence | T-05, T-06, T-07, T-16 | D-09, D-10, D-13, D-14 |
| POC-09 AI Mitra read-only | Permission-bounded contextual help | Tool allowlist, ownership tests, failure/cancel tests, safe audit review | T-10, T-11, T-12 | D-05, D-15, security gate |
| POC-10 Quality/evidence | Complete evidence dossier | Test matrix, issue register, retests, benchmark protocol, signed review | T-01–T-16 | All prior work and named reviewers |

Test IDs refer to the canonical POC test matrix. QA must reconcile any ID differences before execution; this mapping is a planning crosswalk, not proof that tests exist or passed.

## 3. End-to-end acceptance threads

### A. Account isolation
POC-01 → POC-02 → POC-03 → POC-04 → POC-07 → POC-08
- Test with at least two synthetic accounts.
- Attempt cross-account reads/writes and conflict/cursor access.
- Verify local caches and outboxes remain separated through logout/account switch.
- Any cross-account exposure is a hard stop.

### B. Offline correctness
POC-02 → POC-04 → POC-06 → POC-07 → POC-08
- Persist local mutation and outbox atomically.
- Restart while offline.
- Reconnect and replay with same operation ID.
- Simulate timeout after server commit.
- Force concurrent update and explicitly resolve.
- Verify convergence and no silent overwrite.

### C. Language and accessibility
POC-05 → POC-06 → POC-10
- Review representative Bengali, Banglish, Hindi, Hinglish and English strings.
- Exercise validation, pending, conflict, retry and error states.
- Record keyboard, screen reader and text-scaling results on approved targets.

### D. AI Mitra boundary
POC-03 → POC-04 → POC-06 → POC-09 → POC-10
- Read-only allowlist and owner scope.
- No hidden mutation or direct database access.
- Tool failure, denial and cancellation leave data unchanged.
- Any write capability remains excluded unless separately approved.

## 4. Evidence quality requirements

Every evidence item must identify:
- Issue and acceptance criterion.
- Test case and result.
- Commit SHA and build identifier.
- Environment and target device/browser.
- Synthetic fixture version.
- Timestamp and executor/reviewer.
- Redaction status and evidence location.

Screenshots alone are insufficient for sync, authorisation, idempotency or data-integrity claims; include machine-readable test output or server/client traces with secrets and personal content removed.

## 5. Change control

If an issue adds a new data category, external provider, production credential, user-facing destructive action, AI write capability or new permission, stop and require:
1. Scope-change description and rationale.
2. Privacy/security review.
3. Updated architecture decision and traceability.
4. Revised acceptance criteria and test coverage.
5. Approval before work resumes.

## 6. Current status

All rows are proposed. No GitHub issues exist, no tests have run, and no evidence is available. The traceability matrix becomes operative only after issue creation and POC authorisation.
