# Threat Model and Security Control Matrix

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Security implementation and verification
- Revision: 01
- Date: 2026-12-26
- Status: Threat-model expansion for review; controls are requirements unless separately evidenced
- Data classification: Synthetic-data prototype only

## 1. Scope and assumptions

This matrix expands the initial platform threat model for the prototype and future Stable Release architecture. It covers browser and Android clients, API/backend, storage, synchronisation, AI Mitra, administrators, external providers and the software delivery chain.

Assumptions:
- Prototype uses synthetic demonstration data and has no production identity, payment or provider integration.
- The browser and Android client are untrusted execution environments.
- Server-side enforcement is authoritative; hiding a UI control is not authorisation.
- External provider responses, uploaded files, user prompts and retrieved documents are untrusted.
- Controls marked Required are not claims of implementation.

## 2. Protected assets and security objectives

| Asset | Classification target | Primary security objective | Minimum control |
|---|---|---|---|
| Credentials, recovery factors, sessions | Restricted | Confidentiality/integrity | Server-side authentication, MFA for privileged users, secure hashing, revocation |
| Identity and family records | Restricted | Confidentiality | Object-level authorisation, consent, encryption, access audit |
| Health, legal, education and employment data | Restricted | Confidentiality/integrity | Purpose limitation, least privilege, encryption, retention/deletion controls |
| Financial and transaction records | Restricted | Integrity/availability | Strong authorisation, idempotency, confirmation and reconciliation |
| Documents, signatures and uploads | Restricted | Confidentiality/integrity | Ownership checks, type/size validation, isolated scanning and safe preview |
| AI conversations and tool context | Sensitive | Confidentiality/integrity | Data minimisation, scoped context, prompt-injection defence, redaction |
| API/provider credentials and cryptographic keys | Critical secret | Confidentiality | Managed secret storage, access policy, rotation and audit |
| Backups and audit records | Restricted | Confidentiality/integrity/availability | Encryption, access isolation, retention, tamper detection and restore tests |
| Build and release artifacts | Controlled | Integrity | Dependency review, provenance, protected signing keys and release approval |

## 3. Trust-boundary map

| Boundary | Untrusted input crossing it | Required enforcement |
|---|---|---|
| Device OS ↔ application | Local files, intents, clipboard, notifications, rooted/modified device signals | Minimise permissions, validate input, protect local secrets, do not trust client assertions |
| Browser ↔ web app | URL parameters, storage, DOM input, extensions, cross-origin content | Output encoding, CSP, safe navigation, secure session design |
| Client ↔ API edge | All request bodies, headers, identifiers and retries | TLS, schema validation, authentication, rate limits, request-size limits |
| API ↔ service/database | User-controlled identifiers and query values | Server-side ownership checks, parameterised queries, least-privilege service identities |
| Service ↔ object storage/queue | File metadata, object keys, messages and event payloads | Scoped access, content validation, signed/expiring access where needed, idempotency |
| App ↔ AI model/provider | Prompts, retrieved content, model output and tool requests | Minimise disclosure, treat content as untrusted, validate output, server-side tool policy |
| Platform ↔ external provider | Webhooks, callbacks, provider status and credentials | Signature verification, replay defence, schema validation and reconciliation |
| Staff/admin ↔ control plane | Privileged requests and support data | MFA, just-in-time access, least privilege, dual control for high-impact operations |
| Source/build ↔ artifact/release | Dependencies, build scripts, CI inputs and signing material | Lockfiles, scanning, provenance, protected environments and restricted signing |

## 4. Threat-to-control matrix

