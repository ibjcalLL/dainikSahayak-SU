# WP-04 Batch 08 — POC Decision Disposition and Closure Register

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 08
- Version: 0.1
- Status: Proposed dispositions; no authorised decisions recorded
- Inputs: WP-04 Batch 07 architecture review and 30-item decision checklist
- Implementation status: Documentation only

## 1. Purpose and decision boundary

This register turns the 30 open checklist items into concrete recommendations, identifies what can be prepared as a working baseline, and distinguishes authority decisions from engineering details. Recommendations are not approvals. No named person, product scope, technology or execution window is assumed.

Decision outcomes:
- **Approve:** authorised decision recorded with rationale and evidence.
- **Approve with condition:** decision recorded with enforceable conditions.
- **Defer:** decision intentionally postponed with owner and trigger.
- **Reject:** option declined with rationale.
- **Pending:** no authorised outcome yet.

## 2. Proposed disposition register

| ID | Topic | Recommended disposition for review | Required authority | Current outcome |
|---|---|---|---|---|
| D-01 | Core task POC | Approve bounded synthetic task slice across web, Android, backend and offline sync | Product + architecture | Pending |
| D-02 | Service catalogue | Approve local demo navigation fixture only; exclude production catalogue API claim | Product + architecture | Pending |
| D-03 | File/camera spike | Defer; separate optional experiment | Android + security | Pending |
| D-04 | Microphone/speech spike | Defer; separate opt-in experiment, no always-on listening | Android + privacy + UX | Pending |
| D-05 | AI Mitra tool | Approve read-only help first; defer write tool behind separate security gate | Product + AI + security | Pending |
| D-06 | Production scope | Exclude production identity, real data, provider transactions and public release | Product + security | Pending |
| D-07 | Task lifecycle | Approve open/completed/archived; archive is reversible, not deletion | Product/domain | Pending |
| D-08 | Tombstone/retention | Defer retention duration; prohibit hard-delete in core POC; reset synthetic data via isolated reset procedure | Data + security | Pending |
| D-09 | Conflict policy | Approve explicit record-level choose-local or choose-server; no automatic merge | Product + architecture | Pending |
| D-10 | Stale resolution | Require latest server version; stale choice returns a fresh conflict | Backend + QA | Pending |
| D-11 | Account switch/logout | Require strict account-scoped cache/outbox; define lock/purge before implementation | Security + client | Pending |
| D-12 | API contract | Freeze reviewed versioned OpenAPI before parallel implementation | API + architecture | Pending |
| D-13 | Idempotency | Owner-scoped operation ID, canonical payload hash and replay-safe response | Backend + data | Pending |
| D-14 | Sync cursor | Owner/device-scoped opaque cursor, stable pagination and explicit acknowledgement | Backend + client | Pending |
| D-15 | Identity | Synthetic test identity only; server derives owner from session | Security + backend | Pending |
| D-16 | Local protection | Document threat assumptions and validate platform storage; make no untested encryption claim | Security + platform | Pending |
| D-17 | Language review | Human review for all five language modes before pass | UX + language reviewers | Pending |
| D-18 | Accessibility | Manual keyboard/screen-reader/text-scaling review plus automated checks | Accessibility | Pending |
| D-19 | Device/browser matrix | Select at least one Android target and two browser engines, with exact versions recorded | Engineering + QA | Pending |
| D-20 | Performance budgets | Approve protocol and numerical thresholds before measuring | Engineering + operations | Pending |
| D-21 | Evidence storage | Restricted evidence store, named access list and retention policy | POC lead + security | Pending |
| D-22 | CI baseline | Clean build plus seeded-failure proof required | Engineering + QA | Pending |
| D-23 | Stop conditions | Adopt all critical stop conditions as non-waivable | Architecture + security | Pending |
| D-24 | Web client | Evaluate React/TypeScript/Vite against credible alternative using POC evidence | Architecture | Pending |
| D-25 | Android packaging | Evaluate Capacitor/native adapter fit on target device | Android + architecture | Pending |
| D-26 | Backend | Evaluate FastAPI against alternatives on contract, auth, tests and operations | Backend + architecture | Pending |
| D-27 | Server database | Evaluate PostgreSQL on transaction, isolation, migration and recovery | Data + architecture | Pending |
| D-28 | Android local store | Evaluate SQLite implementation and key/data lifecycle | Android + security | Pending |
| D-29 | Web local store | Evaluate IndexedDB durability, quota, lifecycle and privacy | Web + security | Pending |
| D-30 | API/CI toolchain | Evaluate OpenAPI and GitHub Actions reproducibility and interoperability | Engineering + architecture | Pending |

## 3. Proposed core acceptance boundary

Core POC can be considered functionally demonstrated only when all are evidenced:
1. Clean setup and repeatable build from a recorded commit.
2. Two synthetic accounts with zero cross-account access.
3. Task create/read/update/complete/archive online.
4. Offline task mutation survives restart and is visibly pending.
5. Duplicate/retried operations do not duplicate effects.
6. Concurrent updates create a visible conflict; no silent overwrite.
7. Explicit resolution converges client and server to the chosen state.
8. Five language modes render agreed representative strings.
9. Required accessibility checks are completed with critical blockers resolved.
10. No sensitive fixture content or secrets leak into logs/artifacts.
11. CI demonstrates clean pass and seeded-failure detection.
12. AI Mitra remains read-only unless separately authorised and tested.

Optional file/microphone spikes are excluded from core acceptance unless expressly included by signed scope.

## 4. Decisions that cannot be closed by documentation authors

The following require real accountable authority or evidence and must not be silently marked approved:
- Named role assignments and independent security reviewer.
- Exact Android devices, OS versions, browsers and test network.
- Numeric performance thresholds.
- Evidence repository, access list and retention.
- Local storage/key protection design.
- Tombstone retention period and reset controls.
- Final API schema, idempotency retention and cursor semantics.
- Technology selection and ADR-008 status.
- Execution start date, time-box and approval.

## 5. Closure rule

A decision is closed only when its outcome, rationale, approver role/name, date, conditions and evidence reference are recorded. Until then, retain **Pending**. A recommendation does not count as a decision. D-24–D-30 may be left open only under a signed, bounded comparative-experiment authorisation.

## 6. Current status

All 30 items remain Pending pending authorised review. The proposed dispositions are a review aid only. POC execution is not authorised, no implementation issue is created by this register, and ADR-008 remains Proposed.
