# WP-06 — Specification Quality Review, Batch 04

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-06 — Catalogue-wide specification quality review
- Batch: 04
- Scope: mod_31–mod_45 (15 module specifications)
- Review date: 2026-12-26
- Status: Documentation quality review completed; specialist and formal approvals remain pending
- Review basis: Canonical module catalogue, module specification template, module specification tracker and all 15 in-scope drafts

## 1. Executive summary

Reviewed all 15 specifications from mod_31 through mod_45 against canonical IDs/names, structure, scope, sensitive data, permissions, offline/sync behaviour, provider/source claims, AI Mitra boundaries, acceptance criteria and open decisions.

Results:
- All 15 IDs and names were checked against the canonical catalogue.
- 14 specifications were missing the explicit “Exact catalogue name” document-control field; this field has been added to those 14 files. mod_42 already contained it.
- 14 specifications use the current 17-section structure.
- mod_42 uses the legacy 11-section compact structure and requires deliberate migration or an approved section-equivalence map. Do not pad it with generic boilerplate.
- Tracker provisional risk tiers were already populated for all 15 modules; no unsupported risk-tier changes were made.
- All specifications remain drafts. This review does not constitute specialist approval, legal clearance, implementation or Stable Release selection.

## 2. Corrections applied

Added the exact catalogue-name field to:
- mod_31 — Vehicle Sale NOC & RC Helper
- mod_32 — Old Age / Widow Pension Application
- mod_33 — Small Shop / Udyam MSME Helper
- mod_34 — Shop Offer & Festival WhatsApp Banner
- mod_35 — LPG Gas & Water Connection Helper
- mod_36 — Income & Scholarship Certificate Draft
- mod_37 — Family Budget & Expense Manager
- mod_38 — Medicine & Health Reminder
- mod_39 — Grocery & Household Shopping Manager
- mod_40 — Family Calendar & Reminder Centre
- mod_41 — All-in-One Bill Reminder
- mod_43 — Document Expiry & Renewal Reminder
- mod_44 — Public Grievance & Complaint Assistant
- mod_45 — Senior Citizen Assistance

mod_42 already had exact catalogue-name metadata.

## 3. Findings and required follow-up

### F-19 — Critical: Welfare and scholarship information must be current, jurisdiction-specific and non-adjudicative

mod_32, mod_36 and mod_42 deal with pension, income/scholarship and public-scheme information. Preserve the distinction between possible relevance, user-supplied facts, an application draft and an official eligibility/benefit decision. Every scheme rule needs an authoritative source, jurisdiction, effective period, last-verified timestamp and expiry/supersession handling. Stale or uncertain rules must be clearly marked or suppressed. Do not promise entitlement, benefit amount, approval, deadline extension or payment. Specialist review is required for welfare administration, privacy and applicable legal requirements.

### F-20 — High: Identity and vehicle-transfer preparation must not imply official record changes

- mod_31 may prepare a sale/NOC/RC transfer checklist and draft only. It must not claim that ownership transferred, a hypothecation was cleared, an RTO NOC was issued or RC records were updated. Mask vehicle/identity identifiers and restrict exports. Any future transport-authority integration requires verified provider eligibility and an attributable receipt.
- mod_33 may explain Udyam/MSME preparation and link to verified official information. It must not register an enterprise, certify MSME status, determine statutory eligibility or guarantee benefits. Review current official terminology, data handling and anti-agent/fee-fraud warnings.

### F-21 — High: LPG and water connection guidance requires explicit emergency and provider boundaries

mod_35 is a connection/request-preparation assistant, not a gas-safety diagnostic or emergency dispatch service. If a user reports a suspected gas leak or immediate danger, the experience must stop ordinary application guidance and direct the user to current official emergency instructions and local emergency/provider channels. Never provide DIY repair, ignition/electrical switching or unsafe troubleshooting steps. Provider contact data must carry jurisdiction and verification date. Do not book/refill, pay, alter an account or promise a connection.

### F-22 — Critical: Income and scholarship workflows need strict truthfulness and minor safeguards

mod_36 must keep self-declared income, supporting evidence, calculated summaries and an authority-issued income certificate as distinct concepts. Do not fabricate household income, caste/category, disability, residence, school enrolment or other eligibility facts. Student/minor data requires guardian-authority checks, minimum collection, restricted sharing and careful retention. Scholarship discovery is not an award or entitlement decision.

### F-23 — Critical: Medicine reminders must not become clinical advice or a source of false adherence claims

mod_38 is limited to user/clinician-supplied schedules and reminder/event recording. No diagnosis, prescribing, dose calculation, interaction checking, treatment changes or emergency monitoring. A scheduled or delivered notification does not prove that medicine was taken; a tap must not be treated as ingestion. Missed, delayed, suppressed or unavailable notifications must be represented honestly. Caregiver sharing requires explicit, scoped, revocable consent. Require clinical-safety, privacy and accessibility review.

