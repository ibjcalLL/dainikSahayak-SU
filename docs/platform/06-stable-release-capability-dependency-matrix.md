# Stable Release Capability and Dependency Matrix

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 02
- Version: 0.1
- Status: Draft; architecture, product, security and domain review pending
- Scope: 20 preliminary Stable Release candidates; 38 shared capabilities
- Decision authority: Unassigned

## 1. Purpose and interpretation

This matrix translates the preliminary Stable Release candidate set into capability-level dependencies, shared foundations, external-provider gates and minimum test evidence. It is intended to support estimation and sequencing.

It does **not** approve any module for Stable Release, assert that a capability is implemented, or make an external provider available. Candidate status remains as recorded in the evaluation matrix.

### Dependency labels

- **Required:** capability is needed for the bounded workflow described here.
- **Conditional:** required only if the optional feature is included; keep that feature disabled until its gate is passed.
- **Optional:** useful enhancement; not required for the initial bounded workflow.
- **Platform-wide NFR:** shared quality/control requirement that applies to all shipped modules but is not necessarily a direct feature dependency.

Capability IDs refer to the exact names in `docs/platform/01-shared-platform-capability-register.md`.

## 2. Platform-wide foundations

These foundations must be delivered and evidenced for any public Stable release, irrespective of which candidate modules are selected.

| Foundation | Capability / control mapping | Minimum evidence |
|---|---|---|
| Language and accessible experience | 02, 16 | Locale fallback, supported-script rendering, keyboard/screen-reader checks, text scaling, contrast and accessible error states. |
| Offline and low-bandwidth behaviour | 03, 34 | Per-action offline manifest, durable local writes, visible sync state, retry/idempotency, stale-data disclosure and low-bandwidth tests. |
| Secure local data and lifecycle | 10, 17 | Account isolation, encryption/key lifecycle, consent, retention, export/deletion, revocation and backup-expiry tests. |
| Modular boundaries and contracts | 18 | Module manifests, schema ownership, versioned APIs/events, dependency checks and no cross-module database writes. |
| Backup and recovery | 36 | Encrypted backup, restore validation, recovery/key procedures, deletion propagation and documented recovery objectives. |
| Service quality monitoring | 37 | Privacy-safe metrics, health checks, alert routing, trace redaction, incident process and SLO ownership. |
| Identity, authentication and authorisation | Foundational architecture/security controls; capability register cross-cutting | Registration/login, recovery, session controls, least privilege, re-authentication for sensitive actions and audit. |
| Operational support and release controls | 31, 32, 38 plus delivery/security controls | User feedback/support intake, audited privileged access, incident escalation, reproducible signed artifacts and rollback evidence. |

Capabilities 34, 36 and 37 are treated as platform-wide non-functional requirements for production readiness. This matrix does not imply every module independently implements them.

## 3. Candidate module dependency matrix

