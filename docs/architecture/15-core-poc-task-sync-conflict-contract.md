# Core POC Task, Sync and Conflict Contract — Review Draft

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 08
- Version: 0.1
- Status: Proposed contract baseline; API, product, security and data review pending
- Scope: Synthetic technical POC only
- Not a production API specification

## 1. Contract principles

- Server session is the sole authority for actor and owner identity.
- Client never supplies an authoritative owner ID or server version.
- All task and sync access is scoped to the authenticated synthetic account.
- Task mutation, operation deduplication and audit metadata commit atomically.
- Client local acknowledgement is distinct from server confirmation.
- Every write carries an operation ID and expected base version.
- Stale writes return conflict; no implicit last-write-wins.
- API payloads and errors are versioned and schema-validated.

## 2. Task lifecycle

| State | Meaning | Allowed transition |
|---|---|---|
| open | Active task | completed, archived |
| completed | User marked complete | open, archived |
| archived | Hidden from active work; retained in POC | open, completed |

Archive is a reversible status, not physical deletion. The core POC does not implement user-facing hard delete. Synthetic reset is an isolated test-environment operation, never a normal user endpoint.

## 3. Logical data shapes

### Task

| Field | Authority | Rule |
|---|---|---|
| id | Client proposes; server validates uniqueness | Opaque stable UUID |
| owner_id | Server only | Derived from authenticated test session |
| title | Client input, server validated | Required, trimmed, max 160 Unicode code points (proposal) |
| description | Client input, server validated | Optional, max 2,000 Unicode code points (proposal) |
| status | Server validates transition | open/completed/archived |
| version | Server only | Monotonically increasing integer per task |
| created_at / updated_at | Server | UTC timestamps |
| client_updated_at | Client metadata only | Diagnostic; never ordering authority |
| sync_state | Client only | local_only/pending/synced/conflict/failed |

Lengths are proposed contract limits and require product/API approval. Unicode counting and normalisation rules must be specified in the OpenAPI schema and tests.

### SyncOperation

- operation_id: stable UUID generated once per intended mutation.
- entity_id: task ID.
- operation_type: create/update/transition.
- base_version: expected server version; null only for create.
- payload: validated minimal mutation fields.
- created_at_client: informational UTC timestamp.
- actor/owner: derived from session, never trusted from payload.

### Conflict

- conflict_id: opaque identifier.
- task_id: authorised task reference.
- base_version: version client edited from.
- current_server_version: latest server version.
- local_candidate: only the caller's submitted candidate.
- server_snapshot: only the caller's currently authorised server record.
- resolution_state: unresolved/resolved.
- No third-party or cross-account content may be included.

## 4. Proposed route inventory

All routes are illustrative until reviewed OpenAPI is committed.

| Method | Route | Purpose |
|---|---|---|
| GET | /v1/demo/tasks | Cursor-paginated list for current owner |
| POST | /v1/demo/tasks | Create with stable client ID and operation ID |
| GET | /v1/demo/tasks/{taskId} | Read one authorised task |
| PATCH | /v1/demo/tasks/{taskId} | Update with expected version |
| POST | /v1/demo/tasks/{taskId}/transition | Complete or archive with expected version |
| GET | /v1/demo/sync/changes | Fetch changes after opaque owner/device cursor |
| POST | /v1/demo/sync/operations | Submit one or bounded batch of operations |
| POST | /v1/demo/sync/conflicts/{conflictId}/resolution | Submit explicit resolution |

No production identity, provider, payment or government routes are in scope.

## 5. Write and idempotency semantics

1. Client persists local mutation and outbox entry atomically.
2. Client reuses the same operation ID for every retry of that intended mutation.
3. Server authenticates and derives owner before looking up the operation.
4. Server validates operation ID, owner scope, payload schema and expected version.
5. Server stores the operation outcome with mutation in one transaction.
6. Repeated same operation ID and same canonical payload returns the recorded outcome.
7. Same operation ID with a different canonical payload is rejected as an idempotency-key reuse error.
8. A stale base version returns a conflict result and does not mutate the task.
9. A confirmed response includes authoritative task version and server timestamp.
10. An uncertain network result remains unknown/pending until safely reconciled; client must not create a new operation ID merely because response was lost.

Idempotency retention window, canonical JSON rules and operation replay horizon are explicit approval items before implementation.

## 6. Conflict resolution

Recommended core POC policy: record-level explicit choice only.

- User sees the local candidate and latest server record.
- User chooses “Use my version” or “Keep server version”.
- “Use my version” submits a new operation against the latest server version; it does not replay the stale request unchanged.
- “Keep server version” discards the local candidate only after explicit user choice and records a resolved state.
- If the server changes again before resolution, return a new conflict and require another review.
- No automatic field merge or timestamp-based winner.
- A conflict may be resolved only by an authenticated owner with the relevant permission.

Product and security reviewers must approve wording and discard semantics before implementation.

## 7. Cursor and acknowledgement semantics

- Cursor is opaque to clients and scoped to the authenticated owner and, if required, a registered test-device identity.
- Server defines stable ordering and pagination boundaries.
- Client advances its durable cursor only after persisting all page changes.
- Re-fetching a page is safe and idempotent.
- Acknowledgement of an operation is separate from advancing a change cursor.
- Cursor expiry returns a typed resynchronisation-required response; it must not silently skip changes.

Device registration, retention and cursor expiry are open decisions.

## 8. Error and outcome vocabulary

| Outcome | Meaning | Client behaviour |
|---|---|---|
| confirmed | Server committed the operation | Mark synced using returned version |
| conflict | Base version stale | Preserve local candidate and show resolution |
| rejected | Validation/authorisation/policy denied | Do not retry unchanged |
| pending/unknown | Server outcome not yet known | Reconcile using same operation ID |
| retryable failure | No confirmed commit; retry permitted | Retry same operation ID with backoff |

Use shared error envelope conventions: stable code, safe message, correlation ID, retryability and field errors where applicable. Never expose internal exception details.

## 9. Required contract tests

- Owner identity cannot be overridden by payload.
- Cross-account task, operation, cursor and conflict access is denied.
- Create/update/transition validation and invalid transitions.
- Same operation ID/same payload replays original result.
- Same operation ID/different payload is rejected.
- Stale version produces conflict and no mutation.
- Stale conflict resolution produces a new conflict.
- Cursor page is safe to repeat; cursor advances only after durable client persistence.
- Timeout after server commit is reconciled without duplicate effect.
- No task text, tokens or secrets in logs/audit metadata.
- Unicode boundaries and normalisation are deterministic.

## 10. Decisions still required

- Approval of task field lengths and Unicode counting.
- API route and response schema.
- Operation ID format, canonical payload hashing and retention window.
- Cursor scope, expiry and resynchronisation procedure.
- Conflict screen wording and discard confirmation.
- Archive retention and test reset controls.
- Local cache isolation and account-switch/logout handling.
- Exact server/client transaction boundaries.

## 11. Disposition

This is a review draft to make the contract discussion concrete. It is not an approved API, schema, implementation or technology decision. No code or OpenAPI file is created by this document.
