# WP-06 Catalogue-Wide Specification Quality Review — Batch 02

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-06 — Catalogue-wide specification quality and consistency review
- Batch: 02 — mod_01–mod_15
- Date: 2026-12-26
- Status: First detailed batch review recorded; formal specialist approval remains pending

## 1. Scope and method

Reviewed the canonical catalogue and template alongside all 15 specifications mod_01–mod_15. The review checked exact catalogue identity, document-control metadata, scope/exclusions, adjacent-module boundaries, functional requirements, workflow states, input/data classification, permissions, offline/sync, external-source provenance, AI Mitra boundaries, safety controls, acceptance criteria, open decisions and readiness statements.

This is a documentation review only. It does not establish that calculations, legal content, provider sources, user research or software behaviour have been independently validated.

## 2. Batch inventory

| Range | Modules | Result |
|---|---:|---|
| mod_01–mod_15 | 15 | All 15 specification files found and inspected |
| Canonical identity | 15 | Titles/IDs align with the catalogue names |
| Full canonical 17-section structure | 13 | Present in mod_02–mod_06 and mod_08–mod_15 |
| Legacy compact structure | 2 | mod_01 and mod_07 require canonical-template migration or explicit equivalence mapping |
| Metadata correction | 13 | Added explicit Exact catalogue name field to mod_02–mod_06 and mod_08–mod_15 |

## 3. Findings and disposition

| Finding | Severity | Modules | Observation and disposition |
|---|---|---|---|
| F-08 — Legacy template conformance gap | High | mod_01, mod_07 | These drafts use the earlier 11-section structure. They lack separately identifiable canonical sections for roles/permissions, external sources, capability dependencies, AI tool contract, threat table, observability, traceable acceptance IDs and release readiness. Migrate content into the canonical 17-section template or produce a reviewed equivalence map; do not fill sections with generic boilerplate. |
| F-09 — Canonical document-control metadata was incomplete | Medium | mod_02–mod_06, mod_08–mod_15 | The explicit “Exact catalogue name” field was absent even though headings and IDs aligned. Added the exact catalogue name from the master catalogue to all 13 affected drafts. |
| F-10 — Domain-specific calculation evidence needs stronger definition | High | mod_10–mod_15; also mod_07 | Acceptance criteria require independently reviewed synthetic test vectors, but the drafts do not yet contain complete module-specific golden datasets and formula/rule version evidence. Before approval, add representative, boundary, rounding, date/frequency, unit-conversion and negative test vectors with independently checked expected results. |
| F-11 — Specialist review is a release gate, not a documentation checkbox | Critical | mod_02–mod_05, mod_07–mod_15 | Banking/KYC and card blocking, legal drafting, police complaint drafting, tax/payroll, savings/investment illustrations, gold valuation and agronomy each have distinct harm and jurisdiction risks. Require named domain and security/privacy reviewers, plus legal/tax/agronomy or financial specialists where applicable. No draft is approved by this batch. |

## 4. Module-level consistency observations

### Identity, banking and urgent financial safety

- mod_02 excludes credential capture, account access and claims of bank-side completion. Institution-specific instructions require source and effective-date evidence.
- mod_03 separates an incident log and urgent checklist from actual card blocking or stop-payment. It requires official contact routes to be verified and records contact attempts as user-reported.
- Both need careful operational review of urgent guidance, anti-phishing safeguards and the reliability/freshness of official contact sources.

### Legal and public-authority drafting

- mod_04 correctly labels rent-agreement output as a draft and excludes legal advice, enforceability guarantees, signing and registration.
- mod_05 is a draft-preparation workflow, not a police submission or investigation service. Its final review must ensure the assistant never invents facts, allegations, dates or legal conclusions.
- Jurisdiction-specific templates and mandatory notices require source/version ownership and legal review.

### Employment and small-business records

- mod_06 should preserve factual accuracy and user review of CV claims; generated qualifications or employment history must never be invented.
- mod_07 already distinguishes a basic cash memo from a compliant tax invoice and excludes unapproved GST filing/e-invoice integrations. Its calculation, numbering, correction and tax-profile rules need a specialist review and canonical template migration.
- mod_08 includes customer-ledger privacy and harassment risks. Reminder content, recipient selection and delivery must remain user-controlled and lawful; no public shaming or coercive collection workflow.
- mod_09 separates salary statements from proof of payment and excludes unsupported statutory deductions. Payroll access, correction history and employee visibility need explicit role tests.

### Finance and agriculture calculations

- mod_10 uses deterministic scenario calculations and explicitly avoids lender recommendations or lender integrations.
- mod_11 correctly separates Post Office RD scheme calculations from SIP market-return illustrations. RD parameters need dated official source provenance; SIP assumptions must be user-entered and include downside/zero-return scenarios. The two products must not be collapsed into one formula.
- mod_12 must not imply GST compliance from a generic calculator. Tax treatment, rates, place-of-supply and invoice rules require current jurisdiction-specific expert review.
- mod_13 appropriately treats gold purity/value and lender terms as assumptions, not authenticated valuation or guaranteed offers.
- mod_14 distinguishes input-cost arithmetic from agronomic prescription. It must not turn user-entered fertiliser assumptions into unsafe dosage advice.
- mod_15 separates observed prices, user estimates and provider quotes and excludes sale execution or guaranteed mandi prices.

## 5. Corrections completed

1. Added explicit canonical catalogue-name metadata to mod_02–mod_06 and mod_08–mod_15.
2. Reconciled tracker provisional risk values for mod_12–mod_15 to match their respective specification metadata:
   - mod_12: R3 — High (provisional)
   - mod_13: R3 — High (provisional)
   - mod_14: R2 — Elevated (provisional)
   - mod_15: R3 — High (provisional)
3. Kept module-specific capability mappings pending and release decisions open.
4. No risk tier was promoted to final; no owner or reviewer was invented.

## 6. Required follow-up

- Migrate mod_01 and mod_07 to the canonical template, retaining their domain-specific details.
- Add numeric golden vectors and independent calculation review for calculator modules before implementation.
- Complete specialist reviews and source registers for all high-impact workflows.
- Reconcile module-specific use of the 38 shared capabilities and confirm required/optional/non-applicable status.
- Continue WP-06 with mod_16–mod_30.

## 7. Readiness statement

Batch 02 is complete as a first detailed documentation review of mod_01–mod_15. Two legacy drafts remain structurally non-conformant and are explicitly carried forward. All 15 specifications remain drafts; this batch does not approve any module, formula, legal content, provider, implementation, test execution or release. No application code, provider integration, CI run, issue or PR is claimed.
