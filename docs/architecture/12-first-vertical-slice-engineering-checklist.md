# First Vertical-Slice Engineering Implementation Checklist

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 05
- Version: 0.1
- Status: Draft checklist; no implementation is asserted
- Blueprint: docs/delivery/12-first-technical-vertical-slice-blueprint.md

## 1. Purpose

Translate the first technical vertical-slice blueprint into implementation checklists for API, data, client, offline sync, AI Mitra, security, QA and developer experience. This checklist is scoped to the isolated POC with synthetic data only.

## 2. Repository and developer environment

- [ ] Confirm approved technology choices after POC design/ADR review.
- [ ] Create the smallest monorepo layout needed for web, Android, backend and shared contracts.
- [ ] Pin runtime, SDK, package manager and dependency versions.
- [ ] Add safe environment-example files and startup-time configuration validation.
- [ ] Add local developer setup and reset instructions.
- [ ] Add synthetic fixture generation and deterministic seed data.
- [ ] Add formatting, lint, type-check and test commands.
- [ ] Add a clean-checkout verification script.
- [ ] Ensure no production credentials or real personal data are present.

**Completion evidence:** clean environment setup log, versions, test command output and repository review.

## 3. Backend/API checklist

- [ ] Define OpenAPI schemas for Task, TaskCreate, TaskPatch, TaskPage, SyncOperation, SyncResult, Conflict and Error.
- [ ] Define stable route and versioning conventions.
- [ ] Implement test identity middleware; derive owner from authenticated test session.
- [ ] Add server-side task ownership checks to every read/write path.
- [ ] Implement create/list/read/update/complete/archive.
- [ ] Validate title, description, enum values, body size and unknown fields.
- [ ] Implement optimistic concurrency with expected version or ETag.
- [ ] Implement idempotency key/operation ID storage and replay-safe responses.
- [ ] Implement change feed cursor and acknowledgement rules.
- [ ] Implement conflict response and explicit resolution endpoint.
- [ ] Add pagination, bounded query parameters and stable error codes.
- [ ] Add privacy-safe correlation and audit metadata.
- [ ] Add API contract and negative authorisation tests.
- [ ] Add API documentation generated from the reviewed contract.

**Completion evidence:** OpenAPI artifact, API tests, two-user isolation report and idempotency/conflict test report.

## 4. Data and migration checklist

- [ ] Define schema and ownership for tasks, sync operations, cursors, conflicts and audit events.
- [ ] Add database constraints for IDs, versions, owner scope and uniqueness.
- [ ] Add migration tool and versioned migrations.
- [ ] Define tombstone and retention behaviour.
- [ ] Define transaction boundary for mutation plus idempotency record plus audit metadata.
- [ ] Add indexes based on measured POC query paths.
- [ ] Test migration from empty database and prior schema.
- [ ] Test restore from synthetic backup.
- [ ] Verify account deletion/reset and test-data cleanup.

**Completion evidence:** schema diagram, migrations, constraint tests and restore/reset report.

## 5. Shared client and UI checklist

- [ ] Create app shell and canonical navigation routes.
- [ ] Add visible synthetic-account indicator.
- [ ] Add locale selector and resource loading/fallback.
- [ ] Implement task list, detail and editor views.
- [ ] Implement validation and loading/empty/error states.
- [ ] Implement accessible labels, focus order and keyboard operation.
- [ ] Implement pending/synced/failed/conflict status with text and icon, not colour alone.
- [ ] Implement conflict comparison and user choice screen.
- [ ] Implement sync status screen and safe retry affordance.
- [ ] Ensure Android and web use the same API and sync contracts.
- [ ] Add responsive layout and text scaling checks.

**Completion evidence:** screenshots or recorded runs on agreed targets, component tests and accessibility review.

## 6. Local storage and offline sync checklist

