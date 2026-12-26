# WP-05 Module Specification Batch 03 Review

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-05 — Detailed module and platform implementation readiness
- Batch: 03
- Date: 2026-12-26
- Status: Draft review; formal specialist approval pending

## 1. Batch outcome

Eight detailed module drafts were created:

| Module | Exact catalogue name | Provisional risk |
|---|---|---|
| mod_12 | GST Tax & Shop Profit Margin Calculator | R3 — High |
| mod_13 | Gold Loan Value & Interest Estimator | R3 — High |
| mod_14 | Crop Fertilizer & Seed Cost Calculator | R2 — Elevated |
| mod_15 | Mandi Harvest Profit & Transport Calculator | R3 — High |
| mod_16 | Kisan Credit Card (KCC) Application Draft | R4 — Critical |
| mod_17 | Electricity Bill / Meter Complaint Draft | R2 — Elevated |
| mod_19 | Birth / Death Certificate Late Registration Request | R4 — Critical |
| mod_20 | Character / Domicile Certificate Application | R3 — High |

Risk tiers are provisional planning estimates. Final scoring requires the WP-02 rubric and named specialist reviewers.

## 2. Domain-specific controls

- mod_12: user-supplied GST rates are assumptions; current rates/classifications need authoritative dated sources. Tax arithmetic is not a filing or compliance determination. Margin and markup remain distinct.
- mod_13: gold purity and valuation are assumptions unless independently authenticated; lender terms and prices require source/date labels. No loan recommendation.
- mod_14: area, crop, unit and input-rate assumptions are visible. The calculator is not an agronomic prescription and must not generate hazardous application instructions.
- mod_15: mandi price, grade, deductions and transport cost retain source/date and estimate status; no guaranteed sale price.
- mod_16: no OTP/PIN/password/CVV collection, no fabricated landholding/income, no credit eligibility guarantee or unapproved bank submission.
- mod_17: arithmetic discrepancy is not proof of meter fault; no meter tampering, unsafe electrical guidance or false complaint-submission status.
- mod_19: civil-registration timelines and authority are jurisdiction- and event-date-specific; sensitive family/child data is minimised and official issuance is never claimed.
- mod_20: certificate requirements are source- and jurisdiction-dependent; no guarantee of eligibility, issuance or inferred background status.

## 3. Specification consistency

Each draft records purpose, scope/exclusions, functional requirements, workflow, inputs/validation, data classification, permissions, offline/sync behaviour, provider gates, shared capability areas, AI Mitra boundaries, UX/localisation, risks, acceptance criteria and readiness conditions.

The documents are planning specifications, not final legal/tax/agronomic opinions, approved API schemas, physical database designs or release decisions.

## 4. Tracker status

The master tracker now records 32 detailed module drafts across four batches. The eight modules in this batch are marked Drafting; owners are unassigned, risk tiers provisional, capability mappings pending and release decisions open.

No module specification is formally approved. No module has been implemented, tested or released through this work.

## 5. Required follow-up

1. Assign product/domain and engineering owners and specialist reviewers.
2. Obtain tax/accounting review for mod_12 and financial-domain review for mod_13.
3. Obtain qualified agricultural review for mod_14 and mod_15.
4. Obtain bank/security review for mod_16.
5. Obtain utility-provider/process review for mod_17.
6. Obtain civil-registration/legal and privacy review for mod_19 and mod_20.
7. Reconcile all eight modules against the 38 shared capabilities and WP-03 API/event standards.
8. Approve data retention, permissions, offline behaviour, UX/localisation and synthetic test vectors.
9. Record formal risk acceptance and release placement separately.

## 6. Batch disposition

**Disposition:** Eight drafts created, tracker updated and documentation indexed. Formal review remains pending. No provider is approved or connected; no external submission, test execution or implementation is asserted.
