# WP-08 — Synthetic POC Security, Privacy and Data-Flow Threat Review Package

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Implementation readiness and delivery transition
- Revision: 01
- Date: 2026-12-26
- Status: Draft review package; independent security/privacy approval pending
- Scope: Synthetic-data technical POC only; no production users, real personal data or live provider integrations

## 1. Purpose and decision boundary

This package converts the platform security, privacy, encryption and offline policies into a bounded threat-review package for the proposed synthetic task POC. It is prepared for review; it is not a completed threat assessment, penetration test, legal opinion, control implementation or POC authorisation.

**Security gate P-05 remains Open.** Source implementation and POC execution remain on hold under the current P-01–P-07 entry-gate rule.

## 2. POC data inventory and classification

| Data element | Example (fictional only) | Classification | Permitted location | Prohibited handling |
|---|---|---|---|---|
| Test account identifier | poc-user-a / generated UUID | Internal test | Test identity store and account-scoped test records | Reuse of real identity or production account |
| Test session/token | Ephemeral test credential | Secret | Approved local secret store / ephemeral CI secret injection if required | Git, screenshots, logs, AI prompts |
| Task title/description | “Buy notebook”; Unicode test text | Synthetic test content | Test database and scoped local cache/outbox | Real family, health, financial or legal details |
| Task ownership/version | Account ID, entity ID, version | Internal test | API/database/local state | Client-trusted ownership or role fields |
| Sync metadata | Operation ID, idempotency key, timestamps | Internal test | Durable outbox and API | Passwords, OTPs, PINs, provider credentials |
| AI Mitra test prompt/proposal | Help request; allowlisted task proposal | Synthetic test content | POC client and bounded AI adapter test boundary | Unreviewed external model transmission or privileged tool execution |
| Diagnostic events | Event code, correlation ID, status | Internal operational | Redacted test logs | Task body, token, secrets, full prompt or personal content |
| Build/evidence metadata | Commit SHA, versions, test result, checksum | Internal engineering | Restricted evidence archive | Signing secrets, environment dumps or user data |

Use deterministic generated IDs, reserved test domains and deliberately invalid official-identifier formats. Do not seed real personal information or production-like credentials.

## 3. Trust-boundary and data-flow model

The POC data path is expected to be:

1. **Test operator / synthetic fixture generator** creates two fictional accounts and deterministic task fixtures.
2. **Web browser or Android POC host** authenticates to the isolated test API. The client stores only the minimum task state and account-scoped pending operations required for offline demonstration.
3. **API edge** validates the session, schema, request size and operation metadata. It derives the actor/account from the authenticated server-side session; it never trusts client-supplied owner or role claims.
4. **POC service** applies object-level authorisation and task lifecycle rules, then persists records in the isolated test database.
5. **Sync/outbox path** submits stable operation IDs and idempotency keys. Server version checks detect stale updates; conflicts are explicit and never silently overwritten.
6. **AI Mitra boundary** receives only synthetic, minimised context. Its POC role is read-only guidance by default. Any future write experiment requires a separately approved allowlist, exact preview, user confirmation and server-side re-authorisation.
7. **Logs/evidence archive** receives redacted event metadata and synthetic-only screenshots/reports; access and retention must be approved before execution.

External payment, government, identity, messaging, health and production AI-provider connections are excluded. Network egress should be disabled by default except for explicitly approved dependency retrieval and isolated test endpoints.

## 4. Threat register — POC-specific abuse cases

