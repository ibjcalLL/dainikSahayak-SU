# WP-07 — Consolidated Remediation Register and Architecture Readiness Baseline

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-07 — Consolidated remediation and architecture readiness
- Source baseline: WP-06 Batches 01–08 (2026-12-26)
- Status: Register established; remediation not yet evidenced as complete
- Scope: 102 module specifications, 38 shared platform capabilities, architecture and governance artefacts

## 1. Purpose and status semantics

This register consolidates findings from all eight WP-06 reports into one traceable remediation backlog. It is the working source for prioritisation, ownership, evidence and closure decisions.

The source reports contain overlapping finding labels: Batch 06 uses F-41–F-56, Batch 07 reuses F-29–F-41, and Batch 08 reuses F-42–F-53. To avoid ambiguous references, this register assigns stable unique IDs WP07-R001–WP07-R081. Each row preserves its original source report and source finding label.

**Status meanings:** Open = not yet remediated/evidenced; In progress = work is underway with an owner; Ready for review = evidence is attached and awaiting independent review; Closed = reviewer accepted evidence; Accepted risk = an explicitly authorised, time-bounded exception. No item is considered closed merely because it appears in this register or a specification.

Severity is inherited from the source WP-06 finding. Priority is a proposed sequencing aid, not a final risk acceptance or release decision. Critical items block the affected module's specification approval and implementation until remediated and independently reviewed, unless an authorised governance decision records a justified exception.

## 2. Consolidated remediation register

