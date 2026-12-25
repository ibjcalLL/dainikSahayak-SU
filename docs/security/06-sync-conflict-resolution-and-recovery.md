# Synchronisation, Conflict Resolution and Recovery

- Status: Proposed protocol; entity-specific policies remain to be specified

## 1. Objectives

Synchronise eligible changes safely across Android, web and server while preserving user intent, preventing duplicate side effects and making conflicts visible.

## 2. Protocol concepts

Each change should carry:
- Operation ID and idempotency key.
- Entity ID and entity type.
- Account/tenant scope.
- Operation type and schema version.
- Base server version or ETag.
- Client creation time for diagnostics, not sole ordering authority.
- Payload and integrity metadata.
- Retry count and state.

Server responses should include accepted/rejected status, canonical version, server timestamp or sequence, and conflict details safe for the caller.

## 3. Processing lifecycle

1. Persist eligible local operation.
2. Authenticate and validate account scope.
3. Submit with idempotency key and base version.
4. Server validates permission, schema and business invariants.
5. Accept, reject or create conflict record.
6. Return canonical state and cursor.
7. Client updates local state and acknowledges operation.
8. Retry transient failures with bounded exponential backoff and jitter.

## 4. Conflict policy by data type

| Data type | Default policy |
|---|---|
| Append-only notes/events | Preserve both entries where semantically valid |
| User profile fields | Field-level merge where safe; otherwise ask user |
| Inventory quantities | Domain transaction/adjustment model; never blind last-write-wins |
| Financial records | Preserve immutable entries; correction as a new event |
| Documents | Version files; retain prior version and explicit restore |
| Tasks/checklists | Merge independent fields; surface incompatible state changes |
| Family permissions | Server-authoritative; revocation takes precedence |
| Payments/external actions | Idempotency and provider reconciliation; never replay blindly |

These are defaults for design, not a substitute for module-specific rules.

## 5. Conflict resolution UI

Show what changed, by whom where appropriate, and the consequences of each choice. Offer keep mine, use latest or merge only when semantically safe. Preserve a recoverable copy until resolution. Do not silently discard edits.

## 6. Deletion and tombstones

Propagate deletions with tombstones and version checks so old devices do not resurrect removed records. Respect retention and legal holds. Revoke access independently from eventual content deletion.

## 7. Reliability patterns

Use transactional outbox/inbox patterns for durable events where needed. Enforce idempotency at the server boundary. Dead-letter repeated failures with operator visibility and safe replay tooling. Never let a queue replay a non-idempotent financial or legal action without reconciliation.

## 8. Recovery tests

Simulate duplicated, reordered and delayed messages; clock skew; intermittent connectivity; concurrent edits; permission revocation; schema upgrade; device loss; server restore; and interrupted migration. Measure queue age, conflict rate and sync success.
