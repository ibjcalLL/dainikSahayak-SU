# Product tiers, regional pricing and upgrade architecture

- Product: Dainik Sahayak Supreme Ultra — Daily Helper
- Status: Proposed product and pricing baseline; not approved for sale
- Pricing: INR for India/domestic; USD as the initial international reference currency
- Effective date: Not set
- Owner: Dr. Patitpaban Pal
- Implementation status: Specification/configuration only. Billing, payment collection and server-side entitlement enforcement are not established by this document.

## 1. Product model

Keep one application, one account system, one shared service platform and one entitlement engine. Free/Freemium is the default entry tier. The six paid options are Premium Individual, Family Premium, Senior Citizen, Business Starter, Business Pro, and Enterprise / Institutional.

Do not create separate applications or duplicate the 140-capability architecture for these plans. Experience modes (Everyday, Family, Senior Citizen and Business) are distinct from subscription plans. Accessibility and safety essentials must not be withheld merely because a person uses Free.

## 2. Provisional regional subscription rates

All figures are proposed launch placeholders for later commercial review. They are not live prices, provider quotes, market guarantees or a claim that associated paid features are implemented.

| Plan | India monthly | India annual | International monthly | International annual |
|---|---:|---:|---:|---:|
| Free / Freemium | ₹0 | ₹0 | $0 | $0 |
| Premium Individual | ₹149 | ₹1,490 | $4.99 | $49.90 |
| Family Premium | ₹249 | ₹2,490 | $8.99 | $89.90 |
| Senior Citizen | ₹99 | ₹990 | $2.99 | $29.90 |
| Business Starter | ₹499 | ₹4,990 | $14.99 | $149.90 |
| Business Pro | ₹1,299 | ₹12,990 | $39.99 | $399.90 |
| Enterprise / Institutional | Custom quote | Custom quote | Custom quote | Custom quote |