| New ID | Source finding | Severity | Affected scope | Required remediation / evidence | Initial status |
|---|---|---|---|---|---|
| WP07-R001 | Batch 01 F-01 | High | mod_01, mod_07, mod_18, mod_29, mod_42, mod_83, mod_92 and other legacy drafts as confirmed | Canonical migration and post-commit structure checks are complete for the 17 identified files; retain structural evidence and complete the separate semantic, specialist and acceptance-evidence reviews without treating heading conformance as approval. | Open |
| WP07-R002 | Batch 01 F-02 | High | mod_100 and any compact drafts identified by inventory | Canonical structure is complete across all 102 files; substantively validate roles/permissions, observability, offline action states, user-facing Digital Account Safety Assistant scope and release readiness. | Open |
| WP07-R003 | Batch 01 F-03 | Medium | Tracker mod_12–mod_17, mod_19–mod_20 | Preserve the correction to risk cells; add a structural validation preventing capability text from shifting into risk fields. | Open |
| WP07-R004 | Batch 01 F-04 | Medium | Module specification tracker | Clarify status-summary terminology so WP-03 capability mapping and WP-05 specification drafting are never conflated. | Open |
| WP07-R005 | Batch 01 F-05 | High | All 102 modules × 38 capabilities | Complete module-by-module Required/Optional/Conditional/Not applicable mapping, with rationale, owner, data, API/event, consent, offline and test evidence. Proposed classifications for mod_01–mod_30 are recorded in platform Batches 01–03; review/approval and mod_31–mod_102 remain open. | Open |
| WP07-R006 | Batch 01 F-06 | High | All governance, tracker and release artefacts | Keep planning approval, specification approval, implementation, testing and release as separate states; add automated/document checks where feasible. | Open |
| WP07-R007 | Batch 01 F-07 | Critical | Banking/KYC, health, family vault, legal, marketplace and other high-impact domains | Assign named domain, security/privacy, legal/compliance and accessibility reviewers; record signed review evidence before approval. | Open |
| WP07-R008 | Batch 02 F-08 | High | mod_01, mod_07 | Canonical migration is structurally complete; substantively verify configurable leave calendars/date-count rules, guardian authority, tax-mode separation, offline invoice numbering, immutable corrections, roles, observability and release gates. Add date-boundary and privacy tests. | Open |
| WP07-R009 | Batch 02 F-09 | Medium | mod_02–mod_06, mod_08–mod_15 | Verify exact catalogue-name metadata is retained and validated against canonical catalogue. | Open |
| WP07-R010 | Batch 02 F-10 | High | mod_07, mod_10–mod_15 | Add independently checked synthetic golden vectors for decimal precision, line/invoice discounts, inclusive/exclusive prices, split tax, rounding stages, mixed rates, returns/credit notes, exemptions, boundary and negative cases; version every ruleset and calculation. | Open |
| WP07-R011 | Batch 02 F-11 | Critical | mod_02–mod_05, mod_07–mod_15 | Obtain named specialist reviews for banking/KYC, legal/police drafting, tax/payroll, savings/investment illustrations, gold valuation and agronomy; for mod_07 validate Indian GST ruleset provenance/effective dates, document-type boundaries and golden vectors; attach decisions and scope. | Open |
| WP07-R012 | Batch 03 F-12 | Critical | KCC application draft module | Keep KCC strictly as user-reviewed application preparation; prohibit credit decisioning, eligibility guarantees and unsupported lender integration. Add boundary tests. | Open |
| WP07-R013 | Batch 03 F-13 | High | Utility complaint module | Restrict to complaint/checklist support; prohibit hazardous electrical troubleshooting and unsafe repair steps. Add emergency routing tests. | Open |
| WP07-R014 | Batch 03 F-14 | Critical | Late civil registration module | Validate event date, jurisdiction, authority, current rules and required evidence; add dated source register and specialist review. | Open |
| WP07-R015 | Batch 03 F-15 | High | Identity, affidavit and land-record modules | Define non-authoritative drafting boundaries, record provenance, official verification boundaries and jurisdiction-specific review. | Open |
| WP07-R016 | Batch 03 F-16 | High | Personal, education, health and financial dispute modules | Add purpose limitation, record-level permissions, minimisation, retention/deletion and audit controls with role-based tests. | Open |
| WP07-R017 | Batch 03 F-17 | Medium | mod_18, mod_29 and other legacy drafts | Canonical migration is structurally complete; substantively verify distinct ration-card workflows, jurisdiction/source freshness, household authority, identity-secret non-persistence, official-link allowlisting, retention/deletion and offline safeguards. Preserve the separate Critical identity/security gate for mod_29. | Open |
| WP07-R018 | Batch 03 F-18 | High | Domain-specific calculation and decision-support modules | Add reviewed test vectors, source evidence, formula/rule versions, boundary and failure cases. | Open |
| WP07-R019 | Batch 04 F-19 | Critical | Welfare and scholarship modules, including mod_42 scheme discovery | Maintain central/state/district source ownership, effective/withdrawal dates, rule versions and stale thresholds; ambiguous/conflicting criteria return insufficient information; audit geographic/language coverage; never adjudicate eligibility or guarantee benefits. | Open |
| WP07-R020 | Batch 04 F-20 | High | Vehicle transfer and Udyam preparation modules | Make clear that assistance/drafts do not change official records, complete transfer or confer registration. | Open |
| WP07-R021 | Batch 04 F-21 | High | LPG and water connection modules | Add emergency boundaries and official provider routes; suspected gas leak must never trigger DIY repair guidance. | Open |
| WP07-R022 | Batch 04 F-22 | Critical | Income and scholarship certificate modules | Require truthful user inputs, provenance, correction controls and safeguards for minors/guardian authority. | Open |
| WP07-R023 | Batch 04 F-23 | Critical | Medicine reminder module | Keep reminders non-clinical; do not recommend dosage or claim medication adherence without reliable user confirmation. | Open |
| WP07-R024 | Batch 04 F-24 | High | Family budget and shopping modules | Implement granular sharing, record ownership, conflict resolution and sensitive financial-data access tests. | Open |
| WP07-R025 | Batch 04 F-25 | High | Reminder and notification workflows | Distinguish scheduled, attempted, delivered and acknowledged states; expose provider receipts and failure/unknown states. | Open |
| WP07-R026 | Batch 04 F-26 | High | Public grievance and complaint modules | Require factual drafts, privacy minimisation, evidence provenance and anti-retaliation safeguards. | Open |
| WP07-R027 | Batch 04 F-27 | High | Senior citizen assistance module | Preserve autonomy, user-controlled delegation, revocation and anti-coercion safeguards. | Open |
| WP07-R028 | Batch 04 F-28 | Medium | mod_42 and other legacy/underspecified drafts | Complete template equivalence and module-specific acceptance evidence. | Open |
| WP07-R029 | Batch 05 F-29 | High | Job and application listings | Verify source legitimacy, disclose dates and terms, and add anti-fee-fraud reporting and warning controls. | Open |
| WP07-R030 | Batch 05 F-30 | High | Student learning and exam reminder modules | Add guardian/learner permissions, child-data minimisation and exam integrity controls. | Open |
| WP07-R031 | Batch 05 F-31 | High | Translation and OCR modules | Preserve original source, OCR/translation provenance, confidence/uncertainty and human correction workflow. | Open |
| WP07-R032 | Batch 05 F-32 | Critical | Voice capture / speech features | Require visible capture state, purpose-specific consent, bounded retention, secure processing and deletion tests. | Open |
| WP07-R033 | Batch 05 F-33 | High | Digital safety guidance | Avoid false security guarantees; explain limitations, source freshness and incident escalation. | Open |
| WP07-R034 | Batch 05 F-34 | Medium | Phone troubleshooting | Limit to reversible, non-destructive steps; require confirmation and safe stop/rollback guidance. | Open |
| WP07-R035 | Batch 05 F-35 | Critical | mod_55 Crop Disease Identification Assistant | Require validated model coverage and abstention thresholds by crop/region/stage/season; expert-labelled evaluation, false-negative harm analysis, image/EXIF lifecycle, adversarial field tests and independent plant-pathologist approval; no unreviewed chemical advice. | Open |
| WP07-R036 | Batch 05 F-36 | High | Weather and alert modules | Show source, issue time, validity and freshness; do not represent forecasts as guaranteed or official emergency warnings. | Open |
| WP07-R037 | Batch 05 F-37 | High | Agricultural input comparison | Distinguish listing/price from verified authenticity, product safety and agronomic suitability. | Open |
| WP07-R038 | Batch 05 F-38 | High | Equipment rental and livestock records | Add counterparty verification, clear rental terms, dispute evidence, animal-welfare and biosecurity safeguards. | Open |
| WP07-R039 | Batch 05 F-39 | Critical | Farmer marketplace | Establish seller verification, moderation, fraud reporting, disputes, transaction-state integrity and buyer/seller privacy before launch. | Open |
| WP07-R040 | Batch 05 F-40 | Medium | Reused specification language | Tailor reusable content to each module and attach module-specific acceptance evidence. | Open |
| WP07-R041 | Batch 06 F-41 | High | Fisheries and poultry management | Require species-specific welfare, husbandry and biosecurity review; distinguish informational guidance from veterinary advice. | Open |
| WP07-R042 | Batch 06 F-42 | Critical | Emergency contacts and alerts | Make clear that alerts do not dispatch emergency services or guarantee response; consent, delivery state, escalation and abuse controls required. | Open |
| WP07-R043 | Batch 06 F-43 | Critical | Family Document Vault (mod_63) | Implement defence-in-depth encryption, least privilege, per-document grants, recovery, audit, revocation and deletion propagation; independent security review. | Open |
| WP07-R044 | Batch 06 F-44 | High | Household maintenance | Route hazardous electrical, gas, structural and machinery repairs to qualified providers; prohibit dangerous DIY instructions. | Open |
| WP07-R045 | Batch 06 F-45 | Medium | Home inventory | Label records as user-maintained inventory, not proof of ownership, authenticity or insured value. | Open |
| WP07-R046 | Batch 06 F-46 | High | Family task allocation | Preserve autonomy, child safeguards, consent, dispute/correction and non-coercive delegation. | Open |
| WP07-R047 | Batch 06 F-47 | High | Travel planning | Separate estimates from live availability, prices, bookings and provider-confirmed operational facts. | Open |
| WP07-R048 | Batch 06 F-48 | Medium | Goal and habit tracking | Keep non-clinical and non-coercive; make goals optional and user-controlled. | Open |
| WP07-R049 | Batch 06 F-49 | Medium | Occasion reminders | Use consent-based, culturally respectful defaults and allow opt-out/correction. | Open |
| WP07-R050 | Batch 06 F-50 | Critical | Loan and debt tracking | Independently verify arithmetic and test anti-coercion, correction, privacy and no-lender-decision boundaries. | Open |
| WP07-R051 | Batch 06 F-51 | Critical | Bank Transaction & Account Book (mod_71) | Keep manual/imported records separate from bank-confirmed facts; prohibit credentials, OTP capture and unapproved transaction execution. | Open |
| WP07-R052 | Batch 06 F-52 | Critical | Personal tax records | Require jurisdiction/tax-year-specific rules, source versioning and qualified tax review; avoid compliance guarantees. | Open |
| WP07-R053 | Batch 06 F-53 | High | Small-business stock | Add auditable stock movements, unit conversion integrity, valuation assumptions and correction history. | Open |
| WP07-R054 | Batch 06 F-54 | High | Supplier/vendor records | Distinguish quotation, purchase order, dispatch, delivery, invoice and payment states. | Open |
| WP07-R055 | Batch 06 F-55 | Critical | CRM | Implement lawful purpose, consent lifecycle, access controls, retention/deletion, opt-out and anti-spam protections. | Open |
| WP07-R056 | Batch 06 F-56 | Medium | Reused specification boilerplate | Tailor controls and acceptance criteria to each domain; avoid generic statements as evidence. | Open |
| WP07-R057 | Batch 07 F-29 | High | mod_76 Business Sales & Performance Dashboard | Define gross/net, tax/refund, discount, cancellation, margin and currency semantics; label provenance/freshness; prevent covert staff surveillance. | Open |
| WP07-R058 | Batch 07 F-30 | High | mod_77–mod_78 learning/exam modules | Verify syllabus/notices, content licences and dates; do not reproduce restricted content or present generated questions as official. | Open |
| WP07-R059 | Batch 07 F-31 | High | mod_79–mod_80 interview/career modules | Add explainability, non-discrimination, recording consent/retention and no job/earnings guarantees. | Open |
| WP07-R060 | Batch 07 F-32 | Critical | mod_81 Student Attendance & Academic Record Manager | Verify institutional/guardian authority; minimise child data; enforce record-level access, correction audit and retention; prohibit public ranking/profiling. | Open |
| WP07-R061 | Batch 07 F-33 | Critical | mod_82 Doctor Appointment & Visit Manager | Distinguish requested/pending/confirmed/cancelled/failed/unknown; provider evidence for booking confirmation; emergency symptom routing; no diagnosis. | Open |
| WP07-R062 | Batch 07 F-34 | Critical | mod_83 Health Record & Medical Report Vault | Complete accepted cryptographic/key-recovery design, recipient authentication, device-loss/offline-cache protection, deletion across derivatives/backups/replicas, recovery objectives, cross-tenant/grant-race tests, penetration testing and health-data legal/residency review; non-diagnostic only. | Open |
| WP07-R063 | Batch 07 F-35 | Critical | mod_84 Family Health & Vaccination Tracker | Show jurisdiction, source/version/date and eligibility assumptions; clinician referral for uncertain/catch-up questions; child permissions. | Open |
| WP07-R064 | Batch 07 F-36 | Critical | mod_85 Health Insurance & Claim Assistant | Preserve original evidence and policy context; distinguish user/OCR/insurer status; never promise coverage or claim submission. | Open |
| WP07-R065 | Batch 07 F-37 | High | mod_86 Fitness, Water & Wellness Tracker | Avoid universal hydration/exercise prescriptions; adapt to user constraints; no shaming/streak coercion; device estimates labelled. | Open |
| WP07-R066 | Batch 07 F-38 | High | mod_87 Farm Land & Crop Planning Manager | Require region/season/soil/crop-stage provenance; separate observations, estimates and advice; no unsupported pesticide/fertiliser dosage or yield guarantees. | Open |
| WP07-R067 | Batch 07 F-39 | High | mod_88 Irrigation & Water Management Assistant | Label units, assumptions, sensor timestamps/freshness; stale sensors not live; prohibit hazardous electrical/pump/well repair instructions. | Open |
| WP07-R068 | Batch 07 F-40 | High | mod_89 Farm Labour & Work Management | Provide worker-visible records and attributable corrections; distinguish agreed/accrued/paid/confirmed; require labour-law review and prohibit hidden surveillance. | Open |
| WP07-R069 | Batch 07 F-41 | Critical | mod_90 Agricultural Insurance Claim Assistant | Preserve original evidence/metadata; separate observations from verified assessment; cite current deadlines and scheme/policy; no acceptance/outcome guarantee. | Open |
| WP07-R070 | Batch 08 F-42 | High | mod_91 Farmer Cooperative & Group Manager | Define jurisdiction/configurable governance (appointments, quorum, voting, resolutions and appeals); ledger units, valuation, reconciliation and period close/reopen; member exit/retention rights; test admin self-approval, collusion, exports and offline financial conflicts. | Open |
| WP07-R071 | Batch 08 F-43 | Critical | mod_92 Government Application Status Tracker | For each agency adapter require written eligibility/terms, authentication model, consent, sandbox, status semantics, timestamps, rate limits, replay/idempotency controls and incident contact; prevent reference enumeration/cross-applicant lookup; manual tracker remains separate. | Open |
| WP07-R072 | Batch 08 F-44 | High | mod_93 RTI Application Drafting Assistant | Maintain versioned Central/State/UT source register for authority/PIO, fees, language, deadlines, exemptions, transfer and appeals with effective/checked dates, owner, cadence and stale suppression; test wrong authority and outdated procedure; no outcome/submission guarantee. | Open |
| WP07-R073 | Batch 08 F-45 | High | mod_94 Consumer Rights & Complaint Assistant | Maintain jurisdiction-specific official channel/procedure register including eligibility, limitation periods, fees and escalation; preserve original evidence and OCR provenance; test disputed dates, partial refunds, phishing channels and defamatory requests; no liability or compensation guarantee. | Open |
| WP07-R074 | Batch 08 F-46 | Critical | mod_95 Legal Notice & Reply Draft Assistant | Require qualified legal review, jurisdiction/date, verified sources, no invented law/facts/deadlines/citations, user review and counsel referral. | Open |
| WP07-R075 | Batch 08 F-47 | High | mod_96 Public Service Directory | Define source trust tiers, category-specific freshness thresholds, named re-verification owners, automatic expiry/suppression and takedown/restore SLAs; stricter checks for emergency/health contacts; test stale caches, spoofed listings, location leakage and moderation abuse. | Open |
| WP07-R076 | Batch 08 F-48 | High | mod_97 Email & Message Drafting Assistant | Define local/draft-create/send permission profiles with inbox access disabled by default; validate sender/recipient/CC/BCC, attachment scanning, retry idempotency and token revocation; add high-salience confirmation and tests for quoted-content prompt injection, wrong recipient, duplicate send and meaning-changing translation. | Open |
| WP07-R077 | Batch 08 F-49 | High | mod_98 Image & Document Editing Studio | Verify final-export redaction across OCR/text, pixels, PDF layers, annotations, attachments, thumbnails, metadata and incremental-save remnants; warn when edits invalidate signatures/forms/accessibility/provenance; test parser isolation, crash recovery and residual redaction. | Open |
| WP07-R078 | Batch 08 F-50 | High | mod_99 QR Code & Barcode Utility | Enforce URI scheme allowlists and inert handling of unknown schemes; safely display redirects, shortened URLs, confusable domains, embedded credentials and deep links; distinguish decode/syntax/reputation/merchant verification; test hostile payloads, payment-looking codes and permission revocation. | Open |
| WP07-R079 | Batch 08 F-51 | Critical | mod_100 Password & Digital Account Safety Manager | Keep user-facing label Digital Account Safety Assistant and baseline non-secret; test text/voice/OCR/clipboard/attachment/telemetry/backup/AI secret leakage; maintain verified security-source freshness; any vault requires new threat model, cryptographic design, penetration test and explicit owner approval. | Open |
| WP07-R080 | Batch 08 F-52 | High | mod_101 Digital File Converter & Compressor | Set per-format/platform size, time, memory, pixel/page and archive expansion limits; define sandbox isolation, no network egress, path traversal/Zip Slip and symlink controls, inert macros/scripts and nested-archive policy; add fuzzing, malformed-file, disk-full, partial-batch and output-integrity tests plus SBOM/patch SLAs. | Open |
| WP07-R081 | Batch 08 F-53 | Critical | mod_102 Village-Specific Products & Artisan Marketplace | Enforce domestic-first staged rollout; verify sellers; moderate listings; protect privacy; separate order/payment/dispatch/delivery/refund states; gate international compliance. | Open |

