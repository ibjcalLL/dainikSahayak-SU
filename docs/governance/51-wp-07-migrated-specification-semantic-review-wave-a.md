# WP-07 — Migrated Specification Semantic Review, Wave A

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — Substantive specification review
- Review date: 2026-12-26
- Scope: mod_55, mod_83, mod_92 and mod_100
- Inputs: current 0.2 module specifications after canonical 17-section migration
- Status: First-pass semantic review complete; critical specialist/security evidence remains open

## 1. Review method and limits

The review examines module-specific requirements and controls across the 17-section specifications, with particular attention to the high-impact domains represented in this wave: crop disease assessment, health-document storage, government application tracking and digital account safety. This is a repository-document desk review, not an agronomic, clinical, cryptographic, legal or government-provider certification. No source, provider, test execution or named review was independently verified.

## 2. Overall result

All four specifications preserve meaningful module-specific content and important safety boundaries. In particular, mod_55 supports abstention and expert referral rather than definitive diagnosis; mod_83 treats health records as highly sensitive and uses item-level grants; mod_92 separates manual from provider-confirmed status; and mod_100 explicitly excludes credential storage and account login.

All four remain high-impact drafts. The critical gates are not satisfied by having them documented: validated crop/region evidence, independent cryptographic and privacy design, agency-specific provider authorisation, and strict prohibition of credential handling require testable evidence and named reviewers.

## 3. Module-by-module review

### mod_55 — Crop Disease Identification Assistant

**Adequate coverage:** crop/region validation, uncertainty and abstention, no unreviewed pesticide dosage, explicit image consent, coarse location, no training use without separate opt-in, offline capture without fabricated diagnosis, and expert referral.

**Remaining gaps to resolve:**
- Define minimum model validation evidence by crop, variety, growth stage, region, season and image/device conditions; include out-of-distribution detection and mandatory abstention thresholds.
- Define expert-labelled evaluation datasets, sampling and bias review, false-negative/false-positive harm analysis, model/version rollback and independent plant-pathologist sign-off before any candidate cause is shown.
- Specify whether uploaded images are processed transiently or retained, processing location/provider, deletion of derivatives/backups, EXIF stripping and consent withdrawal.
- Add adversarial and field tests for mixed infections, nutrient deficiency, abiotic stress, poor lighting, low-resolution images, misleading user captions and unsafe requests for pesticide mixtures/dosage.
- Treat all agronomic recommendations as separate reviewed content; label source, crop/region applicability and checked date. The safe baseline can be symptom capture and referral without diagnostic inference.

**Disposition:** R4 Critical. No diagnostic inference or chemical guidance should be implemented until independent agronomy, model-validation, privacy and security gates pass. WP07-R035 remains Open.

### mod_83 — Health Record & Medical Report Vault

**Adequate coverage:** highly sensitive data classification, tenant isolation, item-level grants, expiry/revocation, no routine support access, encrypted storage, no plaintext fallback, no clinical diagnosis, explicit OCR limits, deletion/backup disclosure and critical threat-model/penetration-test gates.

**Remaining gaps to resolve:**
- Specify cryptographic architecture: envelope encryption, per-user/per-object key hierarchy, key custody, rotation, device binding, recovery, revocation and separation of duties. Avoid inventing a design before security review.
- Define authenticated recipient identity and secure delivery; specify how offline cached files are protected, revoked after device loss and prevented from persisting in uncontrolled app backups.
- Define deletion semantics across active object store, replicas, OCR derivatives, thumbnails, caches, logs, backups and recipient downloads; distinguish inaccessible, scheduled expiry and verified deletion.
- Define security objectives and measurable operational targets (availability, recovery point/time, key-loss recovery, incident notification and restore drills) with accountable owners.
- Test cross-tenant/object IDOR, grant expiry/revocation races, recipient account changes, lost/stolen device, backup restore of revoked grants, key compromise, support break-glass, malicious uploads and OCR/AI permission bypass.
- Confirm applicable health-data legal basis, data residency, processor contracts and child/guardian rules before storage or sharing is enabled.