- [ ] Select and validate SQLite/IndexedDB implementation libraries.
- [ ] Define account-scoped local database/cache namespaces.
- [ ] Persist local task mutation and outbox operation atomically.
- [ ] Generate stable operation IDs and preserve them across retries.
- [ ] Distinguish local-pending from server-confirmed state.
- [ ] Implement retry/backoff with bounded retry and user-visible failure.
- [ ] Implement server cursor handling and duplicate event suppression.
- [ ] Detect stale base version and persist conflict snapshot.
- [ ] Implement explicit resolution as a new versioned operation.
- [ ] Test airplane mode, process kill/restart, reconnect and account switch.
- [ ] Verify no private task cache is shared across test accounts.

**Completion evidence:** offline test matrix, sync logs with redacted payloads and conflict convergence report.

## 7. AI Mitra checklist

- [ ] Implement a typed allowlist of POC tool names and schemas.
- [ ] Default to help/read-only mode until write path gates pass.
- [ ] Validate every tool request on backend; never trust model-supplied identity.
- [ ] Restrict data retrieval to the currently authorised task/context.
- [ ] Bind proposed change to task ID and expected version.
- [ ] Render exact before/after preview.
- [ ] Require explicit user confirmation for the exact payload.
- [ ] Invalidate confirmation when payload/version changes.
- [ ] Ensure cancel, denial, timeout and model failure cause no mutation.
- [ ] Record safe tool invocation outcome without task content.
- [ ] Test prompt injection and unlisted tool invocation attempts.

**Completion evidence:** tool contract, allowlist tests, confirmation/cancel tests and abuse-test report.

## 8. Security, privacy and resilience checklist

- [ ] Complete POC threat review and abuse-case register.
- [ ] Test cross-account ID substitution on all routes.
- [ ] Validate input, output encoding and request limits.
- [ ] Review local storage, caches, service worker and logout behaviour.
- [ ] Scan secrets, dependencies and source.
- [ ] Inspect application, server and crash logs for sensitive values.
- [ ] Test permission denial/revocation for microphone and file/camera spikes.
- [ ] Verify network timeout returns pending/unknown rather than false success.
- [ ] Document local data reset and synthetic fixture disposal.
- [ ] Record severity, owner and retest evidence for findings.

**Completion evidence:** security checklist, scan reports, log inspection and issue disposition.

## 9. QA and CI checklist

- [ ] Unit tests for domain validation and state transitions.
- [ ] API contract tests and server integration tests.
- [ ] Component tests for task forms and sync states.
- [ ] Browser end-to-end tests for primary task journey.
- [ ] Android smoke/instrumentation tests for launch, storage and permissions.
- [ ] Cross-client sync and concurrency tests.
- [ ] Five-language rendering and human terminology review.
- [ ] Keyboard/screen reader/text scaling review.
- [ ] Performance baseline on agreed lower-end device and constrained network.
- [ ] CI runs lint, types, unit, API, web build and Android build as applicable.
- [ ] Seed a known defect to verify CI fails correctly.
- [ ] Retain test reports and build artifacts with commit SHA.

**Completion evidence:** green CI run plus failure-injection proof and test evidence dossier.

## 10. Definition of done

The vertical slice is complete only when:
- Every in-scope acceptance criterion has a linked passing test or signed manual review.
- Cross-account access tests pass.
- Offline durability, idempotency and conflict tests pass.
- No silent overwrite or false server-success state is observed.
- AI Mitra allowlist and confirmation controls pass or write tools remain disabled.
- No unresolved critical security/privacy issue remains.
- Language/accessibility review is recorded.
- Clean setup and reproducible build succeed.
- Known limitations and deferred production work are documented.
- Technical decision authority reviews the evidence and updates ADR status.

## 11. Deferred production requirements

The POC does not deliver production identity, production key management, operational SLOs, production backup strategy, disaster recovery certification, provider integrations, app-store release, full security assessment, legal compliance review or broad module implementation. These require separate work packages and approval.
