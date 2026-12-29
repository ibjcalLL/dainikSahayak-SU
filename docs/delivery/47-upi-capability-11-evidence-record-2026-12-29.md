# SR-03 Capability 11 — UPI evidence record

- Project: Dainik Sahayak Supreme Ultra
- Capability: SR-03 / 11 — Verified UPI payment integration
- Related provider integration: INT-01 — UPI payments and merchant collection
- Evidence date: 2026-12-29
- Audited base commit: `dd0e09aafc1e8cb9fb996436bfac378d9b5deafb`
- Evidence change commit: `5de586744f0fcfb26afb47868895c909485274d8` (dedicated test); matrix refresh follows on this branch
- Disposition: **not verified; not accepted**
- Evidence class: fail-closed readiness and safety evidence only

## What is evidenced in the repository

The current integration registry at `apps/api/src/dainik_sahayak_api/integration_registry.py` contains INT-01 with:

- `provider: null`
- `status: "unidentified"`
- `external_calls_enabled: false`
- Safe fallback: no in-app payment; use clearly labelled external/manual instructions.

The read-only registry returns defensive copies and does not probe or call an external provider. Its status API exposes the same readiness state without representing an unidentified provider as connected.

A dedicated regression test was added to `apps/api/tests/test_integration_registry.py`:
`test_upi_capability_11_has_no_provider_or_money_movement_enabled`.

It asserts that INT-01 has no selected provider, remains unidentified, keeps external calls disabled, exposes the safe fallback, and that the registry reports zero externally enabled integrations. Existing tests in the same file also cover defensive copies, exact lookup, endpoint status, non-cacheability and security headers.

**CI execution of the new dedicated test is pending for this evidence branch.** Source presence and test assertions are not represented as a passing execution until the corresponding CI run completes.

## What this evidence does not prove

This is not a UPI payment integration and must not be described as one. There is no provider-specific adapter, sandbox or production access, payment intent/session, real payment execution, signed webhook verification, replay protection, idempotent payment-state transition, settlement/reconciliation, refund/dispute workflow, or provider operations/support evidence. No UPI PIN, payment credential, customer financial data or secret is collected by this registry.

No simulated transaction, fake provider approval, or test credential is used as substitute evidence.

## Remaining gates before implementation or acceptance

1. Programme owner selects an eligible regulated provider/partner and records merchant/legal onboarding evidence.
2. Provider grants documented sandbox access and separately authorises production access; secrets remain in approved secret storage, never Git.
3. Approve the provider API contract, payment intent/session lifecycle, user confirmation, callback signature and replay protection, idempotency, reconciliation, refunds/disputes, audit trail and operational support.
4. Complete independent legal, privacy and UPI security review, plus provider-specific positive, negative, boundary, failure, webhook and reconciliation tests.
5. Demonstrate authorised sandbox end-to-end execution and independently reconciled results; production activation requires separate approval and controlled rollout.
6. Obtain independent specialist review and record formal acceptance against the versioned capability contract.

Until those gates are evidenced, INT-01 must remain unidentified and external calls disabled. The current fail-closed behaviour is the safe fallback, not a substitute for the requested payment capability.

## Matrix treatment

The SR-03 implementation matrix maps the registry source and test file to capability 11 as readiness evidence. Its implementation, provider authorisation, integration, runtime/device and formal acceptance statuses remain **not verified / not accepted**. This evidence refresh does not reduce the outstanding 140-item release acceptance count.