For the five fixed-price paid plans, the proposed annual amount is ten times the monthly price (two months' equivalent discount). Enterprise pricing requires a negotiated quote and must not be inferred from the table.

## 3. Plan intent and candidate entitlements

These are product-direction descriptions, not a final feature entitlement catalogue:

- Free / Freemium: essential daily-helper workflows, basic account and profile, limited usage where operating costs require it.
- Premium Individual: higher AI usage, expanded personal document and voice tools, personal automation and storage, when those services are implemented and costed.
- Family Premium: multiple household profiles, permission-controlled sharing, shared lists and family reminders. Seat/profile limits must be explicitly published before sale.
- Senior Citizen: simplified navigation, larger text, voice-first assistance and optional trusted-contact workflows. Keep essential accessibility controls available across tiers; do not make safety-critical access paywalled.
- Business Starter: basic billing/cash-memo workflows, customer records, offers and business reports, subject to module implementation and tax/accounting review.
- Business Pro: expanded business workflows, staff/supplier roles, analytics and exports. Seat limits and data retention must be published.
- Enterprise / Institutional: organisation administration, role-based access, auditability, approved integrations, deployment controls and negotiated support/SLA. Contract and security review required.

No tier may unlock a capability solely because its name appears here. Entitlements must be backed by a live, tested service and server-side enforcement.

## 4. Regional pricing rules

- Resolve applicable price region using a reviewed billing-country and payment-provider policy; never trust a client-supplied currency or region alone.
- India price list is INR. International reference price list is USD initially; additional currencies require explicit country-pack configuration, local tax treatment, rounding rules and payment-provider support.
- Do not silently convert USD prices into INR or infer a local price from exchange rates. Store explicit regional price records with currency, billing interval, amount, effective dates and status.
- Display applicable taxes, renewal amount, billing interval, cancellation terms and any trial/discount conditions before checkout.
- These prices are tax-exclusive planning values unless a future approved country configuration explicitly states otherwise. Checkout must disclose the final tax-inclusive payable amount where required.
- Business Starter/Pro pricing is per organisation for this proposed baseline; included seats, additional-seat charges and usage limits remain to be specified before launch.
- Enterprise is quote-based, with contract currency, term, seat/usage scope, taxes and support commitments stated in the signed order.

## 5. Upgrade, downgrade and lifecycle architecture

Use a shared server-side subscription lifecycle, not client-side feature flags as the security boundary:

1. Discover: show Free and eligible paid plans, region/currency, included features, limits and proposed/live status.
2. Select: user chooses a plan and monthly or annual interval. Family/business organisation context is created or selected where relevant.
3. Quote: server calculates exact regional price, tax, discounts, proration and renewal terms. Client cannot set payable totals.
4. Consent: record acceptance of plan, price, billing interval, terms and renewal/cancellation disclosure.
5. Checkout: create a provider checkout session through a payment adapter. Never store card/bank credentials in the application.
6. Verify: activate or change entitlements only from authenticated, signature-verified provider events and reconciled payment state; do not trust browser redirects.
7. Provision: atomically apply subscription state and entitlement version, with idempotency and audit events.
8. Operate: meter usage, enforce limits server-side, notify users of renewals/failures and expose subscription history.
9. Upgrade: calculate and disclose immediate access, charge/proration and next renewal before confirmation; apply only after verified payment where payment is due.
10. Downgrade/cancel: disclose when the change takes effect, handle scheduled cancellation, preserve user data subject to policy and never delete data merely because a paid plan ends.
11. Recover: support payment retries/grace periods, disputes, refunds, chargebacks and entitlement suspension/reinstatement with auditable transitions.

Required shared components: package/plan catalogue, regional price catalogue, subscription state machine, entitlement service, usage metering, billing/payment adapter, webhook verification and reconciliation, tax/receipt integration, upgrade/downgrade manager, audit trail, notifications and support/admin tooling.

## 6. Minimum data and control model

A future implementation should represent at least:

- Plan: stable plan code, display name, lifecycle status, audience and version.
- Price: plan code, region, currency, interval, integer minor-unit amount, tax mode, effective-from/to, status and price version.
- Subscription: account/organisation owner, plan and price version, status, period start/end, renewal/cancel state, provider reference and timestamps.
- Entitlement: subject, feature code, limit/value, source subscription, effective interval and version.
- Usage: subject, metered feature, quantity, period, idempotency key and minimised metadata.
- Billing event: provider, event ID, signature-verification result, processing state and reconciliation reference; never store payment secrets.
- Audit: actor, transition, outcome, reason, correlation ID and timestamp.

Use explicit states such as draft, pending_checkout, trialing (only if a trial is actually offered), active, past_due, grace_period, cancel_at_period_end, canceled, suspended, expired and refunded. Define and test permitted transitions before implementation.

## 7. Security, privacy and consumer safeguards

- Entitlement decisions are server-side, deny by default and fail safely when subscription state is unavailable.
- Verify webhook signatures, timestamps, replay protection, event uniqueness and provider reconciliation.
- Apply idempotency to checkout, payment events, refunds and subscription transitions.
- Enforce account, household and organisation ownership boundaries; family/business membership is not implied by a subscription purchase.
- Minimise billing metadata, restrict staff access, define retention/deletion and provide user export/history where required.
- Never store full card numbers, CVV, banking passwords, UPI PINs or payment authentication secrets.
- Provide clear renewal, cancellation, refund, tax, support and complaint information under applicable domestic and international law.
- Do not claim PCI, tax, consumer-law or payment-provider compliance until independently verified for the actual deployment.

## 8. Rollout gates

Before any price becomes live, require owner approval of the commercial schedule; verified provider and country coverage; tax/legal review; published plan limits; functioning checkout and webhook reconciliation; tested upgrade/downgrade/cancel/refund paths; server-side entitlement tests; security/privacy review; receipts and customer support; and a production release decision.

Until those gates pass, rates remain proposed, payment collection remains out of scope, and the existing Free experience must not be disrupted.

## 9. Change policy

Update the machine-readable proposal in config/product-pricing.proposed.json together with this document. A later commercial update must create a new reviewed price version and effective date; never silently mutate an active customer price. Existing subscribers must receive required notice and consent/contract treatment before a price change.