| Module | Candidate status | Required capability IDs | Conditional / optional capability IDs | Minimum workflow boundary |
|---|---|---|---|---|
| mod_10 — Loan EMI & Total Interest Calculator | Early | 02, 03, 10, 17, 18 | 05 conditional for PDF export; 13 optional catalogue discovery; 19 optional dashboard widget | Local deterministic estimates with disclosed formula, compounding/payment assumptions and editable scenarios. No lender connection or recommendation. |
| mod_11 — Post Office RD / SIP Savings Estimator | Conditional | 02, 03, 10, 17, 18 | 05 conditional report export; 13 optional catalogue discovery | Clearly labelled illustrative calculations. No live product rate claim unless a separately approved, timestamped source is added. |
| mod_12 — GST Tax & Shop Profit Margin Calculator | Conditional | 02, 03, 10, 17, 18 | 05 conditional PDF/export; 13 optional catalogue discovery; 04 optional explanatory help with source limits | User-entered assumptions and versioned formulas. No filing, tax advice or guarantee of compliance. |
| mod_37 — Family Budget & Expense Manager | Conditional | 02, 03, 08, 10, 17, 18 | 09 conditional reminders; 33 conditional statement/data import-export; 35 optional explainable anomaly signals; 19 optional dashboard | Private-by-default household ledger. Sharing requires explicit scoped grants, revocation and audit. No bank feed or payment execution. |
| mod_39 — Grocery & Household Shopping Manager | Early | 02, 03, 10, 16, 17, 18 | 08 conditional shared household lists; 09 conditional reminders; 19 optional dashboard; 27 conditional remote delivery; 33 optional list import/export | Local lists, quantities and completion state. Shared edits require explicit membership and conflict handling. No grocery marketplace dependency. |
| mod_40 — Family Calendar & Reminder Centre | Early | 02, 03, 09, 10, 16, 17, 18 | 08 conditional family calendars; 19 optional dashboard; 27 conditional remote delivery; 28 excluded unless separately designed and reviewed | User-created events and reminders, timezone-safe recurrence and local notifications. No emergency alert promise. |
| mod_41 — All-in-One Bill Reminder | Early | 02, 03, 09, 10, 16, 17, 18 | 19 optional dashboard; 27 conditional remote delivery; 33 optional export | User-entered bill amount/date and reminder schedule only. No bill payment, account access or payment-success claim. |
| mod_43 — Document Expiry & Renewal Reminder | Early | 02, 03, 09, 10, 16, 17, 18 | 06 conditional OCR-assisted date extraction; 22/25 excluded unless separately approved verification or DigiLocker scope; 27 conditional remote delivery; 33 optional export | User confirms document type and expiry date. OCR suggestions never auto-commit; reminders do not imply authenticity or renewal submission. |
| mod_48 — Student Study Assistant | Conditional | 02, 03, 04, 10, 16, 17, 18 | 05 conditional study-note export; 13 optional content discovery; 19 optional dashboard; 30 optional non-consequential learning suggestions | Bounded study support with source/uncertainty disclosure, age-appropriate safeguards and no unsupported exam guarantees. |
| mod_50 — Translation & Letter Assistant | Conditional | 02, 03, 04, 05, 10, 16, 17, 18 | 07 optional speech input/output; 33 optional import/export | User-reviewed translation and drafting. Preserve the distinction between translation, transliteration and transcription; no automatic official submission. |
| mod_51 — OCR Document Reader | Conditional | 02, 03, 06, 10, 16, 17, 18 | 05 conditional searchable/exportable output; 33 conditional import/export; 04 optional explanation | User-selected file/capture, validated processing, confidence and field provenance, user correction, explicit retention and deletion. No automatic extraction into authoritative records. |
| mod_52 — Voice Typing & Dictation | Conditional | 01, 02, 03, 07, 10, 16, 17, 18 | 04 optional language/help assistance; 05 conditional document output | User-initiated microphone permission, visible recording state, transcript correction and documented audio/transcript retention. Cloud speech remains provider-gated. |
| mod_54 — Phone & Internet Troubleshooter | Early | 02, 03, 04, 10, 16, 17, 18 | 13 optional help discovery; 32 optional support escalation; 01/07 optional voice accessibility | Safe, reversible, user-performed diagnostic steps. No remote device control, credential collection or destructive settings changes. |
| mod_62 — Family Emergency Contact Manager | Conditional | 02, 03, 08, 09, 10, 16, 17, 18 | 27 conditional remote delivery; 28 conditional emergency-alert workflow after safety review; 32 optional support | Contact storage and explicit sharing. Any alert feature must disclose delivery limits, confirm trigger/recipients and include abuse safeguards; no guarantee of emergency response. |
| mod_66 — Family Task & Responsibility Manager | Early | 02, 03, 08, 09, 10, 16, 17, 18 | 19 optional dashboard; 27 conditional remote delivery; 30 optional non-consequential task suggestions | Explicit invitations, roles and task visibility. Relationship or family membership alone grants no access. |
| mod_68 — Personal Goal & Habit Tracker | Early | 02, 03, 10, 16, 17, 18 | 09 conditional reminders; 19 optional dashboard; 30 optional non-consequential suggestions | Private personal entries, user-controlled reminders and export/deletion. Avoid health or outcome guarantees. |
| mod_69 — Birthday, Anniversary & Occasion Manager | Early | 02, 03, 09, 10, 16, 17, 18 | 08 conditional shared occasions; 19 optional dashboard; 27 conditional remote delivery; 33 optional contact/date import | User-entered dates by default. Contact import requires explicit OS permission and preview; sharing is scoped and revocable. |
| mod_97 — Email & Message Drafting Assistant | Conditional | 02, 03, 04, 05, 10, 16, 17, 18 | 07 optional dictation; 27 only for separately approved connected-account sending/notification; 33 optional import/export | Draft-only baseline. Sending requires a separately approved connector, least-privilege scope, exact recipient/content preview and explicit confirmation. |
| mod_99 — QR Code & Barcode Utility | Early | 02, 03, 10, 16, 17, 18 | 05 conditional image/document export; 06 conditional scan pipeline; 33 optional export | Generate/read supported codes locally where feasible. Show decoded URL/text before action; never auto-open links or treat a QR payload as trusted. |
| mod_101 — Digital File Converter & Compressor | Conditional | 02, 03, 05, 10, 16, 17, 18 | 06 conditional OCR for supported workflows; 33 required for managed import/export jobs; 34 required for transfer optimisation | Strict format allowlist, file-size/resource limits, safe parser isolation, output integrity checks and temporary-file cleanup. |