### F-24 — High: Family financial records and shopping lists need granular sharing and conflict controls

- mod_37: household membership must not grant automatic access to budgets or transactions. Adult invitations, contributor roles, revocation, audit, concurrent edits, export and deletion must be tested. Do not silently merge imported records or treat imported data as a verified bank balance.
- mod_39: shared list access must be scoped; prices, stock and expiry information are user-entered or source-labelled estimates unless verified. No automatic purchase/payment or food-safety determination. Test concurrent edits and offline conflict resolution.

### F-25 — High: Reminder systems must distinguish scheduled, attempted, delivered and acknowledged

mod_40, mod_41 and mod_43 rely on reminders. A locally scheduled reminder is not proof of delivery, reading, payment or renewal. Model device permissions, OS scheduling limits, timezone changes, daylight-saving transitions where applicable, recurrence edits, duplicate delivery, reboot/reinstall and offline states. Bill reminders must not initiate payments or claim settlement without a verified receipt. Document reminders must not authenticate documents or guarantee renewal.

### F-26 — High: Public grievance drafting needs factuality, privacy and anti-retaliation safeguards

mod_44 must preserve user-supplied facts, distinguish allegations from verified facts, avoid invented names/dates/evidence and use respectful, non-threatening language. No impersonation, doxxing, harassment, public shaming, adjudication, legal outcome guarantee or unapproved submission. Verify the official channel, jurisdiction, complaint scope and source freshness; allow the user to review, correct and remove sensitive attachments before sharing.

### F-27 — High: Senior-citizen support must preserve autonomy and prevent coercive delegation

mod_45 must make the older adult the decision-maker wherever possible. Trusted-contact access is optional, purpose-specific, least-privilege, visible and revocable; family relationship alone is not authority. Include safeguards for coercion, financial exploitation, impersonation and unauthorised disclosure. Accessibility shortcuts must not bypass authentication or consent. The module must not claim emergency dispatch, medical monitoring or automatic consent. Test large-text, screen-reader, voice, low-literacy and assisted-use flows without reducing privacy.

### F-28 — Medium: Legacy structure and acceptance evidence remain open

mod_42 uses the legacy compact structure. Map its existing content to the current 17-section template and document any genuine gaps, or retain it only with a reviewed equivalence map. Across this batch, create synthetic acceptance vectors for scheme-source expiry, eligibility unknowns, guardian permissions, vehicle identifier masking, bill/reminder delivery states, timezone/recurrence transitions, offline concurrent edits, revocation, emergency-language routing and false/unsupported grievance claims. These tests are required before implementation; no tests are claimed as executed.

## 4. Module boundary checks

Preserve the following distinctions:
- Vehicle sale checklist/NOC draft is not an official ownership transfer or RC update.
- Pension, Udyam and scholarship guidance is not an authority decision or guaranteed benefit.
- Promotional banner generation is not proof of offer validity, retailer authorisation or WhatsApp delivery; external sharing is user-initiated and must be previewed.
- LPG/water request preparation is not booking, payment, emergency response or technical repair.
- Household budget data is not a bank balance or tax advice.
- Medicine reminder state is not clinical adherence evidence.
- Grocery prices and availability are not guaranteed.
- Calendar/bill/document reminders do not prove delivery, payment, authenticity or renewal.
- Grievance preparation does not establish allegations or guarantee adjudication.
- Senior assistance does not transfer decision-making authority to a caregiver.
- AI Mitra must inherit each module's permissions, disclose uncertainty and obtain confirmation before consequential sharing/export.

## 5. Status and governance

- All 15 specifications remain Drafting.
- Product/domain and engineering owners remain unassigned.
- Specialist, security/privacy, clinical, accessibility and legal reviews remain pending where applicable.
- Module-specific WP-03 capability/API mapping remains pending except for existing pilot mappings in mod_37 and mod_38.
- Stable Release / Advanced / Supreme Ultra placement remains open.
- No provider is approved by this review.
- No implementation issue, source code, CI workflow, test execution or APK is created by this review.

## 6. Completion checklist

- [x] Verify canonical IDs and exact names for mod_31–mod_45.
- [x] Review all 15 drafts against scope, data, permissions, offline, integrations, AI Mitra and acceptance criteria.
- [x] Add missing exact catalogue-name metadata to 14 specifications.
- [x] Confirm tracker risk fields are populated; no speculative changes made.
- [x] Record domain-specific findings and test-evidence requirements.
- [ ] Migrate or equivalence-map legacy mod_42 structure.
- [ ] Complete specialist and independent security/privacy/accessibility reviews.
- [ ] Reconcile module-specific capability/API mappings.
- [ ] Add reviewed test vectors and evidence before implementation.
- [ ] Record accountable owner decisions and release placement.

## 7. Review disposition

**Batch 04 quality review is complete as a documentation review only.** All 15 drafts remain unapproved. Proceed to WP-06 Batch 05 (mod_46–mod_60) while retaining the findings above in the cross-batch issue list.