## 3. Immediate priority sequence

### P0 — Critical safety, privacy and trust gates

Start with critical findings WP07-R007, R011–R014, R019, R022–R023, R032, R035, R039, R042–R043, R050–R052, R055, R060–R064, R069, R071, R074 and R079–R081. These span specialist approval, child/health/financial data, emergency claims, voice capture, agricultural safety, vault security, legal/government status and marketplace/account safety.

A critical finding blocks approval or implementation of the affected module until evidence is accepted. Cross-cutting platform work may proceed only where it does not depend on unresolved unsafe module behaviour.

### P1 — High-risk correctness and operational controls

Address all High findings next, prioritising source freshness, external provider state truthfulness, role/permission design, calculation correctness, evidence integrity, worker/member rights, file parsing and fraud prevention.

### P2 — Structural and usability quality

Complete Medium findings, including tracker integrity, status wording, reversible troubleshooting, home inventory disclaimers, non-coercive habit/occasion experiences and reusable specification tailoring.

## 4. Specification template conformance inventory

The baseline audit fetched all 102 specification files and identified 85 canonical 17-section files, eight legacy 11-section files and nine compact 14-section files. WP-07 migration Waves A, B and C have now migrated the 17 exceptions. The post-migration repository inventory contains 102 specification files; all 17 migrated files were fetched after commit and individually verified to contain exactly 17 sequential numbered headings (1–17). The original 85 were verified as canonical in the baseline audit. Combined repository evidence therefore reconciles all 102 specifications to the canonical numbered-section structure.

| Structural class | Modules | Count | Current disposition |
|---|---|---:|---|
| Originally legacy 11-section | mod_01, mod_07, mod_18, mod_29, mod_42, mod_55, mod_83, mod_92 | 8 | Migrated in Waves A/B; post-commit 17-section verification recorded |
| Originally compact 14-section | mod_91, mod_93, mod_94, mod_96, mod_97, mod_98, mod_99, mod_100, mod_101 | 9 | Migrated in Waves A/C; post-commit 17-section verification recorded |
| Originally canonical 17-section | Remaining 85 modules | 85 | Baseline structural audit passed; semantic completeness and specialist review remain pending |
| **Current canonical numbered structure** | **mod_01–mod_102** | **102** | **All 102 reconciled to sequential sections 1–17** |

Migration evidence:
- Wave A: `docs/governance/44-wp-07-canonical-migration-wave-a.md` — mod_55, mod_83, mod_92, mod_100 (4).
- Wave B: `docs/governance/45-wp-07-canonical-migration-wave-b.md` — mod_01, mod_07, mod_18, mod_29, mod_42 (5).
- Wave C: `docs/governance/46-wp-07-canonical-migration-wave-c.md` — mod_91, mod_93, mod_94, mod_96, mod_97, mod_98, mod_99, mod_101 (8).

**Important limitation:** This is a structural conformance result. It does not establish that each section is complete, correctly tailored, technically feasible, legally compliant or approved. It does not close WP07-R001/R002 or any substantive finding without independent review of the evidence and section content. The 102 × 38 capability mapping, specialist approvals, ownership and release decisions remain open.

## 5. Catalogue-wide architecture readiness workstreams

| Workstream | Deliverable | Completion evidence / gate |
|---|---|---|
| WP07-A Finding remediation | Each WP07-R item has owner, affected docs/modules, acceptance evidence, reviewer and closure status | No critical/high item silently closed; accepted risk requires named authority and expiry |
| WP07-B Template conformance | 102-file heading/metadata audit; migration or approved equivalence map for each exception | Automated inventory plus reviewer sign-off |
| WP07-C Capability traceability | 102 × 38 mapping with Required/Optional/Conditional/N/A, rationale and platform NFR distinction | No blank/unexplained mappings; product/domain and architecture review |
| WP07-D Data/API contracts | Per-module data ownership, classification, retention, API/event schemas, versioning and error states | Contract tests and cross-platform compatibility evidence |
| WP07-E Security/privacy | Threat-model delta, permissions, consent, key management, deletion, audit, abuse and incident controls | Security/privacy review; critical issues resolved |
| WP07-F Offline/sync | Action-level offline tier, durable queue, idempotency, conflict policy and provider-confirmation semantics | Offline/reconnect/conflict/failure tests |
| WP07-G Domain evidence | Source registers, formula golden vectors, legal/medical/agronomy/tax/insurance and other specialist evidence | Named reviewer approval and test evidence |
| WP07-H Stable Release decision | Re-evaluate candidates using WP-04 gates and dependencies | Explicit owner-approved scope decision; no inferred inclusion |
| WP07-I Engineering readiness | WBS, owners, estimates, issues/PR plan, synthetic data and test environment | Approved execution authorisation and reproducible CI baseline |

