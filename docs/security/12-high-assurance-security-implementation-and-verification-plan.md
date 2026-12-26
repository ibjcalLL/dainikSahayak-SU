# High-Assurance Security Implementation and Verification Plan

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Security implementation and verification
- Revision: 01
- Date: 2026-12-26
- Status: Engineering plan; implementation, independent review and all runtime security tests pending
- Scope: Synthetic-data prototype hardening and gates for subsequent Stable Release work

## 1. Security objective

Adopt defence in depth across the Android client, web client, backend, local/offline data, synchronisation, AI Mitra and administrator control plane. Security is a release-blocking quality attribute, not a claim that the product is immune to attack.

This plan supplements:
- `01-security-threat-model.md`
- `02-authentication-authorisation-and-roles.md`
- `03-privacy-consent-and-data-governance.md`
- `04-encryption-secrets-and-document-security.md`
- `05-offline-first-security-and-data-policy.md`
- `08-ai-mitra-security-privacy-and-safety.md`
- `09-wp-08-synthetic-poc-security-privacy-and-data-flow-review.md`
- `10-wp-08-security-first-stable-prototype-architecture-and-hardening-baseline.md`
- `11-wp-08-inactive-admin-profile-and-activation-security-boundary.md`

## 2. Current truth — do not overstate

| Control | Current evidence/status |
|---|---|
| Admin panel remains inactive | Prototype placeholder only; no authentication or privilege is implemented |
| Admin password excluded from source | Repository policy documented; any credential previously shared in chat should be rotated if real |
| OTP | Not implemented; contact destination must be held only in secure backend configuration after approval |
| Backend authentication/RBAC | Not implemented in this frontend prototype |
| TLS, secure cookies/tokens, CSRF protections | Required for a future backend; not yet verified |
| Encryption at rest and secure local storage | Design requirement; implementation and key lifecycle pending |
| Frontend secret heuristic | Scanner script committed; execution and independent review pending |
| Dependency and supply-chain scanning | Pending |
| Android hardening and signing | Pending native project and build |
| Security testing / penetration test | Not run |
| Independent security approval | Pending |

No row may be marked Pass without reproducible evidence tied to a commit and environment.

## 3. Mandatory implementation controls

### 3.1 Identity and administrator plane
- Authenticate on the server; never rely on hidden controls or client-side role flags.
- Store passwords only as salted adaptive hashes using an approved algorithm and parameters.
- Use short-lived, single-use OTPs with expiry, replay prevention, attempt throttling, delivery abuse controls and secure recovery.
- Enforce MFA for privileged accounts; protect session creation, renewal, revocation and logout.
- Apply deny-by-default RBAC/ABAC checks to every privileged API operation.
- Keep administrator inactive until written owner activation approval and independent security/QA sign-off.
- Store operational secrets in a managed secret store; never in source, frontend bundles, APK resources, logs or build artifacts.

### 3.2 API and backend
- Validate schemas, types, sizes and ownership on every request.
- Use parameterised database operations and context-safe output encoding.
- Enforce authentication, object-level authorisation, rate limits and abuse controls server-side.
- Configure TLS, secure cookie attributes or equivalent protected token handling, CSRF protection where cookie authentication is used, restrictive CORS and security headers.
- Separate environments and credentials; production credentials/data are prohibited in the prototype.
- Apply database least privilege, migrations, backups and restore testing.

### 3.3 Android and web clients
- Request only permissions necessary for a user-visible feature, at point of need.
- Keep secrets out of client code; client-side obfuscation is not a security boundary.
- Use platform-protected storage for sensitive tokens and cryptographic keys; review backup/export behaviour.
- Validate deep links, exported components, intents, WebView navigation and file handling.
- Use dependency pinning/lockfiles, vulnerability review, build provenance and signed release artifacts.
- Apply a Content Security Policy and safe rendering practices to web content where compatible with the app architecture.

