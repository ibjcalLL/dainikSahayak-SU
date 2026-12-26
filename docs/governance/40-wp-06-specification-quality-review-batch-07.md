# WP-06 Specification Quality Review — Batch 07

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-06 — Detailed module specification quality review
- Batch: 07
- Modules reviewed: mod_76–mod_90 (15 specifications)
- Review date: 2026-12-26
- Disposition: Quality review and metadata corrections recorded; all specifications remain drafts.

## 1. Review scope and method

Reviewed each module against the canonical catalogue and the current 17-section specification template, with checks for exact ID/name, purpose and exclusions, workflow states, inputs and validation, data classification and lifecycle, roles and consent, offline/sync behaviour, external-source eligibility, shared-capability dependencies, AI Mitra boundaries, accessibility/localisation, security, acceptance criteria and open decisions.

The canonical names were checked against `docs/modules/01-master-service-module-catalogue.md`. Risk tiers were compared with `docs/modules/module-specification-tracker.md`; no changes were made because the existing provisional tiers were internally consistent with the reviewed risk areas. No capability mappings, release decisions or owners were invented.

## 2. Structural and metadata results

| Check | Result |
|---|---:|
| Module specifications reviewed | 15/15 |
| Canonical IDs and names checked | 15/15 |
| Exact catalogue-name metadata added | 14 |
| Exact catalogue-name metadata already present | 1 (mod_83) |
| Current 17-section structure | 14 |
| Legacy compact structure | 1 (mod_83) |
| Tracker risk tiers reconciled | 15/15; no edits required |
| Formal approvals or implementation | None |

The mod_83 pilot specification retains its legacy compact 11-section structure. It should be migrated to the canonical 17-section template or accompanied by an explicitly reviewed section-equivalence map. Preserve its existing substantive safeguards; do not pad it with generic boilerplate.

## 3. Findings

### F-29 — High: Business analytics must expose calculation semantics
**Affected:** mod_76.

Sales dashboards must define period, currency, tax/refund treatment, discounts, returns, cancellations, gross versus net sales, cash received and estimated margin. Imported and manually entered values need provenance and freshness labels. Staff comparisons must not become covert surveillance or automatic disciplinary scoring.

### F-30 — High: Learning and exam content require lawful sourcing and freshness
**Affected:** mod_77, mod_78.

Course metadata, learning resources, syllabus versions, exam notices and generated practice questions need source/date and licensing/terms checks. Do not scrape restricted content, store provider credentials, reproduce protected question banks without permission, guarantee exam outcomes or present generated questions as official. Exam integrity controls must support learning rather than cheating.

### F-31 — High: Interview and career assistance need fairness and consent controls
**Affected:** mod_79, mod_80.

Interview feedback should be explainable, job-relevant and non-discriminatory; avoid inferring protected traits or making automated hiring decisions. Audio/video recording must be off by default with explicit, purpose-specific consent, retention limits and deletion. Career recommendations are exploratory, must disclose assumptions and source dates, and must not promise employment or earnings.

### F-32 — Critical: Student attendance and academic records require strict child-data governance
**Affected:** mod_81.

Verify institutional authority and guardian/learner rights for the applicable jurisdiction. Apply minimum-necessary collection, record-level access, auditable corrections/exports, retention limits and strict separation between self-reported/imported records and official institutional records. No public rankings, behavioural profiling or blanket guardian/staff access.

### F-33 — Critical: Health appointments must not imply clinical or booking completion
**Affected:** mod_82.

Minimise health details in notifications and calendar entries. Distinguish requested, pending, confirmed, cancelled, failed and unknown appointment states; only provider evidence can confirm a booking. Emergency symptoms must direct users to appropriate local emergency services rather than waiting for an appointment workflow. The module must not diagnose or recommend treatment.

### F-34 — Critical: Medical vault legacy structure and health-record access
**Affected:** mod_83.

The existing pilot uses the legacy compact template and needs a reviewed migration/equivalence map. Health documents require strong encryption, least-privilege access, explicit sharing consent, access/export audit, source provenance, retention/deletion propagation and safe account/device recovery. AI summaries must remain non-diagnostic and must not silently alter source records.

### F-35 — Critical: Vaccination schedules are jurisdiction- and person-specific
**Affected:** mod_84.

