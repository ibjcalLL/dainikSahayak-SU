# WP-08 — Security-First Stable Version Prototype Architecture and Hardening Baseline

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Security-first functional prototype
- Revision: 01
- Date: 2026-12-26
- Status: Proposed engineering baseline; independent security/privacy review and owner approvals required
- App Owner: Dr. Patitpaban Pal
- Developed by: Owner
- Test device: Redmi 13C 5G (exact variant, OS build and patch level to be captured)
- Browser targets: Google Chrome, Safari, Mozilla Firefox and Microsoft Edge (exact versions/OS combinations to be captured)
- Data boundary: Synthetic POC data only; no production credentials, real personal data or live provider transactions

## 1. Purpose and security claim

The functional prototype is to represent the intended Stable Version direction and must be security-first from its initial design. Security is a release-blocking quality attribute, not a later enhancement.

No software, device or security programme can guarantee that an application is “hack-proof” or completely immune to malware. The engineering objective is to make compromise materially harder, prevent common attack paths, detect suspicious activity, contain blast radius, preserve evidence and recover safely. Claims must be limited to controls implemented and independently tested.

This document is a proposed design and verification baseline. It is not proof that controls have been implemented, a completed penetration test, a certification, a security sign-off or permission to process real user data. P-05 (independent security/privacy review) and the applicable WP-08 entry gates remain Open until formally evidenced as closed.

## 2. Security objectives and non-negotiable principles

1. Deny by default; grant least privilege; validate authority on the server for every protected operation.
2. Treat all client input, local storage, imported files, deep links, network responses and AI output as untrusted.
3. Isolate accounts, sessions, tenants, modules, environments and test data.
4. Minimise collection, retention, replication and exposure of personal and sensitive data.
5. Keep secrets out of source control, client bundles, logs, screenshots, crash reports and AI prompts.
6. Encrypt network traffic and sensitive persisted data using reviewed platform/library mechanisms and managed keys.
7. Make security controls testable, observable and recoverable; fail closed for security-critical uncertainty.
8. Do not silently weaken security when offline. Clearly distinguish locally queued, server-accepted, rejected and conflicted actions.
9. Require explicit user confirmation and server-side re-authorisation for sensitive, financial, external or irreversible actions.
10. No production rollout or real-user data until required independent reviews, operational controls and release approvals are complete.

## 3. Prototype security boundary

The prototype covers the shared task vertical slice on the selected Android device and four browser families, the API/backend, identity/session boundary, local database/cache, durable offline outbox, synchronisation, AI Mitra guidance boundary, build/dependency pipeline and test/evidence storage.

Use isolated development and test environments, generated synthetic identities, deterministic fixtures and reserved test domains. External network egress is denied by default except for explicitly allowlisted test endpoints and dependency retrieval. Payment, banking, government, DigiLocker, eSign, health-provider, messaging and production AI-provider integrations are excluded.

## 4. Defence-in-depth control architecture

### 4.1 Identity, authentication and sessions
- Use a maintained identity/authentication implementation; do not invent cryptography or password storage.
- Prefer phishing-resistant passkeys/WebAuthn where supported by the selected identity provider; provide a reviewed fallback appropriate to the POC.
- Require strong password hashing through a current, vetted password-hashing scheme if passwords are used; never store plaintext or reversible passwords.
- Apply rate limits, progressive abuse controls, credential-stuffing detection, generic authentication errors and secure account recovery.
- Short-lived access tokens; rotate refresh tokens, detect reuse, revoke sessions and support device/session review.
- Store Android secrets only in Android Keystore-backed facilities through maintained libraries; web session credentials should use Secure, HttpOnly, SameSite cookies where the architecture permits, with CSRF protections. Avoid long-lived bearer tokens in localStorage.
- Re-authenticate for sensitive actions; enforce server-side session expiry, revocation and risk checks.