### 3.4 Offline data and synchronisation
- Isolate local data by account and protect sensitive records at rest.
- Define key generation, storage, rotation, recovery and deletion before selecting an encryption implementation.
- Use operation identifiers, idempotent replay, server-side ownership checks and explicit conflict resolution.
- Treat local data as untrusted input when synchronising.
- Ensure logout/account switch removes or cryptographically isolates prior-account data as specified by the approved retention policy.

### 3.5 AI Mitra
- Default to read-only guidance; expose tools through a server-enforced allowlist.
- Bind each tool to user identity, role, resource ownership and scoped permissions.
- Require explicit confirmation for financial, sensitive, external or irreversible actions.
- Treat retrieved content, documents and user prompts as untrusted input; defend against prompt injection and data exfiltration.
- Log security-relevant metadata without logging secrets or unnecessary personal/task content.
- Provide cancellation and ensure cancellation cannot leave an ambiguous or duplicate side effect.

## 4. Verification gates

| Gate | Required evidence | Release effect |
|---|---|---|
| SEC-01 Secret hygiene | Client scan, repository secret scan, verified clean history handling for any exposed secret | Block on confirmed secret exposure |
| SEC-02 Dependencies | Lockfile, dependency audit/SCA report, triaged vulnerabilities and update policy | Block on unresolved critical/high exploitable issue unless formally risk-accepted |
| SEC-03 Authentication | Positive/negative tests, OTP expiry/replay/rate-limit tests, recovery tests | Block on bypass, replay or account takeover path |
| SEC-04 Authorisation | Cross-account and privilege-escalation negative tests for every API/resource class | Zero unauthorised access; any failure is critical |
| SEC-05 Data protection | TLS configuration, storage/key lifecycle review, backup/export inspection | Block on plaintext exposure of protected data |
| SEC-06 Android | Manifest/component/permission review, secure storage checks, APK analysis and device tests | Block on unintended exported surface or unsafe permission |
| SEC-07 AI Mitra | Prompt-injection corpus, tool allowlist tests, confirmation/cancellation and state-diff evidence | Block on unauthorised side effect or data disclosure |
| SEC-08 Resilience | Abuse/rate-limit tests, offline/reconnect/account-switch tests, restore exercise | Block on data leakage, silent loss or unsafe recovery |
| SEC-09 Independent review | Findings, severity, remediation, retest and signed decision | No Stable Release security approval without closure or documented risk decision |

## 5. Prototype-safe execution order

1. Run the committed frontend secret scanner and record its exact commit, environment and output.
2. Establish the package lockfile from the supported Node 24 environment; run dependency audit and review findings.
3. Complete typecheck and production build before generating native Android files.
4. Generate the Android project with pinned Capacitor packages; inspect manifest, exported components, permissions, WebView and backup configuration.
5. Implement only synthetic-data prototype controls; do not provision real admin credentials or send real OTPs.
6. Run automated tests and manual security checks against isolated local/test services.
7. Record failures and remediation; obtain independent review before any privileged capability is enabled.

## 6. Stop conditions

Immediately block the affected build and escalate if any test demonstrates:
- Cross-account access or privilege escalation.
- Secret, token, OTP or personal data exposure.
- Authentication bypass, OTP replay or session compromise.
- Unauthorised AI Mitra action or unapproved external transaction.
- Unsafe exported Android component, permission bypass or insecure deep link.
- Silent loss, cross-account reuse or disclosure of offline data.
- Unreviewed critical/high exploitable dependency vulnerability.

## 7. Approval and scope boundaries

- This plan is not evidence that the controls have been implemented or tested.
- Owner permission to build a prototype does not activate administrator access or approve production use.
- The admin profile remains inactive until controls are implemented, independently tested and explicitly approved by the App Owner.
- No production credentials, real personal data, live payment/provider transactions, release signing or public distribution are authorised by this plan.
- Security acceptance requires named engineering, QA and security/privacy reviewers, exact evidence references and a dated decision.
