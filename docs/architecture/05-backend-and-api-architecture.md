# Backend and API Architecture

- Status: Proposed architecture baseline; framework and deployment choices require validation
- Primary candidate: Python with FastAPI, PostgreSQL and OpenAPI contracts

## 1. Backend responsibilities

The backend provides identity-aware APIs, domain services, workflow orchestration, data persistence, integration adapters, notifications, audit and operational controls. It is the authoritative enforcement point for permissions and consequential actions.

## 2. Logical service boundaries

| Service boundary | Responsibilities |
|---|---|
| API edge | Routing, request limits, versioning, correlation IDs |
| Identity and access | Authentication, sessions, authorisation and recovery |
| User and family | Profiles, preferences, family membership and sharing |
| Service catalogue | Module metadata, availability and search indexing |
| Module domain services | Business rules and records owned by each module |
| Document service | Upload, scanning, metadata, versions and access |
| Workflow engine | Durable multi-step workflow state and confirmations |
| AI Mitra gateway | Model abstraction, prompt policy, tool registry and safety |
| Offline sync API | Change upload/download, cursor and conflict resolution |
| Notification service | Preferences, scheduling and delivery adapters |
| Integration adapters | UPI, government, eSign, weather, logistics and other providers |
| Audit and risk | Security events, action audit and risk signals |
| Admin/support | Restricted operational and support workflows |

Start with a modular monolith if it reduces operational complexity; preserve domain boundaries so selected services can be separated later. Microservices are not a default requirement.

## 3. API conventions

- REST/JSON with OpenAPI is the initial candidate for synchronous APIs.
- Version public contracts and define deprecation windows.
- Use consistent error envelopes, pagination, filtering and validation.
- Include request/correlation IDs and structured, privacy-safe logs.
- Apply authentication and server-side authorisation to every protected endpoint.
- Use idempotency keys for retryable commands and payment-related operations.
- Use webhooks only with signature verification, replay protection and reconciliation.
- Use asynchronous events for durable background work where justified.

## 4. Example resource families

Illustrative routes, subject to detailed API design:
- /v1/me and /v1/preferences
- /v1/families and /v1/families/{familyId}/members
- /v1/services and /v1/services/{moduleId}
- /v1/documents and /v1/documents/{documentId}
- /v1/tasks and /v1/reminders
- /v1/workflows and /v1/workflows/{workflowId}
- /v1/sync/changes and /v1/sync/acknowledgements
- /v1/assistant/sessions and /v1/assistant/tool-invocations
- /v1/notifications/preferences
- /v1/support/tickets

Do not expose internal database table names as public contracts.

## 5. Workflow execution and confirmation

1. Validate authenticated user, permission and request schema.
2. Create a durable workflow/action record.
3. Return a review summary for consequential actions.
4. Record explicit confirmation linked to the exact action payload/version.
5. Execute with an idempotency key.
6. Reconcile provider response or asynchronous callback.
7. Persist outcome and audit event.
8. Return confirmed, pending, failed or unknown state.

A changed payload invalidates an earlier confirmation. A timeout is not success.

## 6. AI Mitra integration

- AI Mitra accesses tools through a server-side allowlisted registry.
- Tool schemas define required inputs, permissions, side effects and confirmation policy.
- Model output is untrusted input; validate every tool call.
- Do not allow direct arbitrary SQL, unrestricted network access or unrestricted file access.
- Enforce user and family scopes independently of model context.
- Separate informational answers from workflow execution.
- Record minimal audit metadata for consequential tool invocations.

## 7. Security and reliability

- TLS for transport and managed encryption at rest.
- Secure secret storage and rotation.
- Rate limits, abuse detection and input validation.
- Least-privilege service identities.
- Dependency and container scanning.
- Backups, restore tests, health checks and incident response.
- No sensitive values, tokens or document contents in ordinary logs.

## 8. API quality gates

Every endpoint requires schema validation, authorisation tests, error-path tests, rate-limit policy, audit requirements, OpenAPI documentation and compatibility review. Consequential workflows require idempotency and duplicate-execution tests.

## 9. Open decisions

- Modular monolith package boundaries and runtime.
- REST-only versus selective event/stream interfaces.
- Authentication provider and token/session model.
- Background job and event infrastructure.
- Object storage, malware scanning and document processing.
- API gateway and rate-limit implementation.
- Hosting, scaling, residency and observability providers.
