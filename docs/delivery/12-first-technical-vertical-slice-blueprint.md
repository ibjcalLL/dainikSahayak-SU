# First Technical Vertical-Slice Implementation Blueprint

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 05
- Version: 0.1
- Status: Draft blueprint; scope, technical and security review pending
- Relationship: Implements only the isolated synthetic-data POC described in the Technical POC Plan
- Product release status: This is not a Stable Release module selection or public-product scope approval

## 1. Objective

Define the smallest end-to-end technical slice that can validate shared Android/web foundations, backend contracts, account isolation, offline persistence, synchronisation, conflict handling, multilingual rendering and a tightly bounded AI Mitra interaction.

The slice is a generic personal task workflow used as a technical test fixture. It is not a new service module and must not be added to the 102-module catalogue.

## 2. Scope and non-goals

### Included

- Web application shell and Android wrapper from the same client feature code.
- Synthetic test identity adapter with at least two isolated test accounts.
- Language selection and representative UI resources for Bengali, Banglish, Hindi, Hinglish and English.
- Services navigation entry to a clearly labelled “Technical Demo: Tasks” feature.
- Create, view, edit, complete and archive a task.
- Local persistence and truthful pending/synced/conflict/error states.
- Server API and database persistence.
- Durable, idempotent synchronisation and explicit conflict resolution.
- Minimal audit metadata without task text or secrets.
- AI Mitra help and one allowlisted, reversible task action behind preview and confirmation.
- Automated tests and build evidence.

### Explicitly excluded

- Production identity, real personal information or family sharing.
- Reminders, notification delivery, payments, government/provider integrations.
- Production AI model integration, autonomous execution or wake-word listening.
- File vault, OCR, document upload, health/legal/financial workflows.
- Public deployment, store release, production SLO claims or production security certification.

## 3. User journey

1. Launch the technical demo on web or Android.
2. Enter using a synthetic test account; account identity is visibly labelled as test.
3. Select a language; app shell and task feature render the agreed strings.
4. Open Services → Technical Demo: Tasks.
5. Create a task with title (required) and optional description (bounded length).
6. Online save returns a server-confirmed state.
7. Disconnect network; create/edit another task and show “Saved on this device — waiting to sync”.
8. Reopen/restart the client offline; local task remains visible.
9. Modify the same task from another test client/account session while the first client is offline.
10. Reconnect; client detects version conflict and presents a comparison/resolution view.
11. User selects an allowed resolution; client submits a new version with idempotency protection.
12. AI Mitra explains sync state; if enabled, it proposes a reversible task update, previews exact changes and waits for explicit confirmation.
13. User can cancel; cancellation causes no mutation.
14. User signs out; local account data is locked/cleared according to the approved POC test-data policy.
15. Automated test evidence and diagnostics are reviewed.

## 4. Screens and navigation

| Screen / surface | Purpose | Primary controls | Required states |
|---|---|---|---|
| App shell | Brand, navigation, locale and account context | Home, Services, AI Mitra, Family placeholder, Profile | Loading, offline, test-account banner |
| Home | POC status and entry points | Open task demo, view sync status | Empty, populated, offline |
| Services | Demo feature discovery | Open Technical Demo: Tasks | Search empty/result, unavailable |
| Task list | List owned tasks | Add, open, filter by status | Loading, empty, offline, error |
| Task editor | Create/update task | Title, description, save, cancel | Validation, saving, local pending, server confirmed |
| Task detail | View task and sync metadata | Edit, complete, archive | Synced, pending, conflict, failed |
| Conflict resolution | Compare local and server versions | Choose permitted resolution, cancel | Conflict loaded, submit, failure, resolved |
| Sync status | Explain queued operations | Retry safe item, inspect conflict | Offline, pending, retrying, unknown, failed |
| AI Mitra panel | Help and bounded task tool | Ask, preview, confirm, cancel | No permission, preview, confirmed, rejected |
| Profile/test settings | Test identity and language | Switch test account, locale, sign out | Switching, signed out, error |

The Family destination may be a non-functional placeholder in the POC shell. It must not imply family sharing is implemented.

## 5. Task domain contract

### Task fields

| Field | Type | Rule |
|---|---|---|
| id | UUID | Client-generated stable ID |
| owner_id | opaque server identity | Derived from authenticated test session; never trusted from client payload |
| title | string | Required, trimmed, bounded (proposed max 160 characters) |
| description | string/null | Optional, bounded (proposed max 2,000 characters) |
| status | enum | open, completed, archived |
| version | integer | Server-issued monotonic version |
| created_at / updated_at | UTC timestamp | Server authoritative; local provisional time separately identified if needed |
| deleted_at | timestamp/null | Prefer tombstone for sync-safe deletion |
| sync_state | client-only enum | local_only, pending, synced, conflict, failed |
| local_updated_at | UTC timestamp | Client metadata; not authoritative server ordering |

Never accept owner_id or server version as authoritative client input. Validate all fields on both client and server.

## 6. API contract outline

Exact routes and schemas must be reviewed and added to the OpenAPI source before implementation.

| Method | Candidate route | Purpose |
|---|---|---|
| GET | /v1/demo/tasks | List current user's tasks; cursor pagination |
| POST | /v1/demo/tasks | Create task with client-generated ID and idempotency key |
| GET | /v1/demo/tasks/{taskId} | Read one authorised task |
| PATCH | /v1/demo/tasks/{taskId} | Update with expected version / If-Match |
| POST | /v1/demo/tasks/{taskId}/complete | Complete using idempotent command |
| POST | /v1/demo/tasks/{taskId}/archive | Archive using idempotent command |
| GET | /v1/demo/sync/changes | Fetch authorised changes after cursor |
| POST | /v1/demo/sync/operations | Submit queued operations with operation IDs |
| POST | /v1/demo/sync/conflicts/{conflictId}/resolution | Submit explicit user-selected resolution |

