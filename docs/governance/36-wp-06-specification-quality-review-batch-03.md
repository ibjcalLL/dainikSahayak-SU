# WP-06 — Specification Quality Review, Batch 03

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-06 — Catalogue-wide specification quality review
- Batch: 03
- Scope: mod_16–mod_30 (15 module specifications)
- Review date: 2026-12-26
- Status: Documentation quality review completed; specialist and formal approvals remain pending
- Review basis: Canonical module catalogue, module specification template, module specification tracker and the 15 in-scope drafts

## 1. Executive summary

Reviewed all 15 specifications from mod_16 through mod_30 against the exact catalogue names, specification structure, scope boundaries, data sensitivity, permissions, offline behaviour, source/integration claims, AI Mitra constraints, acceptance criteria and open decisions.

Results:
- All 15 module IDs and exact names were checked against the canonical catalogue.
- 13 specifications use the current 17-section structure.
- mod_18 and mod_29 use the legacy 11-section compact structure and need a deliberate migration or an approved section-equivalence map. Do not add generic boilerplate merely to increase section count.
- 13 specifications were missing the explicit “Exact catalogue name” document-control field; that metadata has been added.
- Tracker provisional risk tiers were reconciled for mod_16, mod_17, mod_19 and mod_20.
- No specification was promoted to In review or Approved. No release decision, implementation, test execution or provider approval is implied.

## 2. Corrections applied

### 2.1 Canonical catalogue metadata

Added the exact catalogue-name document-control field to:
- mod_16 — Kisan Credit Card (KCC) Application Draft
- mod_17 — Electricity Bill / Meter Complaint Draft
- mod_19 — Birth / Death Certificate Late Registration Request
- mod_20 — Character / Domicile Certificate Application
- mod_21 — Name / Spelling Correction Affidavit Draft
- mod_22 — School Transfer Certificate (TC) Request
- mod_23 — School / College Fee Concession Application
- mod_24 — Medical Leave Application
- mod_25 — Employer No Objection Certificate (NOC)
- mod_26 — Job Resignation Letter
- mod_27 — Traditional Marriage Biodata Formatter
- mod_28 — Money Recovery / Cheque Bounce Reminder
- mod_30 — Land Unit Converter & Mutation Draft

mod_18 and mod_29 already contained the exact catalogue-name field.

### 2.2 Provisional tracker risk reconciliation

| Module | Provisional tier | Review rationale |
|---|---|---|
| mod_16 | R4 — Critical | Agricultural credit application preparation can involve sensitive financial, identity and landholding information and may be mistaken for eligibility or lending advice. |
| mod_17 | R2 — Elevated | Utility bill review and factual complaint drafting; unsafe electrical advice, meter tampering, payment and provider actions are explicitly outside scope. |
| mod_19 | R4 — Critical | Late birth/death registration involves highly sensitive vital-event and identity records, legal timelines and jurisdiction-specific authority processes. |
| mod_20 | R3 — High | Character/domicile application preparation involves identity and residence history and must not imply police clearance, legal status or certificate issuance. |

These are planning-level provisional tiers, not a formal risk acceptance. The WP-02 rubric and accountable specialist reviewers must confirm them.

## 3. Findings and required follow-up

### F-12 — Critical: KCC workflow must remain application preparation, not credit decisioning

mod_16 correctly excludes credit eligibility decisions, lender recommendations, bank submission, land-record verification and collection of banking credentials. Preserve these boundaries. Require banking/agricultural-credit specialist review of terminology, institution-specific requirements, applicant data minimisation and any future scheme/source material. Never collect OTP, PIN, password, CVV or full banking credentials. A prepared draft or checklist must not imply approval or sanction.

### F-13 — High: Utility complaint workflow must not become electrical troubleshooting

mod_17 is appropriately limited to bill arithmetic review and factual complaint preparation. Keep meter diagnosis, tampering guidance, unsafe electrical instructions, payment, disconnection/reconnection and provider submission out of scope unless separately designed and reviewed. Any provider contact details or complaint routes need source provenance, geography and verification dates.

### F-14 — Critical: Late civil registration needs jurisdiction- and event-date-specific validation

mod_19 must not present a generic checklist as universally applicable. Requirements can depend on jurisdiction, event date, delay period and competent registrar. Require civil-registration/legal specialist review and authoritative, versioned sources before displaying rules. No determination of event validity, registration, certificate issuance, affidavit/notarisation requirement or official submission may be claimed without competent-authority evidence.

### F-15 — High: Identity, affidavit and land-record assistance need explicit non-authoritative boundaries