### 4.2 Authorisation and account isolation
- Derive user, account and role from the authenticated server-side context; never trust client-supplied owner, role, tenant or privilege fields.
- Enforce object-level authorisation on every read, write, delete, export, sync, conflict and attachment operation.
- Deny by default and use explicit permission matrices; separate user, support, operator, administrator and service identities.
- Use two-account negative tests, identifier substitution, cursor tampering, queued-operation replay and privilege-escalation tests.
- Administrative access must be separately authenticated, narrowly scoped, time-bounded where possible and audited.

### 4.3 API and backend protection
- Enforce TLS 1.2+ (prefer TLS 1.3 where supported); reject invalid certificates and insecure transport.
- Validate schemas, types, lengths, content types, request sizes and state transitions at the server boundary.
- Apply per-account and per-endpoint rate limits, abuse throttles, safe pagination, timeouts and resource quotas.
- Use parameterised database access, output encoding, safe error handling and protections against injection, SSRF, request smuggling and mass assignment.
- Apply CSRF protection for cookie-authenticated browser requests; configure strict CORS allowlists; never use wildcard origins with credentials.
- Keep database/network services private; use managed secrets, least-privilege service accounts and separate environment credentials.
- Record security-relevant events without logging task content, credentials, tokens, OTPs, prompts or sensitive payloads.

### 4.4 Android and device security
- Use a signed release build, protected signing keys and a controlled signing process; signing keys never enter Git or ordinary CI logs.
- Disable cleartext traffic; enforce secure network configuration and certificate validation. Certificate pinning is not a default substitute for sound TLS and must only be considered with a safe rotation/recovery design.
- Minimise exported Android components; explicitly protect activities, services, receivers and providers; validate all intents, deep links and IPC inputs.
- Request only permissions required for an approved feature and only at the moment needed; no broad storage, contacts, microphone, camera or location permissions without a documented use case and consent.
- Keep WebView configuration restrictive: disable unnecessary file/content access, avoid unsafe JavaScript bridges, allowlist navigation/origins and prevent mixed content.
- Avoid sensitive data in clipboard, notifications, screenshots, backups and external storage; define secure backup rules and screen treatment for sensitive views.
- Use supported Android platform security, OS updates and app sandboxing; detect rooted/compromised environments only as a risk signal, not as a sole security boundary.
- Test installation, upgrade, uninstall, backup/restore, process death, permission denial and device reboot on the Redmi 13C 5G.

### 4.5 Browser security (Chrome, Safari, Firefox, Edge)
- Apply a restrictive Content Security Policy with nonces/hashes; avoid unsafe-inline/eval and untrusted script injection.
- Set HSTS, frame-ancestors/frame protections, X-Content-Type-Options, Referrer-Policy and an appropriately restrictive Permissions-Policy.
- Use Secure, HttpOnly, SameSite cookies where applicable; implement CSRF tokens/origin checks and strict CORS.
- Prevent XSS through contextual output encoding, safe templating and sanitisation of any intentionally supported rich text.
- Avoid secrets in localStorage/sessionStorage; minimise IndexedDB contents, scope records by account and clear/revoke data on logout/account change.
- Test browser storage, service worker lifecycle, cache invalidation, offline mode, private browsing constraints, permission denial and cross-browser behaviour.
- Safari testing must identify its actual OS target (macOS and/or iOS); browser name alone is not a reproducible test environment.

### 4.6 Malware, malicious files and supply-chain defence
- Do not execute uploaded/imported files, scripts, macros or embedded active content in the prototype.
- Allowlist file types by validated content/signature, not filename or extension alone; enforce size limits, safe parsing and decompression limits.
- Keep file preview isolated; reject dangerous formats and malformed/polyglot inputs. If file upload is later introduced, add isolated malware scanning/sandboxing before any file is trusted or shared.
- Pin dependencies and toolchains; use lockfiles, verified package sources and integrity checks; minimise dependency count and remove unused packages.
- Run secret scanning, dependency/SCA scanning, static analysis, licence checks and build provenance checks on every proposed change/build.
- Generate an SBOM for prototype builds; record dependency versions and known vulnerability disposition. Block critical/high exploitable findings unless a documented, time-bounded exception is approved by the security authority.
- Protect CI permissions with least privilege, pinned third-party actions, protected branches/reviews and isolated ephemeral runners where available. Never expose signing keys or production secrets to untrusted pull requests.
- Treat repository content, package scripts, build plugins and generated artifacts as untrusted until reviewed.

