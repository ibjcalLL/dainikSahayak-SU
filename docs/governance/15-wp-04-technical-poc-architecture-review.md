# WP-04 Batch 07 — Technical POC Architecture Review and Cross-Batch Reconciliation

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 07
- Version: 0.1
- Status: Draft review; engineering, product, security and UX sign-off pending
- Reviewed baseline: WP-04 Batches 01–06
- Decision authority: Unassigned
- Implementation status: Documentation review only; no POC code or execution is claimed

## 1. Executive assessment

The six preceding batches provide a coherent planning path from candidate evaluation through POC design, a synthetic task vertical slice, environment controls and execution evidence. They are not yet an executable authorisation because accountable owners, target devices/browsers, numerical budgets, data-retention decisions and formal approvals remain unassigned.

**Recommendation:** approve a bounded core POC design in principle only after the decision checklist is completed; keep optional device-capability spikes separate; do not approve or lock the candidate technology stack until evidence gates are passed.

## 2. Reconciled scope baseline proposed for approval

### Core POC — one end-to-end task slice

1. Minimal shared web/Android application shell.
2. Synthetic test identity adapter and two isolated test accounts.
3. Five language-mode representative UI strings.
4. Services navigation with a clearly labelled local “Technical Demo: Tasks” entry.
5. Task create, view, edit, complete and archive.
6. Local persistence, pending/synced/error/conflict states.
7. Server task API and persistence.
8. Durable outbox, idempotent retries, change cursor and explicit conflict resolution.
9. Basic privacy-safe audit/diagnostics.
10. Automated unit, API, browser and Android smoke tests.
11. AI Mitra help/read-only summary; a single reversible write tool remains disabled by default until exact-payload preview, confirmation, cancellation and backend re-authorisation tests pass.

The service entry in the core slice is a local test navigation fixture. It does not prove a production-wide service catalogue, search or discovery API.

### Separate optional POC spikes

- File picker/document selection and camera permission using synthetic non-sensitive test files.
- Microphone permission and speech-to-text fallback; voice remains optional.

Each optional spike must have its own scope, owner, target device, consent/permission tests, acceptance criteria and stop conditions. It must not block the core task workflow unless a documented architecture dependency is demonstrated.

### Explicitly excluded

Production identity, real personal data, family sharing, reminders/notifications, provider integrations, payments, government services, document vault, OCR, production AI provider, wake-word listening, public deployment, app-store release and production security/scale claims.

This scope reconciliation is a proposal for approval, not a recorded product decision.

## 3. Cross-document findings and required resolutions

