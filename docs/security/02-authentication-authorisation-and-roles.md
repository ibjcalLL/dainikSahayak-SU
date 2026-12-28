# Authentication, Authorisation and Role Management

- Status: Proposed security architecture

## 1. Core principles

- Authenticate the person or service; authorise every operation separately.
- Enforce permissions on the server, never solely in the client.
- Deny by default and grant the minimum required scope.
- Do not infer family access from a shared device, surname or group membership.
- Make account recovery and session revocation understandable and auditable.

## 2. Authentication model

Evaluate a standards-based identity provider supporting secure password/passkey options, optional multi-factor authentication, account recovery, session management and federation where justified. Provider selection is open.

- Use modern password hashing if passwords are supported.
- Protect recovery flows against enumeration and takeover.
- Offer stronger authentication for high-risk account changes.
- Require re-authentication for sensitive security settings and high-impact actions.
- Provide device/session list, sign-out and revoke controls.
- Avoid collecting biometric templates; use platform authentication APIs where suitable.

## 3. Authorisation model

Use role-based permissions with resource-level and attribute-based checks where necessary. A role is not a substitute for checking ownership, family membership, consent, purpose and resource classification.

Example roles:
- Account owner: controls own account and grants.
- Family administrator: manages membership, but does not automatically read private resources.
- Family member: access only to explicitly shared resources.
- Seller: manages own marketplace listings and orders within policy.
- Support agent: limited ticket-scoped access, no default vault access.
- Operations administrator: infrastructure and service operations, not unrestricted user-content access.
- Service identity: narrow machine-to-machine scopes.

## 4. Permission evaluation

For each protected request, validate:
1. Authenticated principal and active session.
2. Resource owner and tenant/family scope.
3. Required action and resource-specific grant.
4. Consent, purpose and expiry where applicable.
5. Risk state and step-up authentication requirements.
6. Revocation and policy version.

Return a safe denial without revealing whether another user's private resource exists.

## 5. Family and delegated access

- Use explicit invitations and verified acceptance.
- Make grants resource- and action-specific (view, edit, manage, share).
- Support expiry, revocation and access history.
- Re-check access on every request and download.
- Provide guardian/dependent handling only after legal and product review.
- Family administrators cannot silently grant themselves access to private documents.

## 6. Service-to-service identity

Use separate workload identities, short-lived credentials, scoped permissions and rotation. Never embed provider secrets in mobile or web bundles.

## 7. Session and token security

Use secure, platform-appropriate storage, short-lived access tokens where applicable, refresh-token rotation and reuse detection. Web session design must consider HttpOnly/Secure/SameSite cookies and CSRF controls. Logout and revocation must invalidate server-side sessions.

## 8. Required tests

Test IDOR/BOLA, role escalation, expired and revoked grants, family membership removal, session fixation, refresh-token reuse, recovery abuse, brute force, rate limiting and step-up authentication.

## 9. Administrator-controlled provider authorization

The administrator may select provider candidates, initiate reviews, record provider-granted sandbox access, activate a provider after all gates pass, and suspend/revoke an integration. The administrator does not self-approve specialist gates.

Provider production activation requires distinct, independently authenticated reviewers for:
- Provider eligibility and official access terms.
- Legal and regulatory review.
- Privacy, consent, data handling and retention review.
- Security, credentials, scopes, callbacks and threat review.
- Operational readiness, monitoring, support and rollback.

The selecting administrator cannot occupy any reviewer slot. One person cannot satisfy multiple independent reviewer roles. The server must derive roles from trusted identity/session and database assignments; client-supplied roles are never authoritative. All transitions require evidence references and tamper-evident audit events. Default deny applies: no provider calls until the exact integration is production-approved by the required reviewers and explicitly activated by the selecting administrator.


### Eligibility of provider-authorization heads

Only named humans with verified identity, phishing-resistant MFA, competence/training and conflict disclosure may hold provider-authorization roles. The selecting administrator is an active, explicitly appointed control head and cannot fill any specialist seat. Five distinct reviewers are mandatory: eligibility (official provider access), legal/regulatory (qualified counsel or competent appointed reviewer), privacy/data protection, independent application/API security, and operations/SRE. Provider/vendor personnel, conflicted persons, implementers reviewing their own work, shared accounts and administrator-role holders are disqualified from specialist seats. Role grants are least-privilege, integration-scoped, time-bounded and periodically recertified. The same person cannot fill two seats, even if multiple roles are assigned.

This is a policy requirement and engineering foundation, not evidence that the inactive admin profile, authenticated admin API or provider connection is already active.