### Contract requirements

- Authentication required on all task and sync endpoints.
- Server derives owner identity from session; object-level authorisation is mandatory.
- Stable opaque IDs; UTC timestamps; bounded request bodies.
- Idempotency keys for retryable commands and unique operation IDs for sync.
- Optimistic concurrency via version/ETag; stale writes return a typed conflict, not silent overwrite.
- Responses distinguish confirmed, accepted/pending, conflict, rejected and unknown outcomes.
- Error envelope follows shared API standards and includes correlation ID, stable code and safe message.
- No task title/description in ordinary logs or audit events.
- Do not expose database table names or internal exception details.
- Do not claim a provider transaction; this POC has no external provider actions.

## 7. Persistence and sync model

### Server-side logical records

- Task: owner, domain fields, server version, timestamps and tombstone.
- SyncOperation: operation ID, owner, entity ID, operation type, base version, payload reference/validated payload, outcome and timestamps.
- SyncCursor: owner/device scope and last acknowledged server change cursor.
- AuditEvent: actor, action code, entity reference, outcome, timestamp and correlation ID; exclude task content.
- ConflictRecord: entity reference, base/local/server versions and resolution status; access restricted to the owner.

### Client-side logical records

- Task cache with server version and local dirty marker.
- Outbox with stable operation ID, entity ID, base version and retry metadata.
- Sync cursor and last successful sync timestamp.
- Conflict snapshot sufficient to render comparison; protect local storage according to POC threat model.
- No cross-account cache reuse. Namespace or encrypt local data by test account and clear/lock on account switch.

### Sync algorithm outline

1. Persist local change and outbox operation atomically.
2. Display local-pending state; do not call it server-saved.
3. Submit operation with stable operation ID and base version.
4. Server authenticates, authorises, validates and deduplicates operation.
5. If base version matches, apply mutation and issue next version.
6. If base version is stale, return conflict metadata and do not overwrite.
7. Client stores conflict and presents a clear comparison.
8. User selects a defined resolution; create a new operation against latest server version.
9. Server applies idempotently; client acknowledges and advances cursor.
10. Repeated delivery returns prior outcome and never duplicates the mutation.

A conflict resolution must be an explicit new write, not an implicit “last write wins”. Define mergeable fields only after product/security review.

## 8. AI Mitra boundary

AI Mitra is not an alternate API or permission system.

- Help intents may explain navigation, field meanings and sync states without reading private content unless the user explicitly opens that context.
- Tool registry exposes only the POC task read/prepare operations.
- Any write proposal is structured, schema-validated and bound to a task ID and expected version.
- Preview shows exact proposed field changes.
- Confirmation is explicit, fresh and bound to the exact payload/version.
- Edit after preview invalidates prior confirmation.
- Cancel, permission denial, timeout or model failure performs no write.
- Backend rechecks authentication, ownership, permission, version and idempotency.
- AI output is untrusted input; it cannot provide owner IDs, override policy or invent success.
- No model receives secrets or unrelated task records.
- Audit records tool name, outcome and correlation ID, not private prompt/task content.

## 9. Security and privacy requirements

- Synthetic test data only; test account banner always visible.
- Enforce server-side object-level access on every endpoint.
- Test identifier substitution and cross-account task/sync/conflict access.
- Keep credentials out of local storage readable by arbitrary scripts; choose test-session handling during POC design.
- Validate input, output encoding, request size and rate limits.
- No sensitive content in logs, analytics, crash reports or test artifacts.
- Use secure transport in shared test environments.
- Define account-switch, logout, local cache purge and test reset behaviour.
- Use least-privilege test credentials and rotate/revoke after POC.
- Run dependency and secret scans.

## 10. Accessibility and localisation

- All task actions reachable by keyboard and screen reader.
- Programmatic labels, visible focus and non-colour-only sync/conflict indicators.
- Text scaling without clipped primary actions.
- Bengali and Devanagari glyph/script rendering verified on target devices.
- Banglish/Hinglish strings are reviewed as user-facing language, not treated as a font fallback.
- Date/time and number formatting follow selected locale; timestamps remain UTC in contracts.
- Human reviewers check terminology and comprehension; machine translation alone is insufficient.

## 11. Acceptance criteria

- Same task journey runs on agreed Android and browser targets.
- Two synthetic users cannot access one another's tasks, operations or conflicts.
- Offline task write survives app restart and is clearly labelled local-pending.
- Duplicate and interrupted sync does not duplicate operations or lose acknowledged data.
- Concurrent edits create visible conflict; no silent overwrite.
- Explicit conflict resolution converges clients to server-authoritative state.
- AI Mitra cannot invoke unlisted tools; cancel/deny never mutates; confirmation binds to exact payload/version.
- Five language modes render representative text without clipping; language review is recorded.
- No critical accessibility blocker remains in agreed checklist.
- No secrets or task content appear in logs or committed artifacts.
- CI runs the agreed test suite and preserves evidence.

## 12. Open decisions before implementation

- Named POC owner and reviewers.
- Supported Android device/OS and browser matrix.
- Exact conflict resolution choices and deletion/tombstone retention.
- Local data encryption/key approach and account-switch reset policy.
- Session handling for test identity adapter.
- Performance budgets and test network profiles.
- Human language reviewer assignments.
- Exact AI Mitra tool enablement; default should be read-only until write confirmation tests pass.

## 13. Disposition

This blueprint is a technical POC specification, not a production module specification or Stable Release scope decision. Implementation must wait for POC design approval, owners, target environments and security review. No code or test result is implied.
