# Account access and subscription plan experience

- Product: Dainik Sahayak Supreme Ultra
- Status: UI preview and product requirements; authentication, account creation, billing and entitlement enforcement are not live.
- Architecture: existing Capacitor application with shared web UI and native Android bridge.

## 1. Account entry points

The web dashboard presents two distinct access panels:

- Normal user registration: Free / Freemium is the default starting plan. The preview displays name, email/mobile and password fields as disabled controls until a secure registration service is integrated.
- Administrator login: a separate restricted panel for provisioned administrators. It must never share the normal-user signup route or allow self-service admin registration.

The current UI is deliberately non-submitting. It does not collect or transmit credentials and must not be described as working authentication.

## 2. Required normal-user registration flow

Before activation, implement and verify a server-backed registration flow with:
- verified email or mobile ownership (OTP or another approved verification mechanism);
- secure password hashing if passwords are used, rate limits, abuse protection and account recovery;
- explicit privacy notice, terms acceptance and consent records;
- server-created account with the Free plan assigned by default;
- secure session lifecycle, logout, expiry, revocation and account deletion/export controls;
- no credential or OTP storage in browser local storage, source code, analytics or logs.

A new user must not be charged or silently enrolled in a paid plan. Free remains the default unless the user explicitly chooses a paid plan and accepts a server-generated quote and terms.

## 3. Required administrator authentication and governance

Administrator access must be separately provisioned, deny-by-default and protected by multi-factor authentication. Required controls include:
- no public admin signup and no embedded/default admin credentials;
- server-side role and permission checks on every privileged API;
- least-privilege roles, separate admin identity lifecycle and recovery;
- rate limiting, session revocation, audit logging and alerting;
- independent security review and documented owner authorization;
- sensitive actions require re-authentication or step-up verification where appropriate.

Hiding an admin button or checking a role in React is not an authorization boundary. The existing administrator preview must remain inactive until backend identity, MFA, role enforcement and audit controls pass review.

## 4. Plan comparison shown in the UI

The dashboard displays the following candidate facilities. These descriptions are product proposals, not promises that all underlying services are currently implemented or entitled.

| Plan | Proposed facilities |
|---|---|
| Free / Freemium | Basic account/profile, essential daily-helper workflows, core service directory and available tools, essential accessibility and safety controls. Default for every new normal user. |
| Premium Individual | Higher AI assistance allowance, expanded personal document and voice tools, personal automation and storage allowance. |
| Family Premium | Multiple household profiles, permission-controlled family sharing, shared lists and family reminders. |
| Senior Citizen | Simplified senior-focused experience, voice-first assistance options and optional trusted-contact workflows. Essential accessibility remains available on Free. |
| Business Starter | Basic cash-memo/billing workflows, customer records, shop offers and basic business summaries. |
| Business Pro | Expanded business workflows, staff/supplier role concepts, analytics and exports. |
| Enterprise / Institutional | Organisation administration and roles, auditability, approved integrations, deployment controls and negotiated support. |

Proposed monthly reference prices displayed in the current preview:
- India: Free ₹0; Premium Individual ₹149; Family Premium ₹249; Senior Citizen ₹99; Business Starter ₹499; Business Pro ₹1,299; Enterprise custom quote.
- International: Free $0; Premium Individual $4.99; Family Premium $8.99; Senior Citizen $2.99; Business Starter $14.99; Business Pro $39.99; Enterprise custom quote.

All paid prices and candidate facilities remain proposed, not approved or live. Annual prices, taxes, regional country packs, included seats, usage limits and final terms must be provided by a server-generated quote before checkout. Keep the UI aligned with the separately reviewed pricing configuration when that proposal is approved.

## 5. Upgrade and entitlement rules

- Start all new normal accounts on Free.
- Show plan comparison and clear proposed/live status.
- Paid plan selection is not a payment or entitlement grant.
- Calculate price, taxes, proration and renewal server-side.
- Record explicit consent before checkout.
- Activate paid entitlements only after verified provider payment events and server-side reconciliation.
- Enforce every entitlement on the server; never trust client-side flags or hidden controls.
- Preserve user data during downgrade/cancellation and disclose effective dates.
- Maintain audit records for subscription and entitlement transitions.


## 7. Owner administrator panel — reserved and inactive

The visible administrator panel reserves the owner username `DainikSahayak-SU_DrPPal`. The interface displays a masked email OTP destination and three masked optional mobile fallback destinations in the owner's specified priority order. Full contact details must be supplied through an authenticated secret-management process at activation time; they must not be committed to source, client bundles, logs or public documentation.

The panel remains disabled and non-functional until all stable-release checks are complete and the owner explicitly instructs the team to activate it. Until then:
- no admin sign-in, password validation, OTP sending or OTP verification is enabled;
- no admin session, role, permission or privileged operation is granted;
- no password, OTP, API key or recovery secret is embedded in the repository;
- admin full-control permissions remain a planned server-side role, subject to least privilege, MFA, audit logging, recovery controls and security verification.

The owner activation instruction is a release gate, not an assumption. A later explicit activation request is required even after stable release verification.

## 8. Release gates

Do not mark signup, admin login, payment, subscription upgrades or paid entitlements as implemented until dedicated backend endpoints, security controls, automated tests and end-to-end browser/device tests pass. Current UI status is preview-only; no production account or billing service is connected.

## 9. Normal-user registration — owner approval gate

The normal-user registration panel must remain visible but inactive until the product owner explicitly approves activation. Free / Freemium remains the default plan shown in the panel. Until approval and release gates are satisfied:
- all registration inputs and submit controls remain disabled;
- no personal information, credentials or OTPs are collected or transmitted;
- no account is created and no session is issued;
- no paid plan is selected by default and no payment is requested.

A future activation requires the owner's explicit instruction after stable-release verification, plus secure backend registration, verification, session, privacy and abuse-control tests. A merged UI panel is not activation.

## 10. Independent reviewer registration — inactive request panel

A separate reviewer registration panel is displayed for potential independent reviewers supporting the 140-item formal acceptance process (38 SR-03 capabilities and 102 SR-04 modules). It is currently inactive and non-submitting. The future application process should collect only what is necessary to assess:
- verified identity and professional/GitHub identity;
- technical or domain expertise, experience and supporting credentials;
- requested capability/module scope and relevant specialist domains;
- implementation, ownership, financial or other conflicts of interest;
- agreement to evidence-based review, confidentiality and accountable decisions.

Registration does not automatically authorize a reviewer. Governance must verify competence, independence and conflicts, then explicitly authorize the reviewer for defined scope. A reviewer must not independently accept work they implemented or own. Dr. Patitpaban Pal is the accountable programme owner; independent review must be performed by a separately authorized and suitably qualified person. Specialist review is required where an item involves regulated or high-risk domains. No reviewer application is currently collected, and no formal acceptance status changes as a result of this panel.