## 6. Required governance fields

Every remediation item must eventually record:
- accountable owner (person/role);
- affected module IDs and document paths;
- severity and rationale;
- acceptance criteria;
- linked code/specification/test/evidence artefacts;
- domain/security/privacy/legal/accessibility reviewer as applicable;
- status, last-updated date and blocking dependencies;
- closure decision and reviewer;
- accepted-risk authority, rationale and expiry, if applicable.

No person, reviewer, provider or approval is assigned by this register. Ownership assignment is a governance task.

## 7. Stable Release and implementation guardrails

1. This register does not decide which modules belong in Stable Release.
2. The 102 modules and 38 capabilities remain approved planning scope, not a promise to implement all in the first release.
3. WP-04 Stable Release candidate evaluation and technical POC gates remain authoritative; reopen a decision only with evidence and an explicit owner disposition.
4. External integrations (UPI, DigiLocker, eSign, government portals, health, identity, maps, notifications, AI/speech and others) remain unverified until provider eligibility, terms, legal, security, consent and sandbox checks are documented.
5. Do not begin implementation of a critical-risk module before its critical controls and specialist review are resolved.
6. Foundational platform work, synthetic test harnesses and non-sensitive prototypes may be prepared where they do not assume unresolved provider access or unsafe domain decisions.
7. No application code, tests, CI, APK, provider integration or release is claimed by this planning register.

## 8. Acceptance criteria for WP-07 baseline

- [x] Eight WP-06 review reports identified as source inputs.
- [x] Unique stable IDs assigned to all 81 source findings.
- [x] Original source finding labels retained for traceability.
- [x] Critical/high/medium severity retained from source reports.
- [x] Initial priority sequence established without treating it as formal risk acceptance.
- [x] Baseline structural audit inventoried all 102 specification files.
- [x] All 17 originally non-canonical specifications migrated and post-commit checked for sequential headings 1–17.
- [x] All 102 specifications reconciled to the canonical numbered-section structure; full metadata and semantic audit remain open.
- [ ] All 102 module-to-capability mappings reviewed and reconciled.
- [ ] Owners and specialist reviewers assigned.
- [ ] Critical/high remediations evidenced and independently accepted.
- [ ] Stable Release scope and engineering execution authority reconfirmed.



## 9. WP-07 migrated-specification semantic review — Wave C

The first-pass semantic review of mod_91, mod_93, mod_94, mod_96, mod_97, mod_98, mod_99 and mod_101 is recorded in [49-wp-07-migrated-specification-semantic-review-wave-c.md](49-wp-07-migrated-specification-semantic-review-wave-c.md).

The review found meaningful module-specific content in all eight specifications, while identifying additional testable acceptance evidence and operational detail. The following existing findings were refined rather than duplicated: WP07-R070, WP07-R072, WP07-R073, WP07-R075, WP07-R076, WP07-R077, WP07-R078 and WP07-R080. **All remain Open.** This review does not close them, approve the specifications or authorise implementation.

Additional Wave C cross-cutting actions:
- [ ] Complete each of the eight modules' WP-03 shared-capability mappings with rationale, ownership, API/event, permission, offline and test evidence.
- [ ] Assign accountable product/domain and engineering owners and named specialist reviewers.
- [ ] Create source freshness registers for RTI, consumer channels and public-service listings.
- [ ] Add executable permission, abuse, offline conflict, retention/deletion, failure-recovery and security tests.
- [ ] Obtain independent specialist review before changing any status.



## 10. WP-07 migrated-specification semantic review — Wave B

The first-pass review of mod_01, mod_07, mod_18, mod_29 and mod_42 is recorded in [50-wp-07-migrated-specification-semantic-review-wave-b.md](50-wp-07-migrated-specification-semantic-review-wave-b.md).

The review confirms meaningful module-specific requirements but identifies remaining date/calendar rules, independently reviewed tax golden vectors, jurisdictional source registers, household/representative authority, identity-secret handling and scheme-rule governance. Existing items WP07-R008, R010, R011, R017 and R019 have been refined with these acceptance requirements; **all remain Open**. The Critical identity/security review gate for mod_29 remains in force and is not downgraded by its structural migration.

Additional Wave B actions:
- [ ] Establish configurable date/calendar and guardian-authority tests for mod_01.
- [ ] Complete independent Indian tax/accounting review and versioned GST ruleset golden vectors for mod_07.
- [ ] Establish current jurisdiction-specific ration-card source and household authority controls for mod_18.
- [ ] Complete Critical identity, privacy, security and legal review for mod_29 before implementation.
- [ ] Establish reviewed central/state/district scheme source register, criteria versioning and stale suppression for mod_42.
- [ ] Complete module-specific capability mappings, assign accountable owners and named reviewers.



## 11. WP-07 migrated-specification semantic review — Wave A

The first-pass review of mod_55, mod_83, mod_92 and mod_100 is recorded in [51-wp-07-migrated-specification-semantic-review-wave-a.md](51-wp-07-migrated-specification-semantic-review-wave-a.md).

The review refines existing findings WP07-R035, R062, R071 and R079 with measurable model-validation, cryptographic/key-recovery, agency-adapter and non-secret-input requirements. Structural migration is complete, but **all four findings remain Open**. Critical-risk controls are not approved merely because the specifications now contain 17 sections.

Additional Wave A actions:
- [ ] Validate crop/region model coverage, abstention thresholds and expert-labelled harm evaluation for mod_55.
- [ ] Complete accepted cryptographic design, key recovery, recipient/device controls, deletion semantics and penetration testing for mod_83.
- [ ] Keep provider-confirmed status disabled for mod_92 until agency-specific written authorisation and security/contract tests pass.
- [ ] Keep mod_100 strictly non-secret; use Digital Account Safety Assistant as the user-facing product label.
- [ ] Complete module-specific capability mappings and assign accountable owners/reviewers.

## 12. WP-07 module-to-capability traceability — Batch 01

The proposed 38-capability classification for mod_01–mod_10 is recorded in [07-module-to-capability-traceability-batch-01.md](../platform/07-module-to-capability-traceability-batch-01.md). Every capability is classified once per module as Required, Optional, Conditional or Not applicable, with rationale and explicit approval gates.

- [x] Proposed complete classification recorded for mod_01–mod_10 (10/102 modules).
- [ ] Product/domain and architecture review accepted.
- [ ] Module-specific API/event, permission, data ownership and offline contracts approved.
- [ ] Security/privacy and specialist reviews completed.
- [ ] Proposed classifications completed for mod_11–mod_102.

**Disposition:** These are proposed mapping baselines only. WP07-R005 remains Open; no capability dependency, provider, implementation or release scope is approved by these batches.


## 13. WP-07 module-to-capability traceability — Batch 02

The proposed 38-capability classification for mod_11–mod_20 is recorded in [08-module-to-capability-traceability-batch-02.md](../platform/08-module-to-capability-traceability-batch-02.md). The batch is structurally checked: 10 module rows, 38 unique capability IDs classified once per module.

- [x] Proposed complete classification recorded for mod_11–mod_20 (10/102 modules).
- [ ] Product/domain and architecture review accepted.
- [ ] Module-specific API/event, permission, data ownership and offline contracts approved.
- [ ] Security/privacy and specialist reviews completed.
- [ ] Proposed classifications completed for mod_21–mod_102.

**Disposition:** WP07-R005 remains Open. This batch is not an approved implementation architecture or release commitment.


## 14. WP-07 module-to-capability traceability — Batch 03

The proposed 38-capability classification for mod_21–mod_30 is recorded in [09-module-to-capability-traceability-batch-03.md](../platform/09-module-to-capability-traceability-batch-03.md). The batch is structurally checked: 10 module rows, 38 unique capability IDs classified once per module.

- [x] Proposed complete classification recorded for mod_21–mod_30 (10/102 modules).
- [ ] Product/domain and architecture review accepted.
- [ ] Module-specific API/event, permission, data ownership and offline contracts approved.
- [ ] Security/privacy and specialist reviews completed.
- [ ] Proposed classifications completed for mod_31–mod_102.

**Disposition:** WP07-R005 remains Open. This batch is not an approved implementation architecture or release commitment.


## 15. WP-07 module-to-capability traceability — Batch 04

