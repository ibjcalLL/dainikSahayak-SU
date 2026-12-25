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