| ID | Threat / abuse case | Affected surface | Required preventive control | Required detection / verification | Severity if exploitable |
|---|---|---|---|---|---|
| TM-01 | Credential stuffing or account takeover | Authentication | MFA options, throttling, breached-password controls, secure recovery | Login abuse tests, alert review, session revocation test | Critical |
| TM-02 | OTP brute force, replay or interception | OTP flow | Short expiry, single use, attempt limits, binding to transaction/session, secure delivery | Expiry/replay/rate-limit negative tests | Critical |
| TM-03 | Cross-account object access (IDOR/BOLA) | API, files, family data | Server-side ownership/relationship check on every object operation | Two-account negative test suite | Critical |
| TM-04 | Privilege escalation via client role fields | Admin/API | Server-derived roles; deny by default; no trust in client role claims | Tampered-role and endpoint matrix tests | Critical |
| TM-05 | Secret embedded in frontend or APK | Client/build | No secrets in client; managed server-side secret store | Secret scan, repository history review, APK inspection | Critical |
| TM-06 | Sensitive data exposed in logs, analytics or crash reports | All services | Data minimisation, structured redaction, retention and access limits | Synthetic canary-data log review | High |
| TM-07 | Injection through text, search or uploaded metadata | Web/API/backend | Schema validation, parameterised queries, contextual output encoding | Injection test corpus and code review | High |
| TM-08 | Malicious or oversized uploaded document | File pipeline | Type/size limits, quarantine, isolated scanning, safe preview | Malformed/polyglot file test set | High |
| TM-09 | Session theft or fixation | Web/API | Secure session lifecycle, rotation, HttpOnly/Secure/SameSite cookies where applicable | Session rotation, logout and revocation tests | Critical |
| TM-10 | CSRF or unsafe cross-origin access | Web/API | CSRF protection for cookie sessions, restrictive CORS, origin checks | Cross-origin negative tests | High |
| TM-11 | Local data disclosure after device loss or account switch | Android/offline | OS-protected keys, encrypted sensitive storage, account isolation, logout cleanup | Device storage and account-switch tests | High |
| TM-12 | Deep-link or exported-component abuse | Android | Explicit component export policy, strict URI allowlist and input validation | Manifest/static analysis and intent tests | High |
| TM-13 | Offline replay, duplicate or stale mutation | Sync | Idempotency keys, version checks, server authorisation and conflict policy | Duplicate/reorder/reconnect tests | High |
| TM-14 | AI prompt injection causes data disclosure or tool misuse | AI Mitra | Treat retrieved text as untrusted; tool allowlist; scoped authorisation; confirmation | Adversarial prompt and tool-state-diff tests | Critical |
| TM-15 | AI output induces unsafe high-impact action | AI Mitra/workflows | Human confirmation, deterministic validation and cancellation | Confirmation bypass and cancellation tests | Critical |
| TM-16 | Forged/replayed provider webhook | Integrations | Signature verification, timestamp/nonce, idempotent processing | Invalid-signature and replay tests | High |
| TM-17 | Dependency compromise or known vulnerable package | Build/supply chain | Lockfile, trusted sources, version review, update policy | Dependency audit/SCA and SBOM review | High |
| TM-18 | CI secret leakage or untrusted workflow execution | CI/CD | Least-privilege tokens, protected environments, no secrets for untrusted PRs | Workflow permission and log review | Critical |
| TM-19 | Backup theft or failed recovery | Storage/operations | Encryption, access isolation, retention and tested recovery | Restore drill and access review | High |
| TM-20 | Insider misuse of support/admin access | Admin/operations | MFA, just-in-time access, least privilege, dual control and audit | Privileged-access review and audit sampling | High |
| TM-21 | Denial of service or resource exhaustion | API/platform | Rate limits, quotas, bounded work, graceful degradation | Load/abuse tests and alert validation | High |
| TM-22 | Privacy consent revoked but data remains accessible | Data governance | Propagated revocation, retention/deletion workflow and access check | Revocation propagation and deletion verification | High |

## 5. Risk acceptance rules

- Critical findings: release-blocking; no acceptance by informal verbal agreement.
- High findings: release-blocking unless a named accountable risk owner documents scope, compensating controls, expiry and explicit approval; security reviewer must concur.
- Medium/low findings: tracked with owner and due date; residual risk included in release decision.
- Any confirmed secret exposure requires revocation/rotation and assessment of repository history, artifacts and logs; deleting the visible line alone is insufficient.
- Any cross-account access, privilege escalation, unauthorised tool action or sensitive-data disclosure is a hard stop.

## 6. Evidence record required for every test

Each evidence entry must contain:
1. Test ID and threat ID.
2. Exact commit SHA and source revision.
3. Environment, OS/device/browser and tool versions.
4. Synthetic account/data setup only.
5. Reproduction steps and expected result.
6. Actual result, logs/screenshots with secrets and personal data redacted.
7. Pass/fail/block status and reviewer.
8. Linked finding, severity, remediation commit and retest result.

## 7. Priority execution sequence

1. Client secret scan and repository secret/history review.
2. Dependency lockfile, audit and software bill of materials.
3. Client/API trust-boundary review and Android manifest/component inspection.
4. Authentication, session and object-level authorisation test suites when a backend exists.
5. Offline storage, account-switch, replay and conflict tests.
6. AI Mitra adversarial prompt/tool policy tests before any tools are connected.
7. External integration webhook/replay tests before enabling each provider.
8. Independent security review and remediation verification before Stable Release.

## 8. Framework alignment — not certification

Use the current applicable versions of OWASP ASVS for web/backend verification, OWASP MASVS for mobile security, OWASP API Security Top 10 for API threat coverage, and NIST SSDF for secure software development practices. Map concrete requirements to test evidence during implementation. This document does not assert compliance, certification or an independent audit.

## 9. Explicit exclusions

This matrix does not authorise production deployment, live integrations, real user data, payment processing, administrator activation, release signing or public distribution. It does not claim that listed controls are implemented. The initial prototype remains synthetic-data-only.
