# Consumer Rights & Complaint Assistant — Detailed Module Specification

- Module ID: mod_94
- Exact catalogue name: Consumer Rights & Complaint Assistant
- Specification version: 0.2
- Status: Draft — first-pass WP-07 R3 High semantic review complete; independent consumer/legal/security/privacy review pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open
- Shared capability mapping: WP-07 proposed R/O/C/N mapping and first-pass semantic review complete; independent approval pending
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and intended users
Help consumers organise purchase/service facts, prepare factual complaint drafts, identify potentially relevant official grievance channels and track user-reported outcomes. Intended for consumers and authorised representatives.

## 2. Scope and exclusions
In scope: chronology, seller/service-provider details, invoice/order references, issue description, requested remedy, evidence checklist, editable complaint drafts and source-linked escalation guidance.
Out of scope: legal representation, adjudicating liability, guaranteeing refund/replacement/compensation, threatening or defamatory content, initiating chargebacks, or submitting a complaint without explicit authorised workflow and confirmation.

## 3. Functional requirements
- FR-001 Capture product/service, transaction date, amount, seller, order/reference and issue.
- FR-002 Attach user-provided evidence with file validation and malware checks.
- FR-003 Build a factual chronology distinguishing observed facts, user belief and unresolved claims.
- FR-004 Generate neutral editable complaint and follow-up drafts.
- FR-005 Suggest an official channel only when supported by current jurisdiction-specific source data.
- FR-006 Track dates, reference numbers and status with provenance labels.
- FR-007 Export, correct and delete records under retention policy.

## 4. Workflow and states
Intake → evidence review → chronology → draft → user review → export or separately authorised submission → track response → close/reopen. Case states: draft, ready, user-reported submitted, provider-verified submitted, response received, resolved by user, disputed, closed. A refund is complete only when the user or verified payment/provider evidence confirms it.

## 5. Inputs, validation and outputs
Validate amount/currency, dates, contact formats, required fields and attachment types. Do not infer seller wrongdoing from a complaint alone. Output a factual summary, editable letter, evidence checklist and channel guidance with source/date.

## 6. Data classification and lifecycle
Order identifiers, contact details, payment references and attachments are restricted. Mask payment data; never request full card number, CVV, PIN, OTP or account password. Encrypt records, restrict access, audit exports/shares and provide retention/deletion controls.

## 7. Roles, permissions and consent
Consumer owns the case. A delegate receives purpose- and time-limited access. External sharing requires a preview of recipient, message and attachments plus explicit confirmation. No auto-contacting sellers, regulators or payment providers.

## 8. Offline and sync
Allow offline drafting and evidence indexing. Display pending sync. Conflicting chronology or remedy changes must preserve both versions and require resolution. Channel directories and legal guidance display freshness.

## 9. Integrations
Potentially link official consumer grievance channels, seller support and payment-provider instructions only through verified sources. No scraping, payment reversal, chargeback or complaint submission is assumed available. Any provider integration requires eligibility, terms, security and user-consent review.

## 10. Shared platform capability dependencies — WP-07 first-pass review

**Proposed Required (R):** 02, 03, 05, 10, 13, 16, 17, 18, 34, 36, 37

**Proposed Optional (O):** 01, 04, 07, 19, 31, 32

**Proposed Conditional (C):** 09, 27

**Proposed Not applicable (N):** 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 33, 35, 38

Rationale: editable complaint drafts, evidence organisation, source search, secure private records and privacy lifecycle are core. Local reminders and remote delivery are conditional on explicit user choice and approved delivery channels. Capability 06 is N because file attachment/evidence preservation is not OCR. Capability 11 is N because payment instructions and refund tracking do not initiate UPI payments. Capabilities 22/24/25 are N because source-linked channel guidance is not authenticity verification, an agency gateway or DigiLocker retrieval. Capability 33 is N because PDF/document export is distinct from structured data import/export. Capability 35 is N because a complaint narrative or payment-secret prohibition does not create a fraud-scoring workflow. No chargeback, adjudication or unapproved submission is implied. All classifications remain proposals pending consumer/legal, security and privacy review.
## 11. UX and localisation
Provide neutral wording, accessible evidence checklist, voice input with confirmation, multilingual output and clear distinction between complaint draft and official case. Preserve original receipts and text unchanged.

## 12. Risks and controls
Risks: false allegations, privacy leakage, phishing channels, outdated escalation guidance and refund-status confusion. Controls: fact/source labels, verified official links, payment-secret prohibitions, destination confirmation and correction/audit history.

## 13. Acceptance criteria
- Drafts distinguish facts from opinions and unresolved allegations.
- No guarantee of refund, replacement or compensation is made.
- Sensitive payment credentials are never collected.
- Official channel guidance includes source and checked date.
- Export/submission states are not conflated.
- Every correction and external share is auditable.

## 14. Open decisions and readiness
Confirm initial jurisdiction, authoritative channel sources, evidence retention and legal escalation wording. Legal, privacy and consumer-domain review required. Draft only; no implementation, testing or release approval.

## 15. Observability, operations and support

### Operational metrics
Track draft completion, attachment validation failures, source freshness, correction events, export outcomes and user-reported case-state changes using minimised metadata. Do not log complaint narratives, payment references or evidence contents. Monitor official-channel links for staleness and abuse reports.

### Support and incident handling
Provide correction and takedown paths for unsafe channel listings, accidental disclosure and abusive generated wording. Preserve user originals and audit external-share confirmations. Escalate contested legal interpretation or high-value disputes to qualified consumer/legal support.

## 16. Dependencies, risks and open decisions

- Confirm launch jurisdictions, official grievance-channel sources, consumer-protection procedure and retention requirements.
- Define evidence-file limits, malware scanning, redaction, access delegation and deletion/backup expiry.
- Map document export, source directory, consent, audit, secure storage and notifications.
- Chargebacks, payment reversals, legal representation and complaint submission are outside baseline.
- Risks include false allegations, phishing destinations, evidence tampering and mistaken refund status.

## 17. Release recommendation and readiness

Proposed release tier: Open; no Stable Release commitment. A factual complaint-drafting and evidence-checklist workflow may be evaluated after legal/consumer-domain review, verified channel sourcing, privacy/security testing and language/accessibility QA. Do not enable submission, chargeback or payment actions by default. Rollback must disable stale channels and preserve user-owned drafts.

Specification completion is not implementation, test passage, specialist approval or release authorisation.