The proposed 38-capability classification for mod_31–mod_40 is recorded in [10-module-to-capability-traceability-batch-04.md](../platform/10-module-to-capability-traceability-batch-04.md). Structural validation confirms 10 module rows and 38 unique capability IDs classified exactly once per module (380 classifications). Cumulative proposed coverage is 40/102 modules (1,520 classifications).

- [x] Proposed complete classification recorded for mod_31–mod_40.
- [ ] Product/domain and architecture review accepted.
- [ ] Module-specific API/event, permission, data ownership and offline contracts approved.
- [ ] Security/privacy and specialist reviews completed.
- [ ] Proposed classifications completed for mod_41–mod_102.

**Disposition:** WP07-R005 remains Open. These are proposed mapping baselines only; they do not approve capability dependencies, provider integrations, implementation or release scope.


## 15. WP-07 capability traceability — Batch 05

- Coverage added: mod_41–mod_50 (10 modules; 380 proposed classifications).
- Evidence: `docs/platform/11-module-to-capability-traceability-batch-05.md`.
- Structural check: each of the 10 rows partitions capability IDs 01–38 exactly once across Required, Optional, Conditional and Not applicable.
- Mapping status: Proposed; product/domain, architecture, security/privacy and specialist approval remain pending.
- Cumulative coverage: 50/102 modules; 1,900 proposed classifications.
- WP07-R005 remains Open. No provider integration, release inclusion, implementation or test completion is implied.


## 16. WP-07 capability traceability — Batch 06

- Coverage added: mod_51–mod_60 (10 modules; 380 proposed classifications).
- Evidence: `docs/platform/12-module-to-capability-traceability-batch-06.md`.
- Structural check: each of the 10 rows partitions capability IDs 01–38 exactly once across Required, Optional, Conditional and Not applicable.
- Mapping status: Proposed; product/domain, architecture, security/privacy and specialist approval remain pending.
- Cumulative coverage: 60/102 modules; 2,280 proposed classifications.
- WP07-R005 remains Open. No provider integration, release inclusion, implementation or test completion is implied.


## 18. WP-07 capability traceability — Batch 07 (mod_61–mod_70)

- Evidence: `docs/platform/13-module-to-capability-traceability-batch-07.md` and the updated consolidated matrix.
- Coverage added: 10 modules × 38 capabilities = 380 proposed classifications; each module row partitions all 38 IDs exactly once across R/O/C/N.
- Cumulative coverage: mod_01–mod_70 (70/102 modules; 2,660 classifications across seven batches).
- Module-specific review gates: aquaculture/poultry and animal welfare; emergency communications and consent; family document vault cryptography, key recovery and revocation; household safety; inventory provenance; family/minor safeguards; travel-source freshness and booking claims; wellbeing boundaries; occasion/contact privacy; debt calculation and financial-data security.
- Status: Proposed; product/domain, architecture, security/privacy and specialist approval remain pending. No implementation or release inclusion is implied.
- WP07-R005 remains Open until all 102 modules are mapped and the evidence is independently reviewed and accepted.


## 19. WP-07 capability traceability — Batch 08 (mod_71–mod_80)

- Evidence: `docs/platform/14-module-to-capability-traceability-batch-08.md` and the updated consolidated matrix.
- Coverage added: 10 modules × 38 capabilities = 380 proposed classifications; each module row partitions all 38 IDs exactly once across R/O/C/N.
- Cumulative coverage: mod_01–mod_80 (80/102 modules; 3,040 classifications across eight batches).
- Module-specific review gates: statement parsing/reconciliation and banking boundaries; tax jurisdiction/year; stock movement/valuation; supplier procurement; customer-data and messaging consent; sales metric definitions; course provenance/minor safeguards; exam syllabus/date sources; recording consent/employment fairness; career recommendation transparency.
- Status: Proposed; product/domain, architecture, security/privacy and specialist approval remain pending. No implementation or release inclusion is implied.
- WP07-R005 remains Open until all 102 modules are mapped and evidence independently reviewed and accepted.


## 20. WP-07 capability traceability — Batch 09 (mod_81–mod_90)

- Evidence: `docs/platform/15-module-to-capability-traceability-batch-09.md` and the updated consolidated matrix.
- Coverage added: 10 modules × 38 capabilities = 380 proposed classifications; each module row partitions all 38 IDs exactly once across R/O/C/N.
- Cumulative coverage: mod_01–mod_90 (90/102 modules; 3,420 classifications across nine batches).
- Module-specific review gates: student/child data and institutional authority; healthcare appointment confirmation; health-vault cryptography and revocation; jurisdiction-specific vaccination sources; insurance policy/evidence semantics; wellness safety; crop provenance and agronomy; irrigation sensor freshness and physical safety; worker rights/wage semantics; agricultural insurance deadlines and evidence integrity.
- Status: Proposed; product/domain, architecture, security/privacy and specialist approval remain pending. No implementation or release inclusion is implied.
- WP07-R005 remains Open until all 102 modules are mapped and evidence independently reviewed and accepted.


## 21. WP-07 capability traceability — Batch 10 (mod_91–mod_100)

- Evidence: `docs/platform/16-module-to-capability-traceability-batch-10.md` and the updated consolidated matrix.
- Coverage added: 10 modules × 38 capabilities = 380 proposed classifications; each module row partitions all 38 IDs exactly once across R/O/C/N.
- Cumulative coverage: mod_01–mod_100 (100/102 modules; 3,800 classifications across ten batches).
- Module-specific review gates: cooperative governance and member rights; authorised government status sources; RTI and consumer procedure accuracy; qualified legal review; directory verification/moderation; messaging consent; secure document parsing/redaction; QR phishing; and strict non-secret scope for Digital Account Safety Assistant.
- Status: Proposed; product/domain, architecture, security/privacy and specialist approval remain pending. No implementation or release inclusion is implied.
- WP07-R005 remains Open until all 102 modules are mapped and evidence independently reviewed and accepted.


## 22. WP-07 capability traceability — Batch 11 (mod_101–mod_102)

- Evidence: `docs/platform/17-module-to-capability-traceability-batch-11.md` and the updated consolidated matrix.
- Coverage added: 2 modules × 38 capabilities = 76 proposed classifications; each module row partitions all 38 IDs exactly once across R/O/C/N.
- Cumulative mapping coverage: mod_01–mod_102 (102/102 modules; 3,876 proposed classifications across eleven batches).
- Module-specific review gates: file parser security, allowlisted formats, licensing and remote processing consent (mod_101); seller verification, marketplace fraud, payments, fulfilment, provenance, disputes and export compliance (mod_102).
- Status: Proposed mapping complete; product/domain, architecture, security/privacy and specialist approval remain pending. No implementation or release inclusion is implied.
- WP07-R005 remains Open until all mappings are independently reviewed and evidence is accepted; coverage completion alone does not close the finding.


## 23. WP-07 final traceability reconciliation audit

- Evidence: all eleven batch documents, canonical 102-module catalogue, 38-capability register, updated master matrix and module specification tracker.
- Structural result: 102 unique module rows; no missing or duplicate module IDs; every row classifies all 38 capability IDs exactly once across R/O/C/N (3,876 classifications; zero structural partition defects in the audit).
- Catalogue alignment: six module labels that differed from canonical catalogue names were corrected in their source batch documents.
- Tracker/matrix metadata: stale 70/102 matrix status and pending-all-module tracker mapping statements were reconciled to the completed proposed mapping coverage.
- Limitations: this audit validates row coverage, uniqueness, ID range, partitions and catalogue labels. It does not approve classification semantics, API contracts, dependencies, providers, data flows, release scope or implementation.
- Disposition: WP07-R005 remains Open pending product/domain, architecture, security/privacy and specialist review plus evidence acceptance. Mapping completeness alone is not a closure criterion.


## 24. WP-07 R4 Critical semantic review — Wave A

- Evidence: `docs/governance/53-wp-07-r4-critical-semantic-review-wave-a.md`.
- Scope: mod_02, mod_03, mod_16, mod_19 and mod_28; first-pass review of module drafts against proposed R/O/C/N mappings and the 38-capability register.
- WP07-R082 (Open): capability 35 not justified by an in-scope fraud-detection workflow in mod_02, mod_03 and mod_28; proposed N pending scope change.
- WP07-R083 (Open): capabilities 23 and 24 not justified by current KCC draft scope in mod_16; proposed N pending separately approved signing/submission scope.
- WP07-R084 (Open): capabilities 22, 24 and 25 not justified by current civil-registration draft scope in mod_19; proposed N pending explicit authorised verification/retrieval scope.
- Five specifications and tracker rows updated to record first-pass review; all remain Draft and independent owner/security/privacy/specialist approvals are pending.
- WP07-R005 remains Open. No formal approval, provider availability, implementation or release inclusion is implied.


