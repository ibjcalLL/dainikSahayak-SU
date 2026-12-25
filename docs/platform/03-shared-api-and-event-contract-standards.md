# Shared Platform API and Event Contract Standards

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-03 — Capability mapping and contract governance
- Version: 0.1
- Status: Proposed standards for architecture review; not an implementation specification
- Related: `docs/architecture/05-backend-and-api-architecture.md`, `docs/platform/02-capability-to-module-traceability-matrix.md`

## 1. Purpose and governing rules

This document defines the minimum contract discipline for shared capabilities and module-to-platform interactions.

1. Each domain has one authoritative owner for its data and business rules.
2. Consumers use documented, versioned APIs or events; no cross-domain database writes.
3. Authentication is not authorisation: every request is checked against user, tenant/family, resource and action scope.
4. Shared capabilities are reusable services, not owners of module-specific business decisions.
5. External providers are accessed only through isolated adapters with explicit approval and provenance.
6. A contract is not approved merely because an example route or schema appears in documentation.

## 2. Contract inventory

Every API or event contract must have a registry entry containing:

| Field | Requirement |
|---|---|
| Contract ID | Stable unique identifier |
| Producer / owner | Single accountable domain |
| Consumers | Named modules/platform services |
| Interface | REST request/response, webhook, or internal event |
| Version | Explicit major/minor compatibility policy |
| Schema | Machine-readable request, response or event schema |
| Data classification | Public, internal, personal, sensitive or restricted, with rationale |
| Permission scopes | Required action/resource scopes and subject context |
| Side effects | Read, local write, external side effect or irreversible action |
| Idempotency | Required key and retention window for retryable commands |
| Offline behaviour | Supported, deferred, prohibited or read-only; conflict policy |
| Failure semantics | Retryability, timeout, unknown outcome and recovery |
| Audit | Minimum event metadata; never log secrets or full sensitive payloads |
| SLO / owner | Proposed reliability target and operational contact |
| Deprecation | Consumer notice, migration and retirement policy |

## 3. REST/JSON conventions

REST/JSON with OpenAPI remains the candidate synchronous interface; framework choice is not locked.

- Use a versioned prefix such as `/v1` for public client contracts.
- Use resource-oriented paths and explicit command endpoints for state transitions.
- Validate request and response schemas at boundaries.
- Use UTC ISO-8601 timestamps and opaque stable IDs.
- Use cursor pagination for large or changing collections.
- Define maximum payload size, upload policy, rate limit and timeout per operation.
- Return a consistent error envelope with machine-readable code, safe message, correlation ID and retry guidance.
- Do not expose database table names, internal stack traces, provider secrets or raw provider errors.
- Use optimistic concurrency (for example, an entity version or ETag) where simultaneous edits are possible.

Illustrative error envelope (field names are a proposal):
```json
{
  "error": {
    "code": "VALIDATION_FAILED",
    "message": "Please review the highlighted fields.",
    "correlation_id": "opaque-id",
    "retryable": false,
    "field_errors": []
  }
}
```

## 4. Command, idempotency and confirmation contract

For any retryable command with a write or external side effect:

1. Client creates a unique idempotency key per intended operation.
2. Server binds the key to authenticated actor, operation type and canonical payload hash.
3. Reuse with the same payload returns the original operation/result; reuse with a different payload is rejected.
4. Server creates a durable operation record before external execution.
5. Consequential actions return a reviewable preview with an expiry and exact payload/version.
6. Confirmation is bound to that exact payload/version and actor; changed data invalidates confirmation.
7. Provider timeout produces `UNKNOWN` or `PENDING_RECONCILIATION`, never success by assumption.
8. Reconciliation resolves final state and emits an audit event.

Suggested operation states: `DRAFT`, `AWAITING_CONFIRMATION`, `QUEUED`, `PROCESSING`, `PENDING_PROVIDER`, `CONFIRMED`, `FAILED`, `CANCELLED`, `UNKNOWN`, `REQUIRES_RECONCILIATION`.

## 5. Event contract conventions

Use events only when asynchronous decoupling is justified. Event delivery is assumed at-least-once, not exactly-once.

Required event envelope:

