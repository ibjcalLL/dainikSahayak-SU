# External Provider Eligibility and Integration Governance Register

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-03 — External integration governance
- Version: 0.1
- Status: Initial governance register; no provider is approved or connected by this document
- Related: `docs/architecture/03-module-dependency-and-integration-matrix.md`, `docs/platform/02-capability-to-module-traceability-matrix.md`

## 1. Purpose

Track whether an external provider or public platform may be evaluated, tested, integrated and operated. Listing an integration family is not evidence that an API exists, that this project is eligible, or that the provider has granted access.

## 2. Provider status model

| Status | Meaning |
|---|---|
| Unidentified | No specific provider selected |
| Candidate identified | Provider/service identified for research only |
| Eligibility review | Official terms, eligibility and technical access being checked |
| Legal/privacy review | Purpose, lawful basis, consent, contracts and jurisdiction reviewed |
| Sandbox requested | Formal sandbox access requested; not yet granted |
| Sandbox authorised | Written/portal evidence confirms approved sandbox access |
| Security approved | Threat, credential, callback, data-flow and vendor review passed |
| Pilot approved | Named scope, test users, controls and rollback approved |
| Production approved | Contract, compliance, operational support and go-live sign-off complete |
| Suspended / rejected | Access or use is prohibited, unavailable, unsafe or no longer approved |

Never advance status based on marketing claims, third-party tutorials or a successful unauthorised test.

## 3. Integration family register

| ID | Integration family | Candidate modules / capabilities | Provider selection | Current status | Mandatory evidence and gates | Safe fallback |
|---|---|---|---|---|---|---|
| INT-01 | UPI payments and merchant collection | mod_07, mod_33, mod_60, mod_102; capabilities 11, 26 | Unidentified | Unidentified | Merchant eligibility; regulated provider/partner terms; payment flow and fees; signed callback specification; idempotency; refunds/disputes; reconciliation; security review; never collect/store UPI PIN. | No in-app payment; clearly labelled external/manual payment instructions where lawful. |
| INT-02 | Government service portals and status APIs | mod_02, mod_16–mod_20, mod_29–mod_32, mod_35–mod_36, mod_42–mod_44, mod_49, mod_92–mod_96; capability 24 | Agency/provider-specific; unidentified | Unidentified | Official agency identity; API/program terms; permitted use; jurisdiction; applicant consent; delegated authority; test credentials; rate limits; data retention; status provenance. | User-guided draft and official portal link; user completes submission. |
| INT-03 | DigiLocker and authorised document access | mod_02, mod_18–mod_20, mod_29–mod_32, mod_36, mod_43, mod_63, mod_83, mod_92; capability 25 | Unidentified | Unidentified | Current official API access route and eligibility; approved scopes; consent UX; token security/revocation; issuer metadata; permitted caching/retention; sandbox evidence. | User-provided document upload with explicit provenance; do not call it verified. |
| INT-04 | eSign / digital signature | mod_04, mod_16, mod_21, mod_30–mod_36, mod_49, mod_93–mod_95; capability 23 | Unidentified | Unidentified | Applicable legal framework; provider authorisation; signer identity/consent; document hash and tamper evidence; certificate validation; audit and dispute support. | Download/print draft for independent signing; do not simulate signature. |
| INT-05 | Document authenticity / issuer verification | mod_02, mod_18–mod_21, mod_29–mod_32, mod_36, mod_43, mod_63, mod_83, mod_92, mod_102; capability 22 | Issuer-specific; unidentified | Unidentified | Issuer-authorised verification route; evidence semantics; false-positive/negative handling; response signature; source and timestamp; user notice. | Display “uploaded / OCR extracted / not independently verified.” |
| INT-06 | Weather and rainfall data | mod_56, mod_55, mod_87–mod_90 | Unidentified | Unidentified | Data licence/terms; geographic resolution; update frequency; alert thresholds; source timestamps; outage/stale-data handling; safety review for severe-weather wording. | Label last-known data and timestamp; otherwise show unavailable and official source guidance. |
| INT-07 | Agricultural market / mandi prices | mod_15, mod_57, mod_60, mod_87 | Unidentified | Unidentified | Authoritative source, market coverage, commodity/grade/unit mapping, timestamp, licence, corrections and stale-data thresholds. | User-entered price with source note; no fabricated current price. |
| INT-08 | Maps, geocoding and routing | mod_67, mod_96, mod_102; capability 12 | Unidentified | Unidentified | Provider terms; location consent; precision minimisation; retention; offline/cache rights; route accuracy and safety disclaimers. | Manual location/address and text directions from an approved source. |
| INT-09 | Push, SMS and email delivery | Shared capabilities 09, 27, 28; many modules | Provider(s) unidentified | Unidentified | Sender/brand registration where required; consent and opt-out; template approval; delivery receipts; regional coverage; data processor terms; abuse prevention. | Local device notifications; in-app inbox; show delivery unavailable. |
| INT-10 | Email account connection and sending | mod_97; capability 27 where connected | Unidentified | Unidentified | Official OAuth/scopes; provider verification; least privilege; token revocation; draft/send distinction; explicit send confirmation; audit and data minimisation. | Generate copyable draft without account connection. |
| INT-11 | Healthcare, appointments and insurance | mod_82–mod_86 | Provider-specific; unidentified | Unidentified | Provider credentials/authorisation; health-data legal review; consent; clinical boundaries; data minimisation; breach response; insurer/TPA terms. | User-managed records and appointment notes; no diagnosis or claim approval promise. |
| INT-12 | Logistics, shipping and cross-border fulfilment | mod_102, staged phases 1–5 | Unidentified | Unidentified | Domestic service coverage first; seller/carrier contracts; tracking provenance; loss/return/dispute terms; export/customs/tax review before cross-border phases. | Seller-arranged fulfilment with transparent status; no unsupported delivery promise. |
| INT-13 | Identity, KYC and financial data aggregation | mod_02, mod_29, mod_71, mod_85, mod_90, mod_102 | Unidentified | Unidentified | Applicable regulated role and authorisation; provider/partner eligibility; explicit consent; narrow scopes; revocation; secure token handling; independent legal/security review. | User uploads or enters information; no credential collection or unrestricted account access. |
| INT-14 | AI, speech and translation providers | AI Mitra and capabilities 01, 04, 07, 29 | Provider-neutral adapter; no provider selected | Unidentified | Data processing terms; retention/training controls; region/residency; language quality; safety evaluation; model/tool isolation; cost/availability; fallback and deletion. | Basic deterministic navigation/help and typed interaction; disclose unavailable AI features. |