- mod_20: no guarantee of character clearance, domicile status, police verification or certificate issuance.
- mod_21: an affidavit draft is not a notarised or legally accepted instrument; no legal advice, guarantee of acceptance or automatic record correction.
- mod_29: keep Aadhaar/PAN/Voter ID journeys separated; do not collect OTP, PIN, passwords, biometrics or full identity numbers. No proxy login, database lookup or unapproved identity-provider integration.
- mod_30: preserve original entered measurements and show units, region, conversion factor, source, effective date and precision. Conversion factors require independently reviewed regional golden vectors. Mutation draft is not title verification, survey, ownership determination or mutation approval.

### F-16 — High: Personal, education, health and financial dispute data require tighter purpose controls

- mod_22 and mod_23: minimise student/minor data; verify guardian or authorised-representative permissions. Fee-concession drafts must not invent household income, disability, caste, scholarship or other eligibility facts.
- mod_24: medical leave content may reveal health information. Collect only what the user chooses to disclose; do not infer a diagnosis or create a medical certificate.
- mod_25 and mod_26: distinguish an employee request or employer-reviewable template from an NOC or resignation accepted/issued by an employer. No invented signatures or legal determination of notice obligations.
- mod_27: marriage biodata is highly personal. Use voluntary field-level inclusion, no default public sharing, adult-controlled profile creation and special safeguards against coercive or discriminatory use.
- mod_28: keep reminders factual and non-threatening. No harassment, public shaming, coercive debt collection, legal notice issuance, cheque-validity determination or guaranteed recovery. Financial/dispute records need masked identifiers and restricted export/share.

### F-17 — Medium: Legacy compact specification structure remains

mod_18 and mod_29 use an 11-section legacy format, while the current template contains 17 sections. Map the existing content to the current structure and identify genuine gaps. Retain concise documents where an approved equivalence map demonstrates complete coverage; do not pad with empty or generic sections.

### F-18 — High: Domain-specific acceptance vectors and source evidence remain incomplete

Before implementation, prepare independent synthetic test vectors for:
- mod_16: KCC checklist branches, missing/contradictory applicant inputs and prohibition of credit decision claims.
- mod_17: bill arithmetic, units, rounding, missing meter/bill fields and stale provider contact information.
- mod_19/mod_20: jurisdiction, event/residence dates, incomplete records, unknown requirements and stale official sources.
- mod_21/mod_29: exact character preservation, identity-field masking, prohibited credential detection and export controls.
- mod_30: regional land-unit conversions, precision, rounding, invalid units and source-version changes.

Tests must include negative permissions, offline/stale states, language variants, corrections and safe failure. No tests are claimed as executed.

## 4. Module boundary checks

The review confirms these boundaries should be preserved:
- KCC draft is not a bank application submission or credit approval.
- Utility complaint draft is not a meter repair, electrical diagnosis or bill-payment service.
- Ration-card/civil/character/domicile assistance is not an official eligibility or certificate decision.
- Affidavit, school, employment and leave documents are drafts until the competent person or institution acts.
- Aadhaar/PAN/Voter ID helper is a safe guidance/checklist tool, not an identity authentication gateway.
- Land-unit conversion is a transparent calculation; mutation drafting does not establish title or change revenue records.
- AI Mitra must use the module's permissions, show draft/source limitations and obtain explicit confirmation for consequential sharing or export.

## 5. Status and governance

- All 15 reviewed specifications remain Drafting.
- Product/domain and engineering owners remain unassigned.
- Specialist, security/privacy, accessibility and legal reviews remain pending where applicable.
- Module-specific WP-03 capability/API mapping remains pending for these modules.
- Stable Release / Advanced / Supreme Ultra placement remains open.
- No external provider is approved by this review.
- No implementation issue, source code, workflow, test result or APK is created by this review.

## 6. Completion checklist

- [x] Verify module IDs and exact catalogue names for mod_16–mod_30.
- [x] Review all 15 drafts against scope, data, permissions, offline, integrations, AI Mitra and acceptance criteria.
- [x] Add missing exact catalogue-name metadata to 13 drafts.
- [x] Reconcile four pending provisional risk fields in the tracker.
- [x] Record structural and domain-specific follow-up findings.
- [ ] Migrate or equivalence-map legacy mod_18 and mod_29 structures.
- [ ] Complete specialist and independent security/privacy reviews.
- [ ] Reconcile module-specific capability/API mappings.
- [ ] Add reviewed test vectors and evidence before implementation.
- [ ] Record accountable owner decisions and release placement.

## 7. Review disposition

**Batch 03 quality review is complete as a documentation review only.** The 15 drafts remain unapproved. Proceed to WP-06 Batch 04 (mod_31–mod_45) while retaining the findings above in the cross-batch issue list.
