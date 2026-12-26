# WP-07 R3 High Semantic Review — Wave E

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — Module-to-capability semantic review
- Scope: mod_35, mod_37, mod_38, mod_42 and mod_44
- Review type: First-pass semantic comparison of current module drafts, current workflow scope and proposed 38-capability classifications
- Status: Draft review evidence; independent approval remains pending
- Date: 2026-12-26

## 1. Review method

For each module, the current in-scope workflows and explicit exclusions were compared with each capability classified Required, Optional or Conditional. A capability was changed to Not applicable only where the current draft did not establish a consuming workflow. Not applicable is scoped to the current draft and may be revisited through a documented scope change. The review does not approve providers, APIs, release inclusion or implementation.

## 2. Findings and mapping dispositions

### mod_35 — LPG Gas & Water Connection Helper

The draft supports connection guidance, application/checklist preparation and non-emergency request drafting. It explicitly excludes booking/refill, account changes, payments and provider transactions. OCR, reminder scheduling, form autofill, authenticity verification, government/provider gateway, DigiLocker, remote notification delivery and fraud detection are not specified as consuming workflows.

- Proposed changes: capabilities 06, 09, 21, 22, 24, 25 and 27: Conditional → Not applicable; capability 35: Optional → Not applicable.
- Capability 05 remains Required for user-requested document output.
- Safety boundary retained: no gas/electrical/plumbing repair instructions; emergencies go to official emergency/provider channels.
- Finding: **WP07-R120 (Open)** — proposed adapters and reminder/OCR/fraud capabilities exceed the documented connection-guidance and draft workflow.

### mod_37 — Family Budget & Expense Manager

The current pilot specification explicitly supports local budget records, recurring budget-review reminders, optional granular household sharing, and separately scoped supported statement import/export. It excludes bank access by default, payment initiation, credit decisions and tax advice.

- No R/O/C/N classification changes were required in this wave.
- Capability 08 remains Conditional for explicit household access grants; 09 remains Required for local budget-review reminders; 30 remains Optional for user-reviewed recommendations; 33 remains Conditional for supported structured import/export.
- Capabilities 11 and 26 remain Not applicable under the existing mapping because payment initiation/UPI adapter use are excluded.
- Finding: **WP07-R121 (Open)** — mapping is consistent with the present draft, but financial-domain, privacy and security review must verify import provenance, family access and AI processing boundaries before approval.

### mod_38 — Medicine & Health Reminder

The draft supports user-entered or user-transcribed clinician instructions, local reminder scheduling and dose-event logging. It does not define prescription-image OCR. Caregiver grants and remote push/SMS delivery remain explicitly conditional.

- Proposed change: capability 06: Conditional → Not applicable.
- Capabilities 08 and 27 remain Conditional; capability 09 remains Required.
- Finding: **WP07-R122 (Open)** — OCR is not justified by the current reminder workflow; no inference from an image or medical instruction is authorised.

### mod_42 — Government Scheme Discovery Assistant

The draft supports source-linked scheme discovery, jurisdiction/category filtering, possible-relevance explanations, saving/comparison and checklists. It excludes application filing, restricted database access, official eligibility adjudication and benefit guarantees. Official source links are not government gateway calls; checklists are not autofill or authenticity verification.

- Proposed changes: capabilities 06, 21, 22, 24, 25, 27, 33 and 35: Conditional → Not applicable.
- Capability 12 remains Conditional for location-aware/jurisdictional discovery.
- Finding: **WP07-R123 (Open)** — OCR, autofill, verification, government/DigiLocker adapters, remote delivery, structured data exchange and fraud scoring are not supported by the current discovery scope.

### mod_44 — Public Grievance & Complaint Assistant

The draft supports factual complaint organisation, user-reviewed drafting, evidence checklists and official-channel guidance. It does not approve portal submission or provider integration. The reference to user-configured reminder settings supports local reminder scheduling only, not remote channel delivery.

- Proposed changes: capabilities 06, 21, 22, 24, 25, 27, 33 and 35: Conditional → Not applicable.
- Capability 09 remains Conditional for user-configured local deadline/reminder scheduling.
- Finding: **WP07-R124 (Open)** — adapter, OCR, structured exchange and risk-detection classifications exceed the current complaint-drafting workflow; a user-supplied attachment is not an authenticity check.

## 3. Files updated

- Five module specifications: mod_35, mod_37, mod_38, mod_42 and mod_44.
- Mapping batch 04: mod_35.
- Mapping batch 05: mod_42 and mod_44.
- Capability-to-module matrix: consumer lists reconciled for capabilities 09, 21, 24, 27 and 35.
- Module specification tracker: all five rows now record Wave E first-pass review and outstanding independent approval.
- Consolidated remediation register: WP07-R120–R124 added as Open findings.

## 4. Structural and governance checks

- Each reviewed module row must retain exactly 38 unique capability IDs, with no overlap or omission across R/O/C/N.
- mod_37 was reviewed and retained without classification changes.
- All mappings remain proposed; first-pass semantic review is not independent approval.
- All five specifications remain Drafting; owners are unassigned and final risk tiers remain provisional.
- WP07-R005 remains Open pending independent review and evidence acceptance.
- No provider integration, implementation, test execution, Stable Release inclusion or APK readiness is claimed.

## 5. Required next gates

1. Independent domain/product review of each classification and its workflow boundaries.
2. Security/privacy review, including household sharing, health information, grievance allegations and utility consumer identifiers.
3. Specialist review: utility safety; finance/accounting; clinical safety; public policy; public grievance/legal procedure.
4. Approve versioned API/data contracts and source/freshness policies where applicable.
5. Build synthetic test vectors and obtain evidence before any implementation/release decision.

**Disposition:** Wave E first-pass semantic review recorded. All five findings remain Open; WP07-R005 remains Open.