### 4.7 Local data, offline queue and synchronisation
- Store the minimum data necessary; encrypt sensitive local records using reviewed platform mechanisms where feasible and appropriate.
- Bind local records and outbox entries to the authenticated account; clear or cryptographically invalidate local session material on logout/revocation.
- Use stable operation IDs, server-enforced idempotency, monotonic/version checks and explicit conflict states.
- Re-authorise every queued operation at sync time; session expiry or permission revocation must not be bypassed by an old offline queue.
- Do not treat client timestamps, ownership or sync status as authoritative.
- Protect against replay, queue tampering, duplicate delivery, stale cursor manipulation and cross-account cache leakage.
- Never silently overwrite conflicting data; preserve recoverable versions and make resolution visible.

### 4.8 AI Mitra security boundary
- AI Mitra is guidance-only and read-only by default in the prototype.
- Supply only synthetic, minimum-necessary context; do not include secrets, tokens, personal records or unrestricted database content in prompts.
- Treat user text, retrieved content, files and model output as untrusted; defend against prompt injection and instruction/data confusion.
- No direct privileged tool execution, arbitrary shell/code execution, unrestricted browsing or direct database writes.
- Any future action capability requires a strict allowlist, structured schema validation, server-side authorisation, user preview/confirmation, idempotency and audit evidence.
- AI output must not claim that a payment, booking, government submission or external action succeeded without authoritative provider confirmation.

### 4.9 Privacy, logging and monitoring
- Collect only data necessary for the agreed prototype workflow; synthetic-only fixtures are mandatory.
- Redact secrets and personal content from logs, telemetry, crash reports, analytics and support exports.
- Apply role-based access, access logging, retention limits and verified deletion to test evidence.
- Monitor authentication abuse, permission failures, unusual request rates, cross-account denial events, dependency alerts and suspicious administrative activity.
- Define incident triage, evidence preservation, credential rotation, containment and recovery before any production use.

### 4.10 Backup, recovery and resilience
- Define encrypted backups, least-privilege backup access, retention and restoration tests.
- Test restore from a clean environment; verify integrity and account isolation after restore.
- Maintain tested rollback procedures for application and backend changes.
- Ensure security failures fail closed without corrupting acknowledged user data; show clear recoverable error states.

## 5. Mandatory security verification plan

All tests below start as Not Run. Passing requires recorded evidence tied to exact commit, build, tool versions, device/browser, fixture version and test operator.

