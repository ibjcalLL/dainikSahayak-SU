# API deployment and Stable Release readiness

## Reproducible build

The API uses Node.js 24 and a committed npm lockfile. Build the multi-stage image with the supplied Dockerfile. The runtime image runs as the unprivileged `node` user and contains only production dependencies and compiled output.

## Local-only Compose

`compose.yaml` is for local development. Its PostgreSQL password is deliberately a conspicuous local-only placeholder and must never be reused. Ports are bound to loopback. Do not expose this Compose stack to the public internet.

## Production blockers

The current API is not approved for production or real personal data. Before Stable Release, implement and verify:

1. External identity provider, authentication, secure session lifecycle, account recovery and MFA policy.
2. Authorization middleware enforcing role and resource ownership on every protected route; the current role table is only a data foundation.
3. Per-module API contracts, validation, ownership, rate limits, idempotency and authorization for all approved service modules.
4. Privacy notices, lawful basis/consent management, data subject workflows, retention schedules, deletion and export.
5. Field-level encryption and key rotation for classified personal data; TLS between services and database.
6. Dedicated migration/runtime database roles, least-privilege grants, secret manager integration and credential rotation.
7. Offline sync conflict resolution, replay protection and module-specific data rules.
8. Structured redacted logs, metrics, alerting, audit access controls and incident response.
9. Encrypted backups, point-in-time recovery, restore drills, documented RPO/RTO and disaster recovery.
10. Independent architecture, security, privacy, accessibility and QA reviews plus production load and failure testing.

The initial migration intentionally contains core account references, language/accessibility preferences, consent history, role assignments, minimised audit events and offline operation receipts. It does not invent the detailed schemas for 102 distinct service modules. Those schemas require approved data classification and module-specific acceptance criteria.

## Release gates

- Prototype: web and unsigned Android debug build may be used with synthetic data only.
- Stable Release: requires the blockers above, production hosting and identity choices, reviewed migrations, signed release build, legal/privacy approvals, and owner acceptance.
