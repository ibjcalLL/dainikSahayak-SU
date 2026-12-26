# WP-07 — Migrated Specification Semantic Review, Wave B

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — Substantive specification review
- Review date: 2026-12-26
- Scope: mod_01, mod_07, mod_18, mod_29 and mod_42
- Inputs: current 0.2 module specifications after canonical 17-section migration
- Status: First-pass semantic review complete; corrective evidence and specialist approvals remain open

## 1. Review method and limits

The review checks substantive completeness of each migrated specification across purpose, boundaries, functional requirements, workflows, data lifecycle, permissions, offline behaviour, sources/integrations, AI Mitra boundaries, risk controls, operational support, acceptance tests and release gates. It is a repository-document desk review, not a legal, tax, identity-security, public-policy or engineering certification. No external source, calculation, test result, provider permission or named reviewer was independently verified.

## 2. Overall result

All five specifications retain meaningful module-specific requirements after migration. Their strongest controls include draft-only application assistance, immutable issued billing records, explicit separation of member-addition from name-correction, prohibition on identity-secret collection, and non-adjudicative scheme discovery.

The main remaining gaps are executable evidence and governance specificity: authoritative source registers need named owners and review cadence; formula/rule test vectors remain pending; module-to-capability mapping is incomplete; and owners/reviewers remain unassigned. All five remain drafts.

## 3. Module-by-module review

### mod_01 — Leave Application (School / Office)

**Adequate coverage:** distinct school/workplace context, factual draft-only generation, date-order validation, minimised health details, parent/guardian permissions, offline drafts, no automatic send and clear export-versus-delivery states.

**Remaining gaps to resolve:**
- Define configurable school/employer calendar and leave-day counting rules (weekends, holidays, half-days, timezone and inclusive/exclusive dates); do not assume one policy applies to every institution.
- Distinguish user-declared reason categories from institution-specific leave entitlements; any policy guidance requires an identified current source and employer/school scope.
- Test date boundaries across month/year/leap-day, timezone changes, school versus workplace templates, guardian authority, shared-device access and deletion/backup expiry.
- Clarify whether attachments are excluded from the baseline; if later supported, add file scanning, data minimisation and explicit sharing controls.

**Disposition:** Suitable as a draft/export-only concept for further evaluation; privacy, localisation and accessibility evidence remain pending. WP07-R008 remains Open for the migration cohort; substantive test evidence remains open.

### mod_07 — Cash Memo / GST-Ready Retail Bill

**Adequate coverage:** cash memo versus tax-invoice distinction, deterministic decimal arithmetic, effective-dated tax rules, immutable issued snapshots, linked corrections, offline collision safeguards, role controls and no unapproved statutory filing.

**Remaining gaps to resolve:**
- Produce independently reviewed golden vectors for line-level versus invoice-level discounts, tax-inclusive/exclusive prices, split tax components, rounding at each stage, mixed rates, returns/credit notes, zero-rated/exempt cases and precision boundaries.
- Define a versioned India GST ruleset schema with jurisdiction, effective period, source citation, reviewer, applicability assumptions and expiry; no current rate or HSN/SAC conclusion should be inferred from a format check.
- Resolve offline number allocation across multiple devices and concurrent issuance; where uniqueness cannot be guaranteed, block offline issue and permit draft-only operation.
- Specify audit and correction semantics for credit notes, voids, duplicate bills, failed sync and statutory retention; do not overwrite issued history.
- Test seller-declared registration status, buyer-field minimisation and the distinction between “GST-ready layout” and verified legal compliance.

**Disposition:** Basic cash memo and deterministic calculator may be evaluated separately; tax-invoice mode remains gated on Indian tax/accounting review and golden-vector evidence. WP07-R008, R010 and R011 remain Open.

### mod_18 — Ration Card Member Add / Name Correction

**Adequate coverage:** separate workflows, jurisdiction selection, source-dated checklists, minimum identity data, no OTP/portal automation, household consent boundaries, offline drafts and explicit user-reported status.