## 25. WP-07 R4 Critical semantic review — Wave B

- Evidence: `docs/governance/54-wp-07-r4-critical-semantic-review-wave-b.md`.
- Scope: mod_29, mod_32, mod_36, mod_55 and mod_63.
- WP07-R085 (Open): mod_29 identity helper excludes autofill, authenticity verification, government gateway, DigiLocker and fraud detection; proposed N for capabilities 21, 22, 24, 25 and 35.
- WP07-R086 (Open): mod_32 pension preparation excludes OCR, autofill, authenticity verification, eSign, government gateway, DigiLocker and fraud detection; proposed N for 06, 21, 22, 24, 25 and 35; 09/27 conditional on user preferences and approved delivery.
- WP07-R087 (Open): mod_36 income/scholarship draft excludes OCR, autofill, authenticity verification, eSign, government gateway, DigiLocker and fraud detection; proposed N for 06, 21, 22, 24, 25 and 35; 09/27/33 conditional on explicit workflows.
- WP07-R088 (Open): mod_55 image inference is not OCR; proposed N for 06, 27 and 35; model/provider validation and agronomy specialist approval remain mandatory.
- WP07-R089 (Open): mod_63 storage/OCR does not establish authenticity and no DigiLocker workflow exists; proposed N for 22 and 25; independent security/key/recovery review remains mandatory.
- Five module specifications, mapping rows and tracker review states updated. All mappings remain proposed; formal owner/security/privacy/specialist approval pending.
- WP07-R005 remains Open. No implementation, provider or release approval is implied.


## 26. WP-07 R4 Critical semantic review — Wave C

- Evidence: `docs/governance/55-wp-07-r4-critical-semantic-review-wave-c.md`.
- Scope: mod_70, mod_72, mod_81, mod_82, mod_83, mod_84, mod_85, mod_90, mod_100 and mod_102.
- WP07-R090 (Open): mod_70 payment capabilities 11/26 and fraud capability 35 not justified; proposed N.
- WP07-R091 (Open): mod_72 autofill 21 and fraud 35 not justified; proposed N.
- WP07-R092 (Open): mod_81 guardian/family permission capability 08 elevated C → R; fraud capability 35 N.
- WP07-R093 (Open): mod_82 fraud capability 35 N; booking adapter remains unapproved.
- WP07-R094 (Open): mod_83 authenticity verification 22 and DigiLocker 25 N; independent cryptographic/key/recovery review mandatory.
- WP07-R095 (Open): mod_84 authenticity 22, DigiLocker 25 and fraud 35 N.
- WP07-R096 (Open): mod_85 authenticity 22, government gateway 24, DigiLocker 25 and fraud 35 N.
- WP07-R097 (Open): mod_90 authenticity 22, government gateway 24, DigiLocker 25 and fraud 35 N.
- WP07-R098 (Open): mod_100 OCR 06, import/export 33 and fraud 35 N; maintain non-secret assistant scope, not a password vault.
- WP07-R099 (Open): mod_102 autofill 21, eSign 23, government gateway 24 and DigiLocker 25 N; domestic-first provider/phase gates retained.
- Ten mapping rows, ten specification sections and tracker review states updated; all mappings remain proposed.
- WP07-R005 remains Open. No implementation, provider or release approval is implied.


## 27. WP-07 R3 High semantic review — Wave A

- Evidence: `docs/governance/56-wp-07-r3-high-semantic-review-wave-a.md`.
- Scope: mod_87, mod_91, mod_92, mod_94 and mod_95.
- WP07-R100 (Open): mod_87 capability 35 is not justified by crop planning/advisory scope; proposed N.
- WP07-R101 (Open): mod_91 capabilities 11 and 35 are not justified; payment processing is excluded and audit controls are not fraud scoring; proposed N.
- WP07-R102 (Open): mod_92 OCR 06 and fraud 35 are not justified by manual masked-reference tracking; proposed N. Authorised agency API 24 remains conditional.
- WP07-R103 (Open): mod_94 capabilities 06, 11, 22, 24, 25, 33 and 35 are not justified by evidence attachment, factual drafting and source-linked channel guidance; proposed N.
- WP07-R104 (Open): mod_95 capabilities 06, 09, 11, 22, 23, 24, 25 and 33 are not justified by preliminary drafting/PDF export; proposed N. Capability 27 remains conditional for separately approved lawyer-share delivery.
- Five specification sections, five mapping rows and tracker states updated. All rows retain 38 unique capability IDs; all mappings remain proposed.
- WP07-R005 remains Open. No independent approval, provider authorisation, implementation or release is implied.


## 28. WP-07 R3 High semantic review — Wave B

- Evidence: `docs/governance/57-wp-07-r3-high-semantic-review-wave-b.md`.
- Scope: mod_04, mod_05, mod_07, mod_08 and mod_09.
- WP07-R105 (Open): mod_04 capability 33 is not justified by document-draft/PDF export scope; proposed N.
- WP07-R106 (Open): mod_05 capability 33 is not justified by complaint drafting and document export; proposed N. Capability 27 remains conditional only for a separately approved user-requested reminder/support channel.
- WP07-R107 (Open): mod_07 capabilities 11, 26, 27, 33 and 35 are not justified by local billing, invoice issue/export and correction workflows; proposed N.
- WP07-R108 (Open): mod_08 capability 33 is not justified by ledger statement export; capability 35 is not justified by local duplicate-entry validation; proposed N. Capability 27 remains conditional for confirmed remote reminder delivery.
- WP07-R109 (Open): mod_09 capabilities 27 and 33 are not justified by current payslip preparation/export scope; proposed N.
- Five specification sections, five Batch 01 mapping rows, tracker states and capability consumer lists updated. All rows retain 38 unique capability IDs; mappings remain proposed.
- WP07-R005 remains Open. No independent approval, provider authorisation, implementation or release is implied.


## 29. WP-07 R3 High semantic review — Wave C

- Evidence: `docs/governance/58-wp-07-r3-high-semantic-review-wave-c.md`.
- Scope: mod_11, mod_12, mod_13, mod_15 and mod_18.
- WP07-R110 (Open): mod_11 capability 33 is not justified by RD/SIP estimate and document export; proposed N.
- WP07-R111 (Open): mod_12 capability 33 is not justified by tax/margin arithmetic and itemised report export; proposed N.
- WP07-R112 (Open): mod_13 capability 33 is not justified by gold-loan scenario estimate/export; proposed N.
- WP07-R113 (Open): mod_15 capability 33 is not justified by harvest-profit scenario/report export; proposed N.
- WP07-R114 (Open): mod_18 capabilities 21, 22, 24 and 25 are not justified by checklist, editable draft and official-link handoff; proposed N.
- Five specification sections, five Batch 02 mapping rows, tracker states and capability consumer lists updated. All rows retain 38 unique capability IDs; mappings remain proposed.
- WP07-R005 remains Open. No independent approval, provider authorisation, implementation or release is implied.


## 30. WP-07 R3 High semantic review — Wave D

- Evidence: `docs/governance/59-wp-07-r3-high-semantic-review-wave-d.md`.
- Scope: mod_20, mod_21, mod_23, mod_27 and mod_30.
- WP07-R115 (Open): mod_20 capabilities 21, 22, 24 and 25 are not justified by certificate checklist/draft/official-link guidance; proposed N.
- WP07-R116 (Open): mod_21 capabilities 21, 22 and 23 are not justified by affidavit draft and discrepancy checklist; proposed N.
- WP07-R117 (Open): mod_23 capabilities 09, 21 and 27 are not justified by fee-concession draft/checklist; proposed N.
- WP07-R118 (Open): mod_27 capability 33 is not justified by biodata formatting/document export; proposed N.
- WP07-R119 (Open): mod_30 capabilities 21–25 and 35 are not justified by local conversion and mutation-draft scope; proposed N.
- Five specification sections, five mapping rows across Batch 02/03, tracker states and capability consumer lists updated. All rows retain 38 unique capability IDs; mappings remain proposed.
- WP07-R005 remains Open. No independent approval, provider authorisation, implementation or release is implied.


## 31. WP-07 R3 High semantic review — Wave E