## 4. Required provider evidence packet

Before a provider can move beyond research, record:

1. Legal provider name, official domain and accountable relationship owner.
2. Official product/API documentation and version/date checked.
3. Eligibility criteria and written confirmation for this organisation/use case.
4. Terms of service, acceptable-use restrictions, commercial terms and contract.
5. Applicable laws, jurisdiction, data residency and cross-border transfer assessment.
6. Data-flow diagram, classification, minimisation, retention, deletion and subprocessors.
7. User consent text, scope, withdrawal and token revocation design.
8. Authentication, secret storage, callback signature, replay protection and incident contact.
9. Sandbox credentials/access evidence and test limitations.
10. Availability, rate limits, quotas, support, pricing and exit strategy.
11. Failure, outage, stale data, dispute, refund and manual fallback.
12. Security/privacy/domain approvals, accountable signatories and review date.

Store evidence references and access-controlled records; never place API secrets, tokens or private customer records in this register or Git.

## 5. Integration security and operational rules

- Isolate every provider behind an adapter; module business logic must not depend on provider-specific payloads.
- Use least-privilege credentials, separate sandbox and production secrets, rotation and revocation.
- Verify webhook signatures, timestamps and replay windows; reconcile provider state independently.
- Treat provider responses and external content as untrusted input.
- Minimise data sent externally; redact logs and traces.
- Provide user-visible connection status, consent scope and disconnect/revoke action.
- Define timeouts, rate limits, circuit breakers, retry rules and manual fallback.
- Never equate request acceptance, HTTP success or timeout with completed real-world action.
- Review material provider/API/terms changes before deployment.
- Maintain an exit plan to export user data and replace or disable the provider safely.

