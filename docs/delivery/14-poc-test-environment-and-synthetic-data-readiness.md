# POC Test Environment and Synthetic Test-Data Readiness Plan

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 06
- Version: 0.1
- Status: Draft; environment, security and engineering approval pending
- Scope: Isolated technical POC only; no production environment or data

## 1. Purpose

Define the minimum environment and synthetic-data controls required before executing the first technical vertical slice. This plan complements the POC plan and blueprint; it does not authorise implementation or select the final technology stack.

## 2. Environment tiers

| Tier | Purpose | Permitted data | External access |
|---|---|---|---|
| Developer local | Individual implementation and unit tests | Generated synthetic fixtures | Disabled by default; explicitly allowlisted dependencies only |
| Shared integration | API/client integration and cross-client tests | Resettable synthetic accounts and records | No production provider credentials or production systems |
| CI | Repeatable automated checks | Ephemeral synthetic fixtures | Restricted package registries and test dependencies |
| Evidence archive | Retain approved POC reports | Redacted logs, test outputs, screenshots with synthetic data | Read access limited to reviewers |

No production or staging environment is required for this POC. Do not connect the POC to production systems, production identity tenants, real payment rails or government services.

## 3. Environment inventory template

Complete and approve one record for each environment before use.

| Field | Required value |
|---|---|
| Environment ID/name | Unique, non-sensitive identifier |
| Purpose and owner | Named accountable owner |
| Repository and commit | Exact repository, branch and commit SHA |
| Runtime/toolchain | Exact versions and lockfile reference |
| OS / device / browser | Exact versions and model where relevant |
| Backend/database | Version, configuration profile and isolation method |
| Network profile | Online, offline, latency/loss profile |
| Secrets | Secret names/locations only; never values |
| Data seed/version | Fixture package version and reset method |
| Access | Named users/roles and expiry |
| Logging | Destinations, redaction and retention |
| Backup/reset | Procedure, owner and verification |
| Approval | Reviewer, date and decision |

Do not record credentials, tokens, private keys, personal data or unredacted environment dumps in this register.

## 4. Synthetic test-data policy

### Allowed data

- Clearly fictional names, task titles and descriptions.
- Reserved test email domains and non-routable/test identifiers.
- Generated UUIDs and deterministic fixture IDs.
- Artificial dates, amounts and addresses that cannot reasonably identify a real person.
- Purpose-built test documents only when file handling is under test; no real identity documents.
- Explicitly labelled test account identities such as poc-user-a and poc-user-b.

### Prohibited data

- Real user, family, employee, customer or patient information.
- Actual Aadhaar, PAN, bank, card, UPI, phone or government identifiers.
- Production credentials, access tokens, private keys or recovery codes.
- Real health records, legal case documents, financial statements or private correspondence.
- Data copied from production, customer support, public dumps or scraped personal profiles.
- Real provider transactions or notifications.

Synthetic fixtures must not accidentally resemble live credentials or valid official identifiers. Use invalid test formats where possible.

## 5. Minimum fixture set

| Fixture | Contents | Required test purpose |
|---|---|---|
| Account A | Synthetic user and session | Owner-scoped positive access |
| Account B | Different synthetic user and session | Cross-account denial |
| Task set A | Open, completed and archived tasks | List, filter and lifecycle |
| Long-text task | Boundary-length title/description | Validation and layout |
| Unicode task | Bengali and Devanagari text, punctuation | Storage, search and rendering |
| Offline outbox | Pending create/update operations | Durable local persistence |
| Duplicate operation | Repeated operation ID | Idempotency |
| Conflict pair | Same base version, distinct edits | Conflict detection/resolution |
| Malformed payloads | Invalid enum, oversize and unknown fields | Validation and safe errors |
| AI proposal | Allowlisted and disallowed tool requests | Tool enforcement and confirmation |
| Permission scenarios | Granted, denied, revoked | Permission handling |
| Failure scenarios | Timeout, server error, process restart | Unknown/pending/retry state |

Fixtures must be deterministic and versioned. Keep generated fixture content in source control only if it is demonstrably synthetic and reviewed.

## 6. Reset, retention and disposal

- Provide a repeatable command or documented procedure to reset the shared test database and local client stores.
- Reset must require an explicit environment identifier and refuse to run against any production-like endpoint.
- Account switching must not expose the previous account's local records.
- Logout must follow the approved POC policy for local cache purge or lock.
- Evidence retention period must be approved before execution; remove temporary raw logs and test data when no longer required.
- Record reset execution, operator, environment and outcome.
- If prohibited data or secrets are discovered, stop, restrict access, remove the exposure, rotate affected credentials and document the incident.

## 7. Network and fault simulation

Define repeatable profiles rather than relying on ad hoc toggling:
- Stable online.
- Fully offline before local mutation.
- Disconnect after local persistence but before request acknowledgement.
- Timeout after server commit but before client response.
- High latency and intermittent packet loss.
- Reconnect with duplicate queued operation delivery.
- Server unavailable during retry.
- Concurrent update from a second client.

Record exact tools/settings and profile values used. A timeout after commit must prove idempotent replay; a timeout is not evidence of failure or success until reconciled.

## 8. Environment security controls

- Separate local, integration and CI configuration.
- Use least-privilege, short-lived test credentials.
- Keep secrets in approved secret storage or local ignored files.
- Apply transport security in shared environments.
- Restrict shared integration environment access to named testers.
- Do not expose debug consoles or database ports publicly.
- Redact logs and disable content capture by default.
- Pin dependencies and scan for known vulnerabilities and committed secrets.
- Use isolated database schemas/instances and explicit teardown.
- Verify that reset scripts cannot target production.

## 9. Readiness gate

Environment readiness passes only when:
1. Each environment has an owner and inventory record.
2. Exact toolchain and target matrix are recorded.
3. Synthetic fixtures are reviewed and deterministic.
4. Reset and account-switch behaviour are tested.
5. No production credential or real personal data is present.
6. Network failure profiles are reproducible.
7. Access, logging, retention and evidence controls are approved.
8. Security reviewer signs off the isolation boundary.

## 10. Open decisions

- Named environment owner and security reviewer.
- Exact developer OS/runtime versions.
- Android model/OS matrix and browser versions.
- CI runner and artifact retention configuration.
- Database isolation and reset mechanism.
- Synthetic fixture generator and versioning method.
- Evidence retention period and access list.
- Network simulation tooling and approved profile thresholds.

## 11. Status

This document defines readiness requirements only. No environment, fixture set, test account, CI runner, device matrix or network simulation is claimed to exist or have passed validation.