| Field | Meaning |
|---|---|
| event_id | Globally unique event identifier |
| event_type | Stable namespaced event name |
| event_version | Schema version |
| occurred_at | UTC event time |
| producer | Authoritative producer domain |
| subject_id | Opaque entity reference; avoid personal values |
| tenant_scope | Minimum tenant/family boundary needed |
| correlation_id | End-to-end workflow trace |
| causation_id | Command/event that caused this event |
| data_classification | Classification label |
| payload | Versioned, minimal business facts |

Consumers must deduplicate by event ID, validate schema, enforce scope, tolerate reordering where applicable and use a dead-letter/replay process with access controls. Events must not contain credentials, payment PINs, full identity numbers or document contents unless a separately reviewed exceptional design justifies it.

## 6. Capability responsibility resolutions

| Capability pair / group | Canonical boundary |
|---|---|
| 09 Reminders and intelligent notifications vs 27 Smart Notification Delivery | Capability 09 owns reminder scheduling, recurrence, timezone and due-state. Capability 27 owns channel routing, templates, provider delivery, receipts, retries and opt-out enforcement. |
| 11 Verified UPI payment integration vs 26 UPI Payment Gateway Adapter | Capability 11 owns the user/business-facing verified payment experience and payment policy. Capability 26 owns the technical provider adapter, signed callbacks, idempotency and reconciliation interface. Neither owns seller order state. |
| 01 Voice assistant, 04 AI Q&A, 07 speech services, 29 Voice Command Workflow Engine | 01 owns assistant interaction/orchestration; 04 owns grounded Q&A/retrieval; 07 owns speech-to-text/text-to-speech adapters; 29 owns typed intent-to-workflow routing and confirmation. Module APIs remain authoritative. |
| 03 Offline modes, 10 secure local database, 36 backup/disaster recovery | 03 owns offline operation/sync policy; 10 owns local persistence and encryption primitives; 36 owns backup/restore orchestration and recovery evidence. |
| 17 Privacy controls, 33 Data Import/Export, 36 Backup | 17 owns user privacy requests and lifecycle policy; 33 owns validated data transfer jobs; 36 owns protected backup copies and restore. Deletion must propagate under documented retention/legal-hold rules. |

## 7. AI Mitra tool contract

Every callable tool must declare:
- stable tool ID and version;
- owning module and endpoint;
- allowed roles/scopes and resource-level checks;
- typed input/output schema and data classification;
- whether it reads, drafts, writes or causes an external side effect;
- confirmation level and exact preview fields;
- timeout, idempotency and cancellation behaviour;
- safe error/status vocabulary;
- audit metadata and evaluation cases.

Model-generated arguments are untrusted. The server validates every argument and independently re-checks permissions. No direct SQL, arbitrary URL fetch, unrestricted file access or privilege delegation through conversation context.

## 8. Contract lifecycle and approval

1. Draft owner and consumers.
2. Threat/privacy and domain review proportional to risk.
3. Schema linting and compatibility tests.
4. Contract review and explicit approval.
5. Publish version and migration notes.
6. Monitor usage/errors without sensitive payload capture.
7. Deprecate with notice and consumer migration.
8. Retire only after consumer inventory and data migration are verified.

Breaking changes require a new major version or an explicitly approved migration plan. Additive optional fields may be minor only when consumers safely ignore unknown fields. Never silently reinterpret an existing field.

## 9. Minimum test suite

- Schema-valid and invalid requests/events.
- Authentication, resource scope and cross-family isolation.
- Duplicate idempotency key and payload mismatch.
- Timeout, retry, replay, out-of-order event and reconciliation.
- Version compatibility and unknown-field handling.
- Consent revoked during a workflow.
- Offline queue prohibited for online-only side effects.
- Audit/log redaction and sensitive-data leakage.
- AI tool misuse, prompt injection and malformed model arguments.
- Accessibility/localisation of user-visible errors and confirmations.

## 10. Open decisions

- Contract registry tooling and ownership.
- REST versus event transport implementation.
- Event broker/queue and schema registry.
- API authentication/token model and service identity.
- Numeric SLOs, retention periods and idempotency-key expiry.
- Contract approval board and named accountable owners.

**Disposition:** Proposed shared contract baseline. No runtime API, event broker, provider adapter or automated contract test is implemented by this document.