## 6. Marketplace rollout gates for mod_102

| Phase | Scope | Additional approval before phase entry |
|---|---|---|
| 1 | Domestic artisan discovery and marketplace foundations | Seller identity/verification model, product provenance, moderation, consumer terms, grievance/dispute process, domestic tax/payment/legal review |
| 2 | International storefront and overseas discovery | Target-country market and consumer-law review, currency/display policy, seller export readiness |
| 3 | International payments and shipping | Approved payment and carrier partners, FX/refund/chargeback handling, restricted-goods screening and destination coverage |
| 4 | Export compliance, customs and returns | Product classification, export documentation, customs duties, returns, tax and specialist compliance review |
| 5 | Global wholesale and marketplace expansion | Country-by-country legal, tax, logistics, seller due diligence, support and operational capacity approval |

No later phase is implied to be approved by approval of an earlier phase.

## 7. Review and change control

- Assign a named integration owner and legal/privacy/security reviewers before sandbox use.
- Revalidate provider terms and API versions at a defined cadence and before major release.
- Suspend an integration on suspected credential compromise, unauthorised use, material provider change or unresolved safety incident.
- Record approval date, evidence links, scope, limitations, expiry/review date and rollback owner.
- Keep user-facing claims aligned with actual provider state and evidence.

## 8. Current disposition

All 14 integration families are **Unidentified** at provider level. This is intentional: the project must not assume access to UPI, DigiLocker, eSign, government APIs, bank data, healthcare systems or other services before formal eligibility and approval.

**No external provider has been selected, authorised, connected or tested by this document.**

## 9. Eligible provider-authorization heads and reviewer qualifications

Only named, individually authenticated humans may hold provider-authorization roles. Provider sales representatives, vendors, contractors reviewing their own implementation, support agents and automated services are not eligible to approve this project's gates.

### Authorization leadership
- **Provider control head / selecting administrator:** active project administrator appointed through a recorded owner-governance decision; verified identity and authority; phishing-resistant MFA (passkey or hardware key preferred); security/privacy training; conflict disclosure; recent step-up authentication for production activation and revocation. May select, request reviews, record provider-granted sandbox access, activate only after all gates, suspend and revoke. Cannot approve any specialist gate.
- **App Owner / programme owner:** Dr. Patitpaban Pal remains accountable for scope and governance. Owner status alone does not create a runtime account, grant provider credentials, bypass independent review or replace specialist acceptance. Appointment/revocation of the control head must be separately recorded.
- **Deputy / emergency operator:** separately named and appointed with identical eligibility; time-limited break-glass access, reason capture, immediate alerting and post-incident independent review. Shared accounts are prohibited.

### Five independent specialist heads

| Head / role | Minimum eligibility | Required evidence |
|---|---|---|
| Provider eligibility — provider_eligibility_reviewer | Independent of selecting admin and provider; competent in provider onboarding, official API terms and organisation/use-case eligibility. | Official provider identity, current API terms/version, written eligibility/access confirmation, permitted scopes. |
| Legal/regulatory — provider_legal_reviewer | Qualified counsel or formally appointed competent legal/compliance reviewer for relevant Indian and cross-border jurisdictions; conflict screened. | Written jurisdictional assessment, contract/terms, regulatory role, liability and permitted-use determination. |
| Privacy/data protection — provider_privacy_reviewer | Demonstrated competence in purpose, consent, minimisation, retention, deletion, residency, processors and breach obligations. | Data-flow and proportionate privacy assessment, lawful-purpose/consent basis, processor/subprocessor and deletion evidence. |
| Security — provider_security_reviewer | Independent application/API/cloud security professional competent in threat modelling, identity, secrets, callbacks and incident response; not the implementer. | Threat model, scope review, security test results, callback signature/replay controls, secrets/rotation and vulnerability disposition. |
| Operations/reliability — provider_operations_reviewer | Independent SRE/operations owner competent in monitoring, SLOs, support, incident escalation, recovery, rollback and vendor exit. | Bounded pilot report, alerts/runbooks, support SLA, recovery/reconciliation, rollback and fallback evidence. |