Display schedule jurisdiction, source, version/effective date and age/eligibility assumptions. Uncertain, catch-up or contraindication questions require clinician confirmation. Child profiles need verified authority and granular family permissions. Notifications must not expose unnecessary health information.

### F-36 — Critical: Health insurance claims must preserve evidence and policy context
**Affected:** mod_85.

Use the applicable policy wording/version, insurer, plan, dates and exclusions; distinguish user-entered, document-extracted and insurer-confirmed status. Preserve original documents and metadata, redact unrelated medical data, and never alter evidence, promise coverage/reimbursement or claim submission without provider confirmation.

### F-37 — High: Wellness tracking must avoid unsafe universal prescriptions
**Affected:** mod_86.

Water, exercise and wellness goals must be optional, user-controlled and adaptable to clinician restrictions, age, environment and individual circumstances. Do not provide universal hydration/exercise prescriptions, shame users, or use coercive streak mechanics. Clearly label estimates from devices and permit disconnection/deletion.

### F-38 — High: Crop planning recommendations require agronomic provenance
**Affected:** mod_87.

Crop/land plans must account for region, season, soil/crop stage and dated evidence. Clearly separate measured facts, farmer-entered estimates and advisory recommendations. No unsupported pesticide/fertiliser dosage, guaranteed yield or substitute for qualified local agronomic advice.

### F-39 — High: Irrigation guidance needs physical-safety and sensor-freshness boundaries
**Affected:** mod_88.

Show units, assumptions, observation timestamps and source freshness. Disconnected or stale sensors must never appear live. Avoid hazardous electrical, pump, well or machinery repair instructions; distinguish planning estimates from measured water availability and actual equipment control.

### F-40 — High: Farm labour records need worker rights and transparent corrections
**Affected:** mod_89.

Record worker-visible hours, task agreements, rates, accrued amounts, payments and disputes with attributable corrections. Distinguish agreed, accrued, paid and externally confirmed amounts. Require applicable labour-law review; prohibit hidden surveillance, coercive access and automatic wage deductions.

### F-41 — Critical: Agricultural insurance claims need evidence integrity and deadline accuracy
**Affected:** mod_90.

Preserve original photos, documents, timestamps and metadata; label farmer observations separately from verified loss assessments. Claim deadlines, eligibility and process must cite scheme/policy, jurisdiction and effective date. Do not alter evidence deceptively, infer insurer acceptance or promise claim outcomes. Any external submission/status must be separately confirmed.

## 4. Cross-cutting controls to carry forward

1. All imported, generated, self-reported and provider-confirmed data must remain distinguishable.
2. Health, child, worker, financial and insurance data require purpose limitation, least privilege, audit and retention/deletion controls.
3. Offline save, queued action, notification attempt and local status must never be represented as provider acceptance or completion.
4. External providers and content sources remain unapproved until identity, legal/terms, security, consent, sandbox and operational checks are evidenced.
5. AI Mitra must preserve module permissions, disclose uncertainty, require confirmation for consequential actions and avoid professional diagnosis, adjudication or guarantees.
6. Test plans should include role escalation, minors/guardian boundaries, stale sources, malformed imports, duplicate retries, concurrent edits, offline conflicts, notification privacy, deletion propagation and provider timeout/unknown states.
7. Use synthetic data for testing; no production health, child, worker, insurance or customer records in development fixtures.

## 5. Tracker and release disposition

- Existing provisional risk tiers for mod_76–mod_90 were consistent with the reviewed risks; no tracker risk edits were necessary.
- Specification status remains Drafting; owners remain unassigned.
- Module-specific WP-03 capability mappings remain pending except where separately reconciled.
- Release decisions remain Open. This review does not approve Stable Release inclusion.
- No formal domain, medical, insurance, agronomy, labour-law, security/privacy or accessibility approval is claimed.
- No implementation, provider integration, automated test execution, CI result or release readiness is claimed.

## 6. Required follow-up

1. Migrate mod_83 to the current template or approve a documented equivalence map.
2. Assign relevant domain and specialist reviewers, especially for mod_81–mod_85 and mod_90.
3. Complete module-specific capability/API/data-contract reconciliation.
4. Add source/version, consent, retention, correction and provider-confirmation test vectors.
5. Resolve ownership and release placement through the established decision process.

**Current disposition:** Batch 07 quality review recorded. All 15 specifications remain drafts pending formal review and approval.
