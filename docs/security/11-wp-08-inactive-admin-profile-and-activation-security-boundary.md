# WP-08 — Inactive Admin Profile and Activation Security Boundary

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Date: 2026-12-26
- App Owner: Dr. Patitpaban Pal
- Developed by: Owner
- Status: Prototype placeholder only — inactive; no authentication or privileges implemented

## 1. Owner direction recorded

The App Owner requested an Admin User Control Panel placeholder in the current prototype, with activation deferred until explicit owner approval.

| Field | Prototype configuration | Security state |
|---|---|---|
| Admin username | `P3@allRounder` | Display/configuration label only; not an authenticated identity |
| OTP contact | Not recorded in repository | Configure through the secure backend only after activation approval |
| Password | Not recorded | Must not be committed, embedded in source, exposed in logs or packaged in the APK |
| Admin profile | Inactive | No roles, permissions, sessions or privileged operations |

## 2. Current prototype behaviour

- The dashboard shows an Admin User Control Panel marked **Inactive**.
- The admin login control is disabled.
- No password verification, OTP generation/delivery, account recovery, session creation, admin API, or privileged action exists.
- The displayed username and OTP contact are not proof of identity or possession.
- No production account or backend record is created by this UI placeholder.
- The app remains a synthetic-data demonstration.

## 3. Credential handling

The password supplied in the owner direction is deliberately excluded from GitHub and all application artifacts. It must be treated as a secret and should not be reused or placed in source files, documentation, client-side configuration, build arguments, APK resources or logs.

Before a real account is provisioned:
- Use a unique, strong password and store only a salted hash using a current, approved password-hashing algorithm (for example Argon2id, subject to platform review).
- Store operational secrets in an approved secret manager with least-privilege access and rotation.
- Enforce TLS, secure session cookies/tokens, session expiry and revocation, CSRF protections where applicable, and secure recovery.
- Do not rely on client-side checks or hidden UI to enforce administrator access.

## 4. Required controls before activation

1. Server-side identity and authentication service; no hardcoded credentials.
2. OTP delivery through an approved provider, with short expiry, one-time use, replay prevention, attempt throttling, abuse monitoring and recovery safeguards.
3. Role-based access control with least privilege and server-side authorization on every privileged operation.
4. MFA/session lifecycle controls, device/session review and emergency revocation.
5. Tamper-resistant audit events with sensitive values and OTPs redacted.
6. Security tests for brute force, enumeration, replay, session fixation/theft, privilege escalation, CSRF, injection and account recovery abuse.
7. Privacy review for the admin contact and OTP delivery metadata.
8. Independent security and QA acceptance, plus explicit written App Owner activation approval.

## 5. Release sequencing

- **Current prototype:** placeholder only; inactive.
- **First working Stable Release:** user has said the app should remain a standalone app and the admin profile may be considered for activation only after explicit owner approval and required controls. The standalone packaging direction does not itself authorise activation.
- **Activation:** blocked until the above controls are implemented, tested and reviewed, and the App Owner explicitly approves.
- **Production use:** separately gated; this document does not authorise deployment, real-user data, payment actions or release signing.

## 6. Verification status

The source UI and documentation placeholder are committed. No authentication, OTP, backend, admin RBAC, security test, Android build or APK has been implemented or verified by this change.

## 7. Provider authorization control-plane extension

The inactive Admin User Control Panel is the intended operator surface for external-provider governance. Once the admin identity and server-side RBAC are independently accepted, it may allow the administrator to:

- Select a provider candidate for an existing integration family.
- View provider eligibility, legal, privacy, security and operations review states and evidence references.
- Record a provider-granted sandbox authorization.
- Activate production only after five distinct specialist approvals.
- Suspend or revoke provider authorization and inspect the audit history.

The admin must not be able to approve their own specialist reviews, edit reviewer decisions, bypass missing evidence, or enable an unidentified provider. A security reviewer may suspend an integration immediately. Every state transition must be server-authorized and auditable.

Current state remains inactive. The backend policy state machine and database migration are an implementation foundation only; no authenticated admin endpoint, live provider credential, external provider call or active admin UI control is enabled by this extension. Activation remains blocked by the requirements in Sections 4–6.

## 8. Provider authorization head eligibility

The provider control head is a named, active, individually authenticated project administrator appointed through a recorded owner-governance decision. Require phishing-resistant MFA, verified authority, security/privacy training, conflict disclosure and step-up authentication for activation/revocation. A deputy must be separately appointed and accountable; shared accounts are prohibited.

Five different specialist humans are mandatory per integration: eligibility, legal/regulatory, privacy/data protection, security, and operations/reliability. Each must demonstrate role competence, be independent of the selecting administrator and provider implementation, disclose conflicts, use MFA and hold a scoped, time-limited reviewer role. No administrator may fill a reviewer seat; no person may fill two seats. Legal review must be by qualified counsel or a formally appointed competent reviewer for the relevant jurisdiction. App ownership does not substitute for independent review.

The migration and policy code establish role names and validation foundations only. Identity proofing, MFA, active-session validation, live DB RBAC enforcement, reviewer qualification records, transaction-bound audit insertion, revocation propagation and independent security acceptance remain mandatory before the inactive admin panel can be activated.