### Appointment, independence and disqualification
1. Five different human identities are required for every integration. A person cannot occupy multiple seats even if assigned multiple reviewer roles.
2. Selecting administrator and anyone holding an administrator role are ineligible for all specialist seats on that integration.
3. Reviewers disclose financial, employment, family, vendor, implementation and other material conflicts; conflicted reviewers recuse and are replaced.
4. Role grants require verified identity, explicit least-privilege database assignment, integration scope, start/end dates, competence/training record and periodic recertification. No role is inferred from title, ownership, vendor status or email domain.
5. No reviewer approves their own code, configuration, provider relationship or evidence. Prefer separate people/reporting lines for legal, privacy and security.
6. Authorization is scoped to one integration, provider, environment, purpose, data category and API scopes. It does not transfer to another family or environment.
7. Revoke role eligibility when employment/authority ends, conflict emerges, account is suspended, training lapses or evidence is invalidated. Material provider/API/terms/data-flow/subprocessor/security/jurisdiction/scope changes require fresh review.
8. Evidence references point to access-controlled records only; never store credentials, tokens, personal records or secret payloads in evidence fields or Git.
9. No provider may proceed when identity, eligibility, lawful purpose, privacy, security, operational support or written sandbox grant is unproven.

## 10. Admin-controlled provider authorization workflow

The administrator is the accountable control-plane operator for provider selection and activation. This does not grant the administrator authority to self-approve eligibility, legal/privacy, security or operational reviews.

### Workflow and decision rights

1. Select candidate — administrator only. Select a provider for one integration family and record official identity, purpose, proposed scopes and evidence references. Selection does not connect it.
2. Eligibility review — independent eligibility reviewer. Confirm official provider identity, organisational/use-case eligibility, current API access route and written terms.
3. Legal review — independent legal reviewer. Review jurisdiction, contractual terms, regulatory obligations, liability and permitted use.
4. Privacy review — independent privacy reviewer. Review data minimisation, consent, lawful purpose, retention/deletion, residency and subprocessors.
5. Sandbox authorization — administrator records provider-granted access. Require written evidence of the provider's sandbox grant and completed eligibility, legal and privacy reviews. This records sandbox access; it does not enable production calls.
6. Security review — independent security reviewer. Verify threat model, scopes, secret storage, callback authentication, replay protection, logging, incident response and test results.
7. Pilot/operations review — independent operations reviewer. Verify support, monitoring, rollback, quotas, failure handling and bounded pilot evidence.
8. Production activation — selecting administrator only. Enable only after five distinct specialist reviewers have approved with evidence: eligibility, legal, privacy, security and operations. The administrator cannot occupy any of those reviewer slots.
9. Suspend/revoke — administrator or security reviewer may suspend immediately; administrator may revoke. Suspension disables external calls. Re-enablement requires a fresh review/approval cycle, not a client-side toggle.

### Enforcement and audit requirements

- Derive administrator and reviewer roles only from a verified server-side identity/session and database role assignments. Never accept role, actor ID, provider status or external_calls_enabled from the browser/mobile client as trusted input.
- Every state transition must be server-side, transactional, version-checked and recorded in the append-only audit trail with actor, action, integration ID, timestamp, outcome, evidence reference and correlation ID. Never log credentials, access tokens or customer payloads.
- Use separate reviewer identities for all five specialist approvals. The selecting administrator cannot approve their own review gates; one person cannot fill multiple independent reviewer roles.
- Provider credentials are stored only in a managed secret store, scoped to one integration/environment, and never in Git, mobile bundles, database review evidence or logs.
- Default state is unidentified; external calls remain disabled in every state except explicitly activated production_approved.
- A provider's own authorization, sandbox invitation or API key is not our internal approval. Both sides' authorization must be evidenced.
- This workflow is not yet exposed as an active admin API: the admin profile remains inactive until authentication, server-side RBAC, session lifecycle, audit persistence and independent security acceptance are complete.