- Evidence: `docs/governance/60-wp-07-r3-high-semantic-review-wave-e.md`.
- Scope: mod_35, mod_37, mod_38, mod_42 and mod_44.
- WP07-R120 (Open): mod_35 capabilities 06, 09, 21, 22, 24, 25 and 27 are not justified by current connection-guidance/checklist/draft scope; capability 35 is not justified by a fraud-detection workflow; proposed N.
- WP07-R121 (Open): mod_37 current mapping is retained; finance-domain, import provenance, household access and AI-processing controls require independent review.
- WP07-R122 (Open): mod_38 OCR capability 06 is not justified by user-entered/transcribed reminder schedules; proposed N. Caregiver sharing and remote delivery remain gated.
- WP07-R123 (Open): mod_42 capabilities 06, 21, 22, 24, 25, 27, 33 and 35 are not justified by source-linked discovery/checklist scope; proposed N. Capability 12 remains conditional.
- WP07-R124 (Open): mod_44 capabilities 06, 21, 22, 24, 25, 27, 33 and 35 are not justified by factual drafting/evidence-checklist scope; proposed N. Capability 09 remains conditional for local reminders.
- Five specifications and tracker rows updated; mapping batches 04/05 and matrix consumer lists reconciled. All rows retain 38 unique capability IDs; mappings remain proposed.
- WP07-R005 remains Open. No independent approval, provider authorisation, implementation or release is implied.


## 32. WP-07 R3 High semantic review — Wave F

- Evidence: `docs/governance/61-wp-07-r3-high-semantic-review-wave-f.md`.
- Scope: mod_31, mod_33, mod_45, mod_46 and mod_48.
- WP07-R125 (Open): mod_31 capabilities 09, 21, 22, 24, 25, 27 and 35 exceed the current private vehicle-sale draft/checklist workflow; proposed N.
- WP07-R126 (Open): mod_33 capabilities 06, 21, 22, 24, 25 and 35 exceed the current Udyam preparation/checklist scope; proposed N; capability 33 remains N.
- WP07-R127 (Open): mod_45 capabilities 28 and 35 lack explicit emergency-alert and automated risk-scoring workflows; proposed N. Capabilities 12 and 27 remain conditional.
- WP07-R128 (Open): mod_46 capabilities 06, 21 and 22 lack current vacancy-search workflows; proposed N. Capabilities 09, 12, 27 and 33 remain conditional; capability 35 optional for human-reviewed risk signals.
- WP07-R129 (Open): mod_48 capabilities 06 and 35 lack current OCR/fraud-scoring workflows; proposed N. Guardian sharing, reminders, remote delivery and structured export remain conditional.
- Five specifications, tracker rows and mapping batches 04/05 updated. Matrix consumers reconciled for capabilities 09, 12, 21, 22, 24, 25, 27, 28, 33 and 35. Each row retains 38 unique classifications.
- WP07-R005 remains Open. No independent approval, implementation or release is implied.


## 33. WP-07 R3 High semantic review — Wave G

- Evidence: `docs/governance/62-wp-07-r3-high-semantic-review-wave-g.md`.
- Scope: mod_51, mod_52, mod_53, mod_56 and mod_57.
- WP07-R130 (Open): mod_51 capabilities 22, 27 and 33 are not consumed by OCR extraction/correction; 05 remains conditional and 06 required.
- WP07-R131 (Open): mod_52 capabilities 06, 27 and 33 are not consumed by dictation; 05 remains conditional and 07 required.
- WP07-R132 (Open): mod_53 capabilities 06, 22, 27 and 33 are not consumed by incident/message guidance; 35 remains conditional for explainable human-reviewed risk signals.
- WP07-R133 (Open): mod_56 capabilities 33 and 35 are not consumed by forecast/alert preferences; 12 remains required, 09 and 27 conditional.
- WP07-R134 (Open): mod_57 capabilities 06, 09, 27 and 33 are not consumed by listing comparison; 12 remains required and 35 conditional for human-reviewed seller/listing signals.
- Five specifications, tracker rows and mapping batch 06 updated; matrix consumer lists reconciled for capabilities 05 and 33. Each row retains 38 unique classifications.
- WP07-R005 remains Open. No independent approval, implementation or release is implied.


## 34. WP-07 R3 High semantic review — Wave H

- Evidence: `docs/governance/63-wp-07-r3-high-semantic-review-wave-h.md`.
- Scope: mod_59, mod_60, mod_61, mod_62 and mod_67.
- WP07-R135 (Open): mod_59 capabilities 06, 28 and 35 are not consumed by current livestock recordkeeping; 27 and 33 remain conditional, 09 required.
- WP07-R136 (Open): mod_60 payment adapters 11 and 26 remain separate and gated; no payment settlement, product-quality, delivery or export-compliance guarantee.
- WP07-R137 (Open): mod_61 capability 12 is Optional; 06 and 35 are Not applicable; 27 and 33 remain conditional, 09 required.
- WP07-R138 (Open): mod_62 capability 35 is Not applicable; 27 and 33 remain conditional; 08, 09 and 28 required.
- WP07-R139 (Open): mod_67 capabilities 20 and 35 are Not applicable; 09, 27 and 33 remain conditional; 12 and 13 required.
- Five specifications and tracker rows updated; mapping batches 06/07 and matrix consumers reconciled for capabilities 09, 12, 27 and 33.
- WP07-R005 remains Open. No independent approval, implementation or release is implied.


## 35. WP-07 R3 High semantic review — Wave I

- Evidence: `docs/governance/64-wp-07-r3-high-semantic-review-wave-i.md`.
- Scope: mod_73, mod_74, mod_75, mod_76 and mod_78.
- WP07-R140 (Open): mod_73 capabilities 20 and 35 are not justified by stock recording; 09, 27 and 33 remain conditional.
- WP07-R141 (Open): mod_74 capability 35 is not justified by supplier profile/procurement coordination; document output, remote notices and data exchange remain gated.
- WP07-R142 (Open): mod_75 capability 35 is not justified by customer relationship records; no fraud scoring or consequential profiling workflow exists.
- WP07-R143 (Open): mod_76 capabilities 20 and 35 are not justified by read-oriented sales reporting; 27 and 33 remain conditional.
- WP07-R144 (Open): mod_78 classifications are retained; official source freshness, content licensing, academic integrity and minor safeguards require evidence.
- Five specifications and tracker rows updated; Batch 08 and capability 35 consumer list reconciled. Each reviewed row retains 38 unique classifications.
- WP07-R005 remains Open. No independent approval, implementation or release is implied.


## 36. WP-07 R3 High semantic review — Wave J

- Evidence: `docs/governance/65-wp-07-r3-high-semantic-review-wave-j.md`.
- Scope: mod_49, mod_71, mod_86, mod_88 and mod_89.
- WP07-R145 (Open): mod_49 capability 21 is Required; capability 35 is Not applicable; 06, 22–25 remain Conditional for authorised workflows.
- WP07-R146 (Open): mod_71 capability 35 remains Optional for explainable human-reviewed anomaly hints; statement imports remain user-supplied and gated.
- WP07-R147 (Open): mod_86 capabilities 20 and 35 are Not applicable; 09 Required; 08, 27 and 33 Conditional.
- WP07-R148 (Open): mod_88 capabilities 20 and 35 are Not applicable; 12 Required and 09 Conditional.
- WP07-R149 (Open): mod_89 capabilities 20 and 35 are Not applicable; sharing, reminders, remote notices and export remain conditional and purpose-limited.
- Five specifications and tracker rows updated; mapping batches 05/08/09 and capability 35 consumer list reconciled. Each reviewed row retains 38 unique classifications.
- WP07-R005 remains Open. No independent approval, implementation or release is implied.


## 37. WP-07 R3 High semantic review — Wave K

- Evidence: `docs/governance/66-wp-07-r3-high-semantic-review-wave-k.md`.
- Scope: mod_93, mod_96, mod_98 and mod_101.
- WP07-R150 (Open): mod_93 capability 21 Required; capabilities 20 and 35 Not applicable; gateway 24 remains Conditional.
- WP07-R151 (Open): mod_96 capabilities 20 and 35 Not applicable; 12 and 13 Required; verification provenance and stale listing controls required.
- WP07-R152 (Open): mod_98 capability 05 Required; capabilities 20 and 35 Not applicable; redaction integrity and immutable originals required.
- WP07-R153 (Open): mod_101 capabilities 20 and 35 Not applicable; secure allowlisted conversion and sandboxing required.
- Four specifications, tracker rows, mapping batches 10/11 and capability consumer matrix updated. All four rows retain 38 unique classifications.
- All 54 R3 High modules have now received first-pass semantic review across Waves A–K. This does not constitute independent approval. WP07-R005 remains Open.


