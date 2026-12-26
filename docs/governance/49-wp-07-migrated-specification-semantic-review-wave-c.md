# WP-07 — Migrated Specification Semantic Review, Wave C

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — Substantive specification review
- Review date: 2026-12-26
- Scope: mod_91, mod_93, mod_94, mod_96, mod_97, mod_98, mod_99 and mod_101
- Inputs: current 0.2 module specifications after canonical 17-section migration
- Status: First-pass semantic review complete; corrective evidence and specialist approvals remain open

## 1. Purpose and review method

This review examines whether the migrated specifications contain meaningful, module-specific requirements and controls, rather than merely the required section headings. It checks scope boundaries, user actions and states, data classification, permissions, offline behaviour, integration assumptions, AI Mitra boundaries, risks, testable acceptance criteria, operational controls and release gates.

This is a desk review of repository documents. It is not a legal, cooperative-governance, consumer-law, security, privacy, accessibility or engineering certification. No external provider, statute, source register, test result or owner was independently verified by this review.

## 2. Overall result

All eight specifications contain substantive module-specific content across the canonical sections. Their strongest common design choices are draft-first workflows, explicit user confirmation for consequential actions, source/provenance labels, preservation of user originals, constrained AI Mitra authority, and explicit separation between proposed capability and provider-confirmed outcomes.

The main remaining gap is evidence and operational specificity: capability mappings are still pending; named owners/reviewers are unassigned; source registers and freshness rules are not yet operational artefacts; and many acceptance criteria need executable negative, boundary, permission, offline and abuse tests. No module is approved for implementation or Stable Release by this review.

## 3. Module-by-module review

### mod_91 — Farmer Cooperative & Group Manager

**Adequate coverage:** consent-based invitations, least-privilege roles, member-submitted records, draft/internal statements, correction history, dispute flags, offline conflict review and exclusion of statutory audit, credit, procurement and autonomous payments.

**Remaining gaps to resolve:**
- Define a configurable governance model without assuming one cooperative statute/bylaw applies everywhere: role appointment/removal, quorum, voting eligibility, resolution approval and dispute/appeal path.
- Specify ledger semantics for quantities, units, valuation, contribution versus payment, period close/reopen and reconciliation. Never present an internal contribution ledger as a statutory or audited account.
- Define member notice and access rights, group exit consequences, retention/legal-hold rules and handling of a disputed member's records.
- Add permission-matrix tests for collusion, admin self-approval, bulk export, role downgrade, exited-member access and concurrent offline financial edits.

**Disposition:** High-priority domain/governance and privacy review required. WP07-R070 remains Open.

### mod_93 — RTI Application Drafting Assistant

**Adequate coverage:** user-reviewed drafts, no fabricated facts, source/date labels, export distinct from filing, applicant/delegate permissions, no credential capture or portal scraping, and explicit submission/payment gates.

**Remaining gaps to resolve:**
- Build a versioned jurisdiction/source register distinguishing Central and relevant State/UT procedures, public-authority/PIO mapping, fee and accepted payment method, language, time limits, exemptions, transfer rules, first appeal and escalation routes.
- For each procedural rule store source URL/document, jurisdiction, effective date, checked date, owner, review cadence and stale/withdrawn state; suppress unsupported instructions.
- Test ambiguous authority selection, outdated fee/deadline, incomplete applicant details, translated question meaning, attachment leakage and export mistakenly treated as submission.
- Define retention and deletion of drafts, attachments, source snapshots and generated PDFs, including backup expiry.

**Disposition:** Legal/procedural source governance and language QA required. WP07-R072 remains Open.

### mod_94 — Consumer Rights & Complaint Assistant

**Adequate coverage:** factual chronology, separation of facts/opinions/unresolved allegations, editable neutral drafts, payment-secret prohibitions, evidence preservation, verified-channel sourcing and no refund or liability guarantees.

**Remaining gaps to resolve:**
- Define initial jurisdiction and authoritative source register for consumer commissions, national/state portals and relevant sectoral grievance channels, including eligibility, limitation periods, fees, escalation and current contact details.
- Define evidence authenticity/provenance labels and correction workflow for OCR-derived invoice data; preserve original evidence and avoid presenting an allegation as established fact.
- Add tests for disputed transaction dates, partial refunds, chargeback confusion, impersonation/phishing channels, vulnerable users and requests containing defamatory or threatening language.
- Clarify retention, deletion, legal hold and delegate access for complaint evidence and payment references.

**Disposition:** Consumer-law source governance, privacy and specialist review required. WP07-R073 remains Open.

### mod_96 — Public Service Directory

**Adequate coverage:** official versus community-submitted distinction, provenance and last-checked date, moderation, takedown, stale offline cache warnings, coarse location defaults and explicit exclusion of dispatch/live availability claims.

**Remaining gaps to resolve:**
- Define source trust tiers and per-category verification cadence; emergency, health and safety-critical contact details need stricter verification and expiry than ordinary listings.
- Specify measurable freshness thresholds, automatic expiry/suppression, re-verification owner, escalation SLA and evidence required before restoring a suspended critical listing.
- Define licensing/reuse checks for official datasets, geocoding terms, duplicate resolution, appeal against moderation and transparent ranking/sponsored placement policy.
- Test stale cached emergency contacts, spoofed official listings, malicious correction reports, location precision leakage, inaccessible listings and outage/takedown propagation.

**Disposition:** Operational verification and moderation model must be staffed and tested before public rollout. WP07-R075 remains Open.

### mod_97 — Email & Message Drafting Assistant