**Remaining gaps to resolve:**
- Build a versioned official-source register for the selected launch jurisdiction (initially West Bengal if that is the chosen pilot), with district/authority coverage, form version, effective date, required documents, fees, submission route, owner and review cadence.
- Model the legal/administrative authority of applicant, household head and representative without inferring consent from household relationship; define safe handling where an adult household member disputes an application.
- Define retention/deletion and backup expiry for household/member data, including a clear policy for shared records when one household member requests deletion.
- Test add-member versus correction separation, stale district rules, duplicate household members, script/name transliteration, unauthorised representative, secret-input rejection and no-API handoff semantics.

**Disposition:** Draft/checklist-only scope is appropriate; public-distribution and legal review plus source evidence remain required. WP07-R017 remains Open.

### mod_29 — Aadhaar / PAN / Voter ID Helper

**Adequate coverage:** no authentication/KYC/database access, no full identity numbers or secrets, no document-image vault, explicit source links, deny-by-default family access, no personal data passed to official links and R4 Critical provisional review gate.

**Remaining gaps to resolve:**
- Define per-task official source register separately for UIDAI, Income Tax Department and Election Commission/CEO sources, including exact task, authority, jurisdiction, URL, checked/effective date, owner, expiry and emergency disable process.
- Specify secret-like input detection as defence-in-depth only; it must not be described as guaranteed detection. Prevent persistence, telemetry, model context and echoing if a user accidentally pastes a full identifier or credential.
- Define representative/guardian scope and age-related safeguards per task; family relationship alone is not authority.
- Test all secret patterns (full/partial identifiers, OTP, PIN, password, biometric/token text), clipboard/paste, voice transcription, OCR, AI prompt injection, logs/crash reports, offline cache and deletion/backup propagation.
- Ensure official-link allowlisting prevents lookalike domains, redirects and unapproved intermediaries; source freshness failure must disable unsafe procedural claims.

**Disposition:** R4 Critical; checklist-only baseline may proceed to specialist design review, but no implementation should begin before security, privacy and legal controls are independently approved. WP07-R017 and WP07-R011 remain Open.

### mod_42 — Government Scheme Discovery Assistant

**Adequate coverage:** possible-relevance rather than eligibility verdict, official-source/effective-date requirements, stale suppression, optional minimised criteria, sensitive-trait inference prohibition, editorial separation, no government API assumption and separate application workflow.

**Remaining gaps to resolve:**
- Establish source ownership and a versioned source register by central/state/district scheme, with exact official source, geographic scope, effective/withdrawal dates, eligibility-rule version, reviewer, review cadence and stale threshold.
- Define structured criteria representation and a review process for translating legal/policy text into machine-readable filters; ambiguous or conflicting criteria must return “insufficient information” and suppress matching.
- Add coverage/bias audits for geographic, language and beneficiary-group gaps without inferring protected traits; provide correction/appeal for missing or inaccurate scheme listings.
- Test superseded schemes, conflicting official pages, district-specific rules, benefit amount changes, sensitive criteria minimisation, translated exclusions and cached offline matching expiry.

**Disposition:** A curated source-linked discovery catalogue may be evaluated only with staffed content governance, transparent coverage and stale suppression. Eligibility adjudication remains excluded. WP07-R019 remains Open where applicable to welfare/scheme content.

## 4. Cross-module actions

1. Complete WP-03 mapping for each module, including Required/Optional/Conditional/Not applicable rationale, owner, data/API/event contracts, consent, offline tier and tests.
2. Assign named product/domain, engineering and relevant specialist reviewers; placeholders are not assignments.
3. Create source registers with owners, effective/checked dates, review cadence, stale suppression and incident disablement.
4. Add executable date, decimal/tax, jurisdiction, source freshness, identity-secret, permissions, offline conflict and deletion tests.
5. Preserve separation between user-prepared drafts/checklists, exported documents, user-reported actions and provider-confirmed outcomes.
6. Keep all release tiers Open pending separate WP-04 decisions.

## 5. Evidence and disposition

The five current specification files were fetched from the repository and reviewed. This report does not verify external law, tax rates, official source currency or execution of any acceptance test. No application code, test suite, provider integration, CI execution, APK or release was created or verified.

**Disposition:** Wave B first-pass semantic review complete. All five specifications remain drafts. Existing remediation findings remain Open; no finding is closed by this review.