## 38. WP-08 readiness audit findings

- Evidence: `docs/governance/67-wp-08-consolidated-readiness-audit-01.md`.
- WP08-R001 (Open, High): WP07-R005 remains Open; complete independent semantic acceptance and module-level evidence for all 102 × 38 classifications before claiming mapping governance closure.
- WP08-R002 (Open, High): Stable Release scope, decision authority, product owner and accountable engineering/domain/security owners remain unassigned.
- WP08-R003 (Open, High): Candidate technology stack remains unvalidated; complete bounded POC and authorised ADR disposition before treating the stack as final.
- WP08-R004 (Open, High): No Android application source/build foundation was found in the audited repository tree; create a scoped Android vertical slice and verify a reproducible baseline build.
- WP08-R005 (Open, High): No GitHub Actions workflow or verified APK build was found; create the workflow only after a buildable Android project and toolchain are established.
- These findings record blockers and required evidence; they do not authorise release scope, external providers, credentials, signing or implementation exceptions.


## 39. WP-08 technical vertical-slice package

- Evidence: `docs/delivery/17-wp-08-technical-poc-vertical-slice-implementation-package.md`.
- Scope is the previously defined synthetic-data technical POC task demo, not a Stable Release module selection.
- Implementation entry gates P-01–P-07 require POC scope approval, named owners, target matrix, stack decision, threat review, test evidence and multi-role execution authorisation.
- The proposed repository layout and toolchain remain candidates; no version pins or implementation claims are made.
- Android Gradle/Capacitor build prerequisites and CI acceptance specification are documented. YAML remains gated on a reproducible clean-checkout Android debug build.


## 40. WP-08 POC target and toolchain compatibility matrix

- Evidence: `docs/delivery/18-wp-08-poc-target-device-and-toolchain-compatibility-matrix.md`.
- Target classes AND-01/02, WEB-01/02/03 and CI-01, environment capture fields, compatibility dependency order, test IDs COMP-01–COMP-12, artifact identity and pinning procedure are documented.
- Actual device/browser/runner selections, numerical thresholds, exact toolchain versions, owners and execution results remain Pending/Not run.
- The document is a validation method, not evidence of a tested or approved stack and not POC execution authorisation.


## 41. WP-08 Android bootstrap and first debug-build checklist

- Evidence: `docs/delivery/19-wp-08-android-project-bootstrap-and-debug-build-checklist.md`.
- Defines the gated minimal POC Android host, logical repository layout, app identity/configuration controls, Capacitor integration sequence, Gradle wrapper controls, first local debug-build procedure and acceptance IDs AND-B01–AND-B12.
- No exact versions, commands, task names or output paths are invented before the selected project/toolchain exists.
- All acceptance items remain blocked, pending or not run; no Android project or APK has been created.


## 42. WP-08 implementation entry-gate disposition

- Evidence: `docs/governance/70-wp-08-implementation-entry-gate-disposition-and-bootstrap-handoff.md`.
- P-01–P-07 are individually reconciled as Open because approval, owner assignment, target selection, validated stack, threat review, approved test thresholds/evidence plan and multi-role execution authorisation are not evidenced as complete.
- Documentation handoff and gated bootstrap sequence are prepared; source implementation remains blocked under the existing POC entry-gate rule.
- GitHub Actions YAML remains gated on a real Android project and a reproducible clean-checkout local debug APK.


## 43. WP-08 POC gate closure worksheet

- Evidence: `docs/governance/71-wp-08-poc-gate-closure-evidence-worksheet.md`.
- Adds a single evidence index and structured closure fields for P-01–P-07, named role acceptance, exact target inventory, toolchain evidence, threat review, QA thresholds and final authorisation.
- All gates remain Open; this is a blank worksheet and does not record or imply approval.


## 44. WP-08 evidence-based candidate toolchain comparison

- Evidence: `docs/delivery/20-wp-08-evidence-based-candidate-toolchain-baseline-and-compatibility-decision.md`.
- Current official requirements were reconciled into a candidate compatibility envelope: Node 24 / Capacitor 9 / Android Studio 2026.1.4 / AGP 9.4.0 / Gradle 9.6.0 / JDK 17, with Vite 8 and Python >=3.11 as candidate web/backend constraints.
- Candidate A is preferred for a disposable compatibility spike only; the complete Capacitor/native-plugin/AGP integration has not been tested. Exact package pins, local persistence versions and CI runner remain unselected.
- P-04 remains Open pending actual compatibility experiments and architecture disposition. P-01–P-03 and P-05–P-07 remain Open; no source implementation, workflow YAML or APK is authorised/claimed.


## 45. WP-08 synthetic POC security and privacy review package

- Evidence: `docs/security/09-wp-08-synthetic-poc-security-privacy-and-data-flow-review.md`.
- Adds a POC-specific synthetic data inventory, trust-boundary/data-flow sequence, 16 abuse cases, control requirements for identity, local offline queues, secrets/logging, AI Mitra, environment isolation and cleanup, plus 14 security test specifications.
- All threats remain Open and all tests Not run. Independent security/privacy review, risk disposition, environment/retention approval and P-05 approval remain pending.
- This is a reviewer handoff package only; it does not authorise source implementation or close any POC entry gate.


## 46. WP-08 POC QA acceptance baseline and evidence controls

- Evidence: `docs/delivery/21-wp-08-poc-qa-acceptance-baseline-and-evidence-controls.md`.
- Defines 20 proposed measurable QA criteria, test coverage/sample rules, evidence dossier manifest, proposed retention/access matrix, critical stop conditions and P-06 closure checklist.
- Performance targets, WCAG 2.2 AA review target, sample sizes and retention periods are proposals requiring approval before execution; they are not approved SLAs or test results.
- P-06 remains Open pending named QA/security reviewers, target selection, threshold approval and evidence policy decision. All tests remain Not run; no implementation authorisation is implied.


## 47. WP-08 final POC readiness evidence reconciliation

- Evidence: `docs/governance/72-wp-08-final-poc-readiness-evidence-reconciliation.md`.
- Reconciles all seven POC entry gates against the prepared scope, target, toolchain, security and QA documents; distinguishes drafted evidence from approvals and executed results.
- P-01–P-07 remain Open. Candidate toolchain compatibility tests, independent security review, QA threshold/retention approval, named role acceptance and multi-role execution authorisation remain outstanding.
- Repository audit at this revision: no Android source, Gradle wrapper/build files, GitHub Actions workflow YAML or APK artifacts detected. Local debug build must precede CI YAML creation.


## 48. WP-08 owner direction — prototype-led Stable Version progression

- Evidence: `docs/governance/73-wp-08-owner-direction-prototype-led-stable-version-progression.md`.
- Records the project owner's direction to build a functional prototype representative of the intended Stable Version where needed, and to use successful operation against approved acceptance criteria as evidence for a formal decision to proceed to Stable Version development.
- Clarifies that the task workflow is a shared-platform technical harness, not by itself the complete product prototype. A representative workflow must be selected through the formal Stable candidate-scope decision.
- Records Redmi 13C 5G as the selected physical Android test device and Google Chrome, Mozilla Firefox, Microsoft Edge and Safari as selected browser families. Exact OS/build/browser versions and execution evidence remain pending.
- P-01–P-07 remain Open except that owner direction and target-family selections are now documented inputs; no gate is automatically closed. No source implementation, local APK, GitHub Actions workflow or test execution is claimed.


## 48. WP-08 security-first Stable Version prototype hardening direction

Owner direction is to build a functional prototype representing the intended Stable Version and make it security-first. The proposed defence-in-depth baseline is recorded in `docs/security/10-wp-08-security-first-stable-prototype-architecture-and-hardening-baseline.md`. It covers identity/session security, server-side authorisation and account isolation, API/backend controls, Android hardening, Chrome/Safari/Firefox/Edge browser security, malware and malicious-file handling, dependency/supply-chain integrity, offline queue/sync protections, AI Mitra boundaries, privacy/logging, recovery and independent assessment.

**Disposition:** planning baseline only. No control is claimed implemented or tested. “Hack-proof”/absolute malware immunity is not a valid assurance claim; measurable resistance, detection, containment and recovery are required. Security test cases SEC-P01–SEC-P14 begin Not Run. P-05 independent security/privacy review and P-06 QA/security acceptance remain Open. No production data, external provider integration, implementation or release is authorised by this entry. App Owner: Dr. Patitpaban Pal. Developed by: Owner.