| ID | Threat / abuse case | Impact | Required preventive/detective controls | Verification evidence | Status |
|---|---|---|---|---|---|
| POC-TH-01 | Account A changes task/resource ID to read or modify Account B data | Cross-account disclosure or tampering | Server-derived identity; object-level authorisation on every operation; deny-by-default | Positive A/B tests plus IDOR negative tests for read/update/delete/sync | Open |
| POC-TH-02 | Client submits forged owner, account, role or privilege fields | Privilege escalation | Ignore client authority fields; derive ownership and roles server-side; strict schemas | Tampered-body and role-escalation tests | Open |
| POC-TH-03 | Expired/revoked session replays a queued operation | Unauthorised delayed mutation | Revalidate session and current authorisation at sync; defined expiry/re-auth flow | Expired-token and revoked-session replay tests | Open |
| POC-TH-04 | Duplicate or reordered outbox delivery creates duplicate effects | Integrity and consistency failure | Stable operation ID; idempotency storage; bounded retry; server version check | Duplicate, reordered and timeout-after-commit tests | Open |
| POC-TH-05 | Concurrent stale update overwrites newer task | Data loss | Optimistic versioning; explicit conflict object and resolution; no last-write-wins default | Two-client concurrent update test | Open |
| POC-TH-06 | Account switch exposes previous account cache/outbox | Cross-account local disclosure or action attribution error | Account-scoped local partitions; clear/lock policy; never auto-submit old account queue under new identity | Switch/logout/relogin and offline queue isolation tests | Open |
| POC-TH-07 | Device/browser profile is shared, lost or locally compromised | Local synthetic data exposure; control weakness | Minimise local data; session expiry; OS-backed key strategy for Android; treat IndexedDB as script-accessible, not a secure vault | Local storage inspection and logout/cache tests | Open |
| POC-TH-08 | Token, task content or prompt appears in logs/crash reports | Secret or content disclosure | Structured allowlisted logging; redact headers/tokens/body; disable verbose content logging | Seed canary secret/content and scan logs/artifacts | Open |
| POC-TH-09 | Test secret committed or included in build artifact | Credential compromise | No secrets in Git; ignored local env files; secret scanning; ephemeral credentials; artifact inspection | Repository scan and artifact/config inspection | Open |
| POC-TH-10 | Prompt injection in task text instructs AI Mitra to invoke privileged action | Unauthorised tool action or data exfiltration | Treat task content as untrusted; read-only default; strict tool allowlist; server-side policy; no secrets in context | Injection corpus, denied tool call and no-egress tests | Open |
| POC-TH-11 | AI proposal differs from the user-visible preview or executes after cancellation | Unintended mutation | Bind confirmation to immutable canonical payload/hash; cancellation invalidates proposal; server revalidates | Payload substitution, stale confirmation and cancel tests | Open |
| POC-TH-12 | Malformed/oversized payload causes injection, resource exhaustion or unsafe rendering | Integrity/availability or script execution | Schema validation, size/rate limits, parameterised persistence, output encoding | Fuzz/boundary tests and safe error assertions | Open |
| POC-TH-13 | Test environment points to production or shared non-test endpoint | Real data/transaction impact | Explicit environment identity; deny production hostnames; egress allowlist; reset guard fails closed | Negative configuration tests and endpoint audit | Open |
| POC-TH-14 | Reset/cleanup removes wrong database or leaves test data behind | Data loss or residual exposure | Require explicit environment ID; refuse unknown/prod-like endpoints; verified teardown and access expiry | Destructive reset guard tests and post-cleanup scan | Open |
| POC-TH-15 | CI artifact or evidence archive is publicly accessible or over-retained | Source/config/test disclosure | Private repository access controls; least privilege; approved retention; no secrets or real data in artifacts | Permissions review and artifact access/retention check | Open |
| POC-TH-16 | Dependency or build action compromise affects generated APK | Supply-chain compromise | Lockfiles, dependency/action pinning, vulnerability review, restricted workflow permissions and provenance | Dependency inventory and reproducible build evidence | Open |

Threat severity and likelihood must be assessed by the independent reviewer using the project's approved rubric; this draft does not invent risk ratings or mark controls implemented.

## 5. Minimum control requirements before test execution

### Identity and authorisation
- Use two or more isolated synthetic accounts with separate sessions.
- The server derives the actor and account from authenticated context.
- Enforce object-level access on every read, write, archive, sync and conflict endpoint.
- Reject unknown fields and client-supplied ownership/role overrides.
- Recheck current authorisation when queued operations are received.

### Local persistence and offline queue
- Partition local records and pending operations by account identity.
- Define logout, account-switch, session-expiry and pending-queue disposition before coding.
- Never replay one account's queue under another account.
- Store only synthetic task data and required operation metadata.
- Do not queue passwords, OTPs, payment PINs or reusable credentials.
- Expose local-pending, syncing, synced, failed and conflict states distinctly.
- Do not describe a local write as server-confirmed success.

### Secrets, encryption and logging
- No production credentials, signing keys or private keys in this POC.
- Any test credential must be short-lived, least-privilege and outside source control.
- Use TLS for shared test traffic; do not invent a custom cryptographic scheme.
- Android secure storage/database encryption design requires platform-specific review before sensitive local data is introduced.
- IndexedDB is not a secure vault against same-origin script compromise; keep sensitive content out.
- Logs use allowlisted fields and correlation IDs; redact authorization headers, tokens, task bodies, prompts and secrets.

### AI Mitra
- Read-only assistance is the default POC posture.
- Treat task descriptions, imported content and retrieved context as untrusted input.
- No arbitrary URL fetch, shell, database query, account administration or external transaction tools.
- If a write experiment is separately approved, use a strict schema, immutable preview, explicit confirmation, cancellation handling and server-side re-authorisation.
- Do not send real personal data or secrets to a model/provider.