**Adequate coverage:** factual preservation, placeholders for unknowns, no-send-by-default, visible recipient/content/attachment review, least-privilege optional connectors, revocation and separation of provider-accepted from delivered/read.

**Remaining gaps to resolve:**
- Define explicit connector permission profiles (local-only, draft-create, send) and keep inbox read/search scopes disabled unless separately justified and consented.
- Specify sender identity, recipient resolution, alias/CC/BCC handling, attachment scanning, external-recipient warning, undo/recall limitations and idempotency for uncertain provider responses.
- Require a second, high-salience confirmation for bulk or unusually sensitive/consequential sends; add rate limits and abuse controls without enabling unsolicited bulk messaging.
- Test prompt injection in quoted email, malicious attachments, wrong-recipient near misses, translation changes to amounts/dates/commitments, duplicate send retries and token revocation.

**Disposition:** Local draft-only workflow is the safer baseline; connector and sending capabilities need separate security/privacy review. WP07-R076 remains Open.

### mod_98 — Image & Document Editing Studio

**Adequate coverage:** immutable originals, reversible working copies, extraction-tested redaction requirement, local-first processing, temporary-file controls, explicit cloud consent and prohibition of deceptive alteration/certification.

**Remaining gaps to resolve:**
- Expand redaction verification to cover OCR/text extraction, image pixels, PDF layers, annotations, comments, embedded attachments, thumbnails, metadata and incremental-save remnants; validate on the final exported artefact.
- Warn when edits invalidate or remove digital signatures, certificates, form fields, accessibility structure, provenance or embedded metadata; never imply a modified signed document remains valid.
- Define format allowlists, parser sandbox/resource limits, library licence/security update ownership and handling of encrypted/corrupt/active-content files.
- Test recovery after crash, export failure, backup/temporary-file cleanup, residual redaction and malicious input. Preserve original hashes where appropriate.

**Disposition:** Security and document-integrity review is a blocking gate for redaction and broad format support. WP07-R077 remains Open.

### mod_99 — QR Code & Barcode Utility

**Adequate coverage:** explicit camera permission, local processing, preview-before-open, decode-only payment QR handling, no payment execution, no automatic link opening and no guarantee of destination safety.

**Remaining gaps to resolve:**
- Define strict URI scheme allowlists and safe handling of redirects, shortened URLs, Unicode/confusable domains, embedded credentials, IP-literal hosts and deep links; unknown or unsupported schemes must remain inert text.
- Distinguish decoding, syntactic validation, reputation checks and verified merchant/payment identity; do not label any of these as a general safety guarantee.
- Define supported symbologies, encoding normalisation, maximum payload lengths and privacy rules for optional scan history/diagnostics.
- Test malicious/deceptive QR payloads, payment-looking codes, Wi-Fi secret exposure, camera permission revocation, offline scans and accidental link activation.

**Disposition:** Security/usability review and executable hostile-payload tests required. WP07-R078 remains Open.

### mod_101 — Digital File Converter & Compressor

**Adequate coverage:** explicit format allowlist, parser validation, local-first processing, bounded resource use, isolated parsing, immutable originals, output validation, temporary-file cleanup, licence review and per-file batch states.

**Remaining gaps to resolve:**
- Define concrete per-format and per-platform size, time, memory, pixel/page, archive expansion and nested-archive limits; do not enable archive extraction unless separately threat-modelled.
- Specify sandbox isolation boundaries and permissions, process termination, path traversal/Zip Slip and symlink handling, external entity/resource loading, macro/script inertness and network egress denial.
- Add reproducible malformed-file, decompression-bomb, parser-fuzz, interrupted-job, disk-full, partial-batch and output-integrity test suites.
- Define vulnerability monitoring, software bill of materials, patch SLA, licence attribution and per-format emergency disable procedure.

**Disposition:** Security architecture and parser-hardening evidence required before implementation of broad format support. WP07-R080 remains Open.

## 4. Cross-module findings and dependencies

1. All eight specifications state that module-specific WP-03 shared-capability mapping is pending. Complete Required/Optional/Conditional/Not applicable mapping with rationale, data/API/event contracts, permissions, offline tier, ownership and test evidence.
2. All eight have unassigned product/domain and engineering owners; reviewer fields are placeholders. Assign accountable people and named specialist reviewers before formal approval.
3. Source freshness must be treated as an operational control, not merely a field in a specification. RTI, consumer channels and public-service listings require named source owners, review cadences, stale suppression and incident response.
4. Consequential external actions must retain distinct states for draft, user-confirmed, provider-accepted, provider-confirmed and final outcome. Never infer successful submission, sending, payment, delivery or refund.
5. Security and privacy acceptance criteria need executable abuse, permission, retention/deletion, offline conflict, failure-recovery and data-leakage tests.
6. Release tier remains Open for all eight. This review does not select any for Stable Release.

## 5. Required next actions

- Update WP07-R070, R072, R073 and R075–R078, R080 with the additional acceptance evidence in this review; keep all Open.
- Complete the remaining migrated-specification semantic reviews (Waves A and B) using the same checklist.
- Reconcile the 102 × 38 capability matrix and module ownership model.
- Create source registers, golden test vectors and security test plans where applicable.
- Obtain named specialist review and independent evidence before changing any finding status.

## 6. Evidence and disposition

The eight current specification files were fetched from the repository and reviewed in full. This report is a documentation review only; no application code, test suite, provider integration, CI execution, APK or release was created or verified.

**Disposition:** Wave C first-pass semantic review complete. Eight specifications remain drafts. Existing remediation items remain Open; no finding is closed by this review.
