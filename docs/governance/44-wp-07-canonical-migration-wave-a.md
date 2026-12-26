# WP-07 — Canonical Specification Migration, Wave A

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-07 — Consolidated remediation and architecture readiness
- Batch: 03 — Canonical specification migration, Wave A
- Date: 2026-12-26
- Status: Structural migration committed; semantic and specialist approvals pending
- Source audit: `docs/governance/43-wp-07-structural-audit-batch-02.md`

## 1. Scope

Migrated four high-risk module specifications from compact/legacy numbered structures to the canonical 17-section template:

| Module | Exact catalogue name | Previous structure | New structure | Risk |
|---|---|---:|---:|---|
| mod_55 | Crop Disease Identification Assistant | 11 sections | 17 sections | R4 Critical (provisional) |
| mod_83 | Health Record & Medical Report Vault | 11 sections | 17 sections | R4 Critical (provisional) |
| mod_92 | Government Application Status Tracker | 11 sections | 17 sections | R3 High (provisional) |
| mod_100 | Password & Digital Account Safety Manager | 14 sections | 17 sections | R4 Critical (provisional) |

## 2. Migration approach

Preserved module purpose, existing requirements and safety boundaries while reorganising content into the template. Added module-specific requirements and acceptance tests where necessary; avoided generic filler. Each migrated file now contains document control, numbered sections 1–17, Definition of Ready and Definition of Done checklists.

### mod_55 — Crop Disease Identification Assistant

- Retained cautious educational identification, abstention when evidence is insufficient and no unsupported pesticide dosage.
- Added crop/region validation, image consent and deletion, source/model provenance, offline capture versus online assessment states, expert referral and threat controls.
- Added test cases for unsupported crop/region, declined image upload, ambiguous symptoms, duplicate sync, deletion and localisation/accessibility.
- Required specialist review: agronomist/plant pathologist plus security/privacy and QA.

### mod_83 — Health Record & Medical Report Vault

- Retained document-management-only scope; no diagnosis or treatment advice.
- Expanded object-level permissions, named-recipient grants, expiry/revocation, child/guardian caveat, encryption/key management, backup expiry, malware scanning and deletion semantics.
- Added explicit offline-cache restrictions and fail-closed key-management behaviour.
- Added cross-account, grant expiry, malicious file, deletion and AI-access negative tests.
- Mandatory independent threat model, cryptographic design review and penetration testing remain open gates.

### mod_92 — Government Application Status Tracker

- Retained distinction between user-entered and provider-confirmed status.
- Explicitly prohibited portal scraping, automated login, OTP/credential capture and unsupported claims of agency progress.
- Added source provenance, stale status, consent-bound provider refresh, offline manual tracking and status correction history.
- Added tests for no-authorised-provider behaviour, stale results, duplicate sync and consent revocation.
- Government/legal and provider eligibility review remain open.

### mod_100 — Password & Digital Account Safety Manager

- Kept the approved conservative baseline: Digital Account Safety Assistant, not a password vault.
- Explicitly prohibited storage/sync/autofill of passwords, passkeys, OTPs, recovery codes, private keys and authentication tokens.
- Added secret-like input rejection/redaction expectations, safe incident guidance, provider source freshness and family-sharing boundaries.
- Added tests for non-persistence of secrets, user-reported checklist completion and AI Mitra refusal to log in.
- Any future credential vault requires a separate threat model, cryptographic architecture, independent security review, penetration test and explicit product approval.

## 3. Files changed

- `docs/modules/specifications/mod_55-crop-disease-identification-assistant.md`
- `docs/modules/specifications/mod_83-health-record-medical-report-vault.md`
- `docs/modules/specifications/mod_92-government-application-status-tracker.md`
- `docs/modules/specifications/mod_100-password-digital-account-safety-manager.md`

## 4. Verification

The four changed files were fetched from the main branch after commit. The migration content was authored against the current canonical template and includes all 17 numbered sections. A separate repository-wide re-audit is still required to mechanically verify all files and document-control metadata after the complete migration wave.

## 5. Outstanding work

- [ ] Assign domain, security/privacy, legal and accessibility reviewers.
- [ ] Complete semantic review and section-specific evidence.
- [ ] Confirm all 38 shared-capability mappings for these modules.
- [ ] Approve data/API contracts, retention, provider and operational controls.
- [ ] Run specialist threat/domain review and attach evidence.
- [ ] Re-run automated structural and metadata checks after all 17 non-canonical files are migrated.
- [ ] Record independent acceptance before closing related WP07 remediation items.

**Disposition:** Four structural migrations are committed. All four specifications remain Draft; none is approved for implementation or release. Structural migration does not close the associated critical/high findings until required evidence and independent review are accepted.