**Disposition:** R4 Critical. Health document storage/sharing must remain blocked pending accepted threat model, cryptographic design review, privacy/legal review, penetration testing and recovery evidence. WP07-R062 remains Open.

### mod_92 — Government Application Status Tracker

**Adequate coverage:** user-entered versus provider-confirmed state distinction, minimal/masked reference data, no credential/OTP capture, no scraping, per-agency integration gates, consent revocation, stale result handling and manual tracker fallback.

**Remaining gaps to resolve:**
- Define an agency-by-agency integration evidence pack: authoritative provider identity, written eligibility/terms, permitted purpose, authentication model, data fields, consent wording, sandbox, rate limits, status semantics, timestamps, outage behaviour and contact for incident escalation.
- Prevent reference-number enumeration and cross-applicant lookup; require applicant ownership/authorisation proof appropriate to each provider and minimise reference retention.
- Specify provider response signature/authenticity, correlation IDs, idempotency, replay protection, timestamp trust, stale thresholds and handling of contradictory status responses.
- Distinguish “provider returned a status” from “agency decision is final”; preserve exact provider wording and avoid AI interpretation that changes legal/administrative meaning.
- Test expired/revoked consent, guessed references, wrong-applicant responses, replayed/contradictory results, provider outage, duplicate events, stale cache and user correction of manual entries.

**Disposition:** R3 High provisional. Manual tracker/reminder may be evaluated separately; provider-confirmed status remains disabled until each agency adapter passes legal, security, privacy and contract testing. WP07-R071 remains Open.

### mod_100 — Password & Digital Account Safety Manager

**Adequate coverage:** baseline excludes password/passkey/recovery-code/OTP storage, autofill, account login, scraping and credential testing; secret-like text must not be persisted, echoed, indexed or sent to AI; sharing is private by default; future vault requires a separate architecture and approval.

**Remaining gaps to resolve:**
- Keep the user-facing product concept and dashboard label explicitly “Digital Account Safety Assistant”; retain the canonical catalogue ID/name only as document-control metadata until a formal catalogue change is approved. Do not imply password-manager or vault functionality.
- Define secret-handling boundaries for all input channels: text, voice transcription, OCR, attachments, clipboard, analytics, crash reports, backups, search indexes and AI prompts. Secret detection is defence-in-depth, not a guarantee.
- Define source ownership/freshness and safe incident-response content for major account providers and relevant Indian cyber-safety reporting channels; do not imply the app can recover accounts or reverse fraud.
- Add tests for secrets pasted into every input channel, prompt injection requesting account login, phishing-link redirects, coercive family access, support impersonation, stale security advice and deletion/backup propagation.
- Assign an accountable security owner and establish a hard change-control gate: any proposal to store, generate, autofill or sync credentials requires a new threat model, cryptographic design, penetration test and explicit owner approval.

**Disposition:** R4 Critical. Keep baseline strictly non-secret and checklist/education oriented. No credential vault, password manager or account-action feature is authorised. WP07-R079 remains Open.

## 4. Cross-module actions

1. Complete module-specific WP-03 capability mapping, including Required/Optional/Conditional/N/A rationale, owners, data/API/event contracts, permissions, offline tier and test evidence.
2. Assign named domain, security/privacy, legal/compliance, accessibility and QA reviewers as applicable.
3. Convert all listed acceptance gaps into executable synthetic tests and independently reviewed evidence.
4. Keep provider-confirmed government status, crop diagnosis and sensitive health vault functionality behind separate approval gates.
5. Preserve non-secret-only scope for mod_100 and use the user-facing label Digital Account Safety Assistant.
6. Keep all release tiers Open pending separate WP-04 decisions.

## 5. Evidence and disposition

The four current specification files were fetched from the repository and reviewed. This report does not verify any external provider, legal basis, agronomic dataset, cryptographic implementation or test execution. No application code, test suite, provider integration, CI execution, APK or release was created or verified.

**Disposition:** Wave A first-pass semantic review complete. All four specifications remain drafts. Critical/high remediation findings remain Open; no finding is closed by this review.