| ID | Finding | Impact | Required resolution |
|---|---|---|---|
| R-01 | Core task workflow and optional file/microphone spikes are combined in the POC plan but absent from the vertical-slice blueprint | Scope drift and acceptance ambiguity | Separate core slice from optional spikes in the approved execution charter |
| R-02 | POC plan includes service catalogue discovery through a versioned API; blueprint describes a local demo navigation entry without a catalogue API | Client/API expectations differ | Treat demo entry as local fixture for core POC; defer real catalogue endpoint unless separately approved |
| R-03 | AI Mitra POC plan permits task summary read or reversible local change; blueprint proposes write preview/confirmation; checklist defaults to read-only | Tool scope and write enablement differ | Start read-only; enable one write tool only after dedicated security gate and exact-payload tests |
| R-04 | Task lifecycle includes archive and tombstone, while sync/API contract does not fully define deletion, retention or restoration | Sync correctness and recovery ambiguity | Define archive versus delete semantics; no hard delete in core POC; document tombstone/retention before schema implementation |
| R-05 | Conflict model describes explicit resolution but does not define allowed resolution choices, field-level merge or stale resolution handling | Different clients may implement incompatible policies | Approve a deterministic conflict policy; default to explicit choose-local/choose-server for the task record, no automatic field merge |
| R-06 | Account-switch/logout describes lock or purge depending on policy; exact local key/cache handling is open | Cross-account leakage risk | Decide local cache isolation, logout behaviour, reset and test-session revocation before client persistence work |
| R-07 | API route outline and shared API standards are candidate-level; exact request/response schemas, idempotency retention and cursor semantics are not frozen | Client/server drift | Approve versioned OpenAPI contract before parallel client/server implementation |
| R-08 | Environment plan requires isolation, reset and synthetic fixtures, but no environment owner, target matrix or fixture generator exists | POC cannot start reproducibly | Complete environment inventory, named owners, target matrix and reset demonstration |
| R-09 | Acceptance criteria contain proposed performance thresholds/budgets without selected hardware, sample size or approved numeric targets | Results cannot be judged consistently | Approve target matrix and benchmark protocol before measuring; do not invent pass thresholds after results |
| R-10 | Evidence and sign-off templates define roles but no named reviewers, evidence location or retention period | No accountable decision trail | Assign decision authority, reviewers, restricted evidence location and retention policy |
| R-11 | The POC plan expects CI and build evidence, but repository workflows and app code are not present | Build readiness is a prerequisite, not an existing capability | Create CI baseline only after technology/POC scope authorisation; record clean baseline and seeded-failure proof |
| R-12 | Candidate technology stack has no measured comparison against alternatives | Premature lock-in risk | Keep ADR-008 Proposed; score only after repeatable evidence and alternative comparison |

## 4. Architecture invariants — non-negotiable

- Server derives owner identity from authenticated session; client-supplied owner IDs are ignored.
- Every object read/write, sync operation and conflict resolution is owner-authorised server-side.
- A local write is labelled local-pending until server acknowledgement.
- Stable operation IDs and idempotent replay prevent duplicate effects.
- Stale writes produce visible conflicts; no silent last-write-wins.
- Conflict resolution is a new explicit versioned operation.
- Local cache and outbox are account-scoped; account switch cannot expose previous account data.
- AI Mitra is not an authorisation system; backend rechecks permissions and ownership.
- AI write tools remain disabled until exact payload/version preview and confirmation tests pass.
- Denial, cancellation, timeout and model failure do not mutate data.
- Synthetic fixtures only; no production credentials or real personal data.
- Unknown provider outcomes remain pending/unknown, never falsely reported as success.
- POC pass does not imply production security, legal, scale or release approval.

## 5. Decision sequence

1. Resolve R-01 through R-06 as scope/domain decisions.
2. Freeze API and sync semantics (R-07).
3. Assign owners, target matrix, thresholds and evidence controls (R-08 through R-10).
4. Authorise a time-boxed POC and create implementation issues.
5. Build clean baseline and execute tests; record commit-specific evidence.
6. Review critical gates and weighted results.
7. Update ADR-008 with Approved, Approved with conditions, Rejected or Superseded.

## 6. Readiness snapshot

| Readiness dimension | Current assessment |
|---|---|
| Product intent and planning scope | Defined at architecture level |
| Core POC candidate journey | Documented |
| Scope reconciliation | Proposed; approval pending |
| API and sync detail | Outline exists; contract freeze pending |
| Security invariants | Documented; implementation/tests absent |
| Synthetic data and environment policy | Documented; environment not created |
| Devices/browsers | Not selected |
| Performance budgets | Not approved |
| Owners/reviewers | Unassigned |
| CI/build baseline | Not implemented |
| POC tests/evidence | Not run |
| ADR-008 technology decision | Proposed; not locked |
| Execution authorisation | Not granted |

## 7. Review disposition

**Recommended disposition: Ready for formal design review, not ready for POC execution.**

The architecture authority should complete the decision checklist and sign a separate execution authorisation record. Any unresolved critical account-isolation, data-loss, permission or AI-confirmation concern blocks execution or the affected workstream.

No implementation, test pass, formal approval or technology selection is asserted by this review.
