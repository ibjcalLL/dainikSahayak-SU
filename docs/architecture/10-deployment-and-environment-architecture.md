# Deployment and Environment Architecture

- Status: Proposed deployment model; provider selection and sizing remain open

## 1. Environment separation

| Environment | Purpose | Data rule |
|---|---|---|
| Local development | Individual developer work | Synthetic or anonymised data only |
| CI | Automated builds and tests | Ephemeral test data and isolated secrets |
| Development | Shared integration | Synthetic data; no production credentials |
| Staging | Release candidate validation | Production-like configuration; controlled test data |
| Production | Live user service | Real user data, strict access and monitoring |

Never copy production personal data into development or test environments without a separately approved, lawful and protected process.

## 2. Logical deployment components

- Web static application hosting/CDN.
- Backend API runtime.
- Background worker and scheduler.
- PostgreSQL database.
- Private object storage for documents and media.
- Cache or queue only where justified.
- Secret manager and key management.
- Centralised logs, metrics, traces and alerting.
- Backup storage isolated from normal application credentials.

The exact providers are not selected.

## 3. Network and access controls

- Enforce TLS and secure headers.
- Keep databases and object stores private.
- Use least-privilege service identities and short-lived credentials where possible.
- Separate administrative access from public application traffic.
- Restrict production access and audit privileged operations.
- Apply rate limits, abuse controls and network egress policies.

## 4. CI/CD and release flow

1. Pull request checks: formatting, lint, unit tests, type checks and secret scanning.
2. Build reproducible artifacts.
3. Run dependency, container and static security scans.
4. Deploy to development automatically after approved merge.
5. Promote to staging after integration tests.
6. Run acceptance, accessibility, migration and recovery checks.
7. Require authorised production approval.
8. Use staged rollout, health checks and rollback/forward-fix plan.

Database migrations must be backward-compatible with the application versions active during rolling deployment.

## 5. Mobile release

- Keep signing keys and Play credentials out of Git.
- Use separate debug and release signing.
- Prefer AAB for Play Store delivery.
- Maintain versioning, staged rollout, crash monitoring and rollback/disable strategy.
- Protect update compatibility with API and local schema versions.

## 6. Reliability and disaster recovery

Define service-level objectives, recovery time objective (RTO), recovery point objective (RPO), backup frequency, retention, encryption and restore testing before production. Test restore procedures; a successful backup job alone is not evidence of recoverability.

## 7. Cost and scaling

Start with the smallest secure architecture that meets measured needs. Track database, storage, bandwidth, AI inference, notification and observability costs. Add caching, replicas, queues or service separation only when metrics justify them.

## 8. Open decisions

- Cloud and hosting provider, region and data residency.
- Domain and DNS provider.
- Database and object storage managed services.
- CI/CD environment protection and approval rules.
- Monitoring and incident management provider.
- SLO, RTO and RPO targets.
- Backup retention and disaster recovery budget.