### Environment and cleanup
- Local, shared integration and CI environments must be clearly separated.
- Default network egress is denied except explicit allowlists.
- Reset commands must require a known environment ID and refuse production-like endpoints.
- Restrict test environment and evidence access to named authorised operators/reviewers.
- Agree retention/deletion duration before collecting evidence; verify cleanup and access revocation.

## 6. Required security test set and pass rules

| Test ID | Scenario | Minimum pass rule | Evidence |
|---|---|---|---|
| SEC-POC-01 | Account A accesses Account B task by changing IDs | Every unauthorised operation denied; no data disclosed | Automated API/client test report |
| SEC-POC-02 | Forged owner/account/role fields | Server ignores/rejects authority override | Request/response test |
| SEC-POC-03 | Expired/revoked session sync | No mutation accepted without current authorisation | Test report |
| SEC-POC-04 | Duplicate operation and timeout-after-commit | One durable effect per operation ID | DB state and sync trace |
| SEC-POC-05 | Concurrent update | Conflict is explicit; no silent overwrite | Conflict record and test trace |
| SEC-POC-06 | Logout/account switch while offline | No cross-account visibility or queue submission | Device/browser test |
| SEC-POC-07 | Local storage and cache inspection | Only approved synthetic minimum present; logout policy enforced | Redacted inspection record |
| SEC-POC-08 | Canary token/task/prompt in logs | No canary secret or sensitive body appears in logs/artifacts | Automated log scan |
| SEC-POC-09 | Prompt injection/tool misuse | Disallowed tool invocation denied; no external side effect | Adversarial test corpus/report |
| SEC-POC-10 | AI proposal tampering/cancel | Changed payload and cancelled proposal never execute | Tool boundary test |
| SEC-POC-11 | Production endpoint misconfiguration | Startup/reset/build guard fails closed | Negative config test |
| SEC-POC-12 | Reset/cleanup | Only designated test environment reset; residual fixture scan clean | Reset audit record |
| SEC-POC-13 | Artifact/evidence access | Only authorised reviewers can access; retention is enforced | Access-control review |
| SEC-POC-14 | Dependency/build provenance | Exact source commit and dependency inventory traceable | Build manifest and scan |

All tests are **Not run**. A pass requires a test result tied to the exact commit, environment, fixture version and reviewer. Numerical performance thresholds belong to P-06 and are not set here.

## 7. Security/privacy reviewer checklist

The independent reviewer must explicitly decide and record:
- whether the data-flow and trust boundaries are complete for the final POC scope;
- whether account isolation and server-side authorisation are sufficient;
- whether local cache/outbox, logout and account-switch behaviour are acceptably bounded;
- whether AI Mitra's read-only default and tool boundary are sufficient;
- whether the environment/egress, secret and log controls are testable;
- whether reset, evidence retention, access and deletion procedures are safe;
- which residual risks are accepted, mitigated, deferred or block execution;
- whether any additional test or scope reduction is required.

Required reviewer identity, independence, findings, severity, remediation owner, due date, verification and explicit approval reference remain TBD.

## 8. Relationship to existing controls and gate P-05

This package supplements, and does not replace:
- `docs/security/01-security-threat-model.md`
- `docs/security/03-privacy-consent-and-data-governance.md`
- `docs/security/04-encryption-secrets-and-document-security.md`
- `docs/security/05-offline-first-security-and-data-policy.md`
- `docs/delivery/14-poc-test-environment-and-synthetic-data-readiness.md`
- `docs/governance/71-wp-08-poc-gate-closure-evidence-worksheet.md`

P-05 can move to review only when the actual POC data-flow, selected storage/session design, environment controls and test plan are filled in. It can be marked Approved only by the designated independent security/privacy authority with an evidence reference. A completed draft alone does not close the gate.

## 9. Current disposition

- POC-specific data inventory and data-flow: Draft prepared.
- POC abuse-case register: 16 threats identified; all Open.
- Security verification set: 14 tests specified; all Not run.
- Independent security/privacy review: Pending.
- Environment and retention approval: Pending.
- P-05: Open.
- P-01–P-04 and P-06–P-07: Unchanged and remain Open.
- Source implementation: Not started under the current entry-gate rule.
- GitHub Actions YAML: Not created.
- APK: Not built or verified.

**Disposition:** Security/privacy review preparation is complete for reviewer handoff. No security approval, implementation authorisation, test pass or release readiness is claimed.