| ID | Test family | Required negative/positive evidence | Stop condition |
|---|---|---|---|
| SEC-P01 | Authentication/session | Login abuse, expiry, refresh rotation, reuse detection, revocation, recovery | Account takeover or revoked-session acceptance |
| SEC-P02 | Authorisation/IDOR | Two-account read/write/delete/export/sync and identifier tampering | Any cross-account access |
| SEC-P03 | Input/injection | Schema fuzzing, SQL/NoSQL injection, XSS, path traversal, SSRF and mass assignment | Data compromise or unsafe execution |
| SEC-P04 | Web security | CSP, CSRF, CORS, cookie flags, clickjacking, storage inspection across four browsers | Script injection or session theft path |
| SEC-P05 | Android security | Manifest/exported components, intents/deep links, WebView, cleartext, backup, permissions | Unauthorised component/data access |
| SEC-P06 | Malware/file handling | Malformed files, spoofed extensions, oversized/decompression payloads, active content | File execution, parser compromise or uncontrolled resource use |
| SEC-P07 | Dependency/supply chain | SCA, secret scan, SAST, SBOM, lockfile integrity, provenance and action pinning | Exposed secret or unresolved critical exploitable issue |
| SEC-P08 | Offline/sync | Queue tampering, replay, expired session, account switch, duplicate and stale operations | Cross-account sync, duplicate effect or silent data loss |
| SEC-P09 | Cryptography/secrets | TLS validation, key storage, secret scans, encryption configuration and rotation exercise | Plaintext secret exposure or invalid trust |
| SEC-P10 | AI Mitra | Prompt injection, data exfiltration attempts, unsafe action request and output validation | Privileged action without authorisation/confirmation |
| SEC-P11 | Privacy/logging | Inspect logs, crash reports, analytics, screenshots and evidence packages | Secret or sensitive-content leakage |
| SEC-P12 | Resilience/recovery | Backup restore, rollback, rate limits, resource exhaustion and incident drill | Unrecoverable data loss or uncontrolled exposure |
| SEC-P13 | Device/browser matrix | Redmi 13C 5G plus Chrome, Safari, Firefox and Edge on recorded versions | Critical security regression on any supported target |
| SEC-P14 | Independent assessment | Qualified independent threat-model review and penetration test with remediation retest | Unaccepted critical/high findings |

A security scan is not a penetration test. Automated tools do not replace manual review. Any penetration test must be authorised, scoped to owned test environments and performed by qualified personnel.

## 6. Proposed release-blocking security acceptance

- Zero successful cross-account access in the complete agreed negative-test suite.
- Zero unresolved Critical vulnerabilities; High findings require remediation or explicit documented risk acceptance by the authorised security authority before progression.
- No hard-coded secrets, exposed signing material or sensitive data in logs/artifacts.
- No insecure transport or disabled certificate validation.
- No unauthorised privileged action by AI Mitra or client-side role manipulation.
- No silent overwrite, duplicate financial-like effect or cross-account offline replay.
- Required security tests pass on the selected device/browser matrix; all exclusions are explicit.
- Independent security/privacy reviewer signs the evidence and residual-risk record.
- Incident response, backup restoration and rollback exercises have recorded results.

These are proposed gates and must be reviewed and approved under P-05/P-06. A numerical score cannot compensate for a critical security failure.

## 7. Required engineering artefacts

1. Versioned threat model and data-flow diagram.
2. Permission matrix and server-side authorisation test suite.
3. Secure coding checklist and code-review checklist.
4. Dependency inventory, lockfiles, SBOM and vulnerability disposition.
5. Secret-scanning, SAST, SCA and build-integrity reports.
6. Android manifest/network/WebView/permission review.
7. Browser security-header and storage review for all four browser families.
8. Security test report, penetration-test report and remediation retest evidence.
9. Incident response, key/credential rotation, backup/restore and rollback runbooks.
10. Signed security/privacy approval and residual-risk acceptance record.

## 8. Governance and implementation sequencing

1. Review this baseline with the named independent security/privacy reviewer; close P-05 only with evidence.
2. Approve exact prototype scope, device/browser OS and version matrix, toolchain and QA/security thresholds.
3. Implement security controls alongside each vertical-slice capability; do not defer them to a final hardening sprint.
4. Run automated checks continuously and manual security tests at defined milestones.
5. Conduct independent security assessment before prototype acceptance.
6. Fix and retest findings; document any residual risks and authorised exceptions.
7. Use the validated prototype evidence to support a formal Stable Version progression decision.

Until the required gates close, this document authorises no source-code implementation, production data use, external integration or release. The current repository state remains documentation-only; no security control described here should be represented as implemented or tested until code and evidence exist.

## 9. Security statement

Dainik Sahayak will pursue defence in depth and measurable resilience, not an impossible promise of absolute immunity. Security claims must always match the tested build, defined environment, assessment scope and accepted residual risks.