## 4. Capability delivery sequencing

| Sequence | Capability IDs | Delivery objective | Blocks |
|---|---|---|---|
| S0 — Platform security baseline | Identity/auth, 10, 17, 18, 37 | Account isolation, permission, audit, secure storage, privacy lifecycle, contract boundaries and telemetry | Every public module |
| S1 — Client and offline baseline | 02, 03, 16, 34 | Localisation, accessible shell, action-level offline rules, sync and low-bandwidth behaviour | All candidate modules |
| S2 — Common local workflows | 09, 19, 31, 32 | Reminder scheduler, basic dashboard summaries, feedback and support intake | Reminder and support-enabled candidates |
| S3 — Specialised workflow services | 05, 06, 07, 33 | Document rendering, OCR, speech and safe data import/export | Only candidates selecting these functions |
| S4 — Production resilience | 36, 37, 38 | Restore drills, service monitoring, operational admin and incident controls | Public Stable release |
| S5 — External/high-risk adapters | 11, 22–28, 35 | Provider eligibility, legal/privacy review, security, sandbox and reconciliation | Excluded from baseline unless individually approved |

This sequence is logical, not a calendar schedule. Parallel work is possible only where interfaces and security gates are clear.

## 5. External provider and high-risk dependency rules

- No candidate requires a third-party provider for its minimum bounded local workflow as defined here.
- Cloud AI, speech, OCR, push/SMS/email delivery, external rates, government portals, DigiLocker, eSign and payment adapters must be separately assessed and may not be assumed available.
- Capabilities 11 and 26 remain distinct payment policy/experience and technical UPI adapter responsibilities.
- Capabilities 09 and 27 remain distinct reminder scheduling and remote channel delivery responsibilities.
- Capabilities 22–25 are evidence/official integration adapters, not a blanket authenticity or government access claim.
- Never store bank credentials, OTPs or UPI PINs in these candidate workflows.
- Any provider-dependent function must have explicit consent, source/provenance, failure state, retry/reconciliation and manual fallback where appropriate.

## 6. Minimum evidence by candidate before release consideration

Every candidate must have:
1. Approved detailed module specification, named product/domain owner and engineering owner.
2. Module-specific data inventory, classification, permission scopes, consent, retention and deletion behaviour.
3. Direct capability dependencies and API/event contracts with version and ownership.
4. Action-level offline classification, sync conflict rules and recovery tests.
5. Accessibility and supported-language test evidence for its actual user journeys.
6. Threat/risk review proportionate to its data and consequences.
7. Unit, integration, end-to-end, regression and negative/abuse tests.
8. Performance/resource limits and failure-state UX.
9. Support, monitoring, incident and recovery runbooks.
10. Release decision with included scope, exclusions, approver, date and rationale.

## 7. Open decisions

- Which candidates form the first coherent Stable product slice?
- Is Stable 1.0 Android-only initially, or Android plus web? This requires a product and operational decision.
- Which locales receive full launch QA versus staged availability?
- What is the minimum supported offline behaviour per chosen workflow?
- Which document, speech and AI features can run locally, and which need approved providers?
- What are the accountable owners, estimates, capacity and support coverage?
- What RPO/RTO and service-level objectives are achievable for the selected scope?

## 8. Disposition

This matrix is a draft dependency and estimation aid. It does not approve a Stable Release module, capability implementation, external provider, platform choice or release date. Preserve all 102 module IDs and all 38 capability IDs. Final scope remains open pending explicit review and approval.
