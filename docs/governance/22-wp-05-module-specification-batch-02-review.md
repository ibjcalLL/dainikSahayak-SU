# WP-05 Module Specification Batch 02 Review

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-05 — Detailed module and platform implementation readiness
- Batch: 02
- Date: 2026-12-26
- Status: Draft review; formal domain/security approval pending

## 1. Batch outcome

Eight module-specific draft specifications were added:

| Module | Exact catalogue name | Provisional risk |
|---|---|---|
| mod_02 | Bank KYC Update / Mobile Number Change | R4 — Critical |
| mod_03 | Lost Cheque / ATM Card Block Request | R4 — Critical |
| mod_04 | House / Shop Rent Agreement Draft | R3 — High |
| mod_05 | Lost Mobile / Document Police Complaint Draft | R3 — High |
| mod_06 | Job Biodata / Resume Builder | R2 — Elevated |
| mod_08 | Customer Udhaar (Credit) Ledger & Reminder | R3 — High |
| mod_09 | Staff / Worker Monthly Salary Slip | R3 — High |
| mod_11 | Post Office RD / SIP Savings Estimator | R3 — High |

Risk tiers are planning estimates only. The WP-02 rubric and named specialist review must determine final tiers.

## 2. Principal safety boundaries

- mod_02 and mod_03 must never collect OTPs, PINs, passwords, CVVs, biometric templates or unrestricted bank credentials.
- mod_03 may prepare urgent contact guidance and incident notes; it cannot claim a card or cheque is blocked without bank confirmation.
- mod_04 creates an editable legal draft, not legal advice, a guarantee of enforceability or a registered agreement.
- mod_05 preserves user-stated facts and uncertainty; no invented allegations, suspect, evidence or filing status.
- mod_06 must not fabricate qualifications, employment, dates or achievements.
- mod_08 uses auditable credit/repayment records; reminders require exact recipient/message review and must remain respectful.
- mod_09 distinguishes salary statement from payment confirmation and does not invent statutory deductions or claim payroll compliance.
- mod_11 separates post-office recurring-deposit parameters from uncertain SIP return illustrations; no guaranteed return or investment recommendation.

## 3. Quality and consistency review

All eight drafts include:
- Purpose, scope and exclusions.
- Functional requirements and user journey.
- Candidate inputs and validation.
- Data classification and permission boundaries.
- Offline/sync expectations and recovery.
- External dependency status and provider gates.
- AI Mitra boundaries.
- Accessibility/localisation expectations.
- Risk controls and proposed acceptance criteria.
- Readiness, open decisions and release disclaimer.

The drafts use a consistent module specification structure. They are intentionally not treated as final API schemas, physical database designs, legal opinions or approved release scope.

## 4. Tracker and progress

The master tracker now records 24 detailed drafts across three batches: the eight original WP-02 pilots, WP-05 Batch 01 and WP-05 Batch 02. All eight modules in this batch are marked Drafting, with owners unassigned, provisional risks, capability mapping pending and release decision open.

No specification is formally approved. No module has been implemented, tested or released by this work.

## 5. Required follow-up

1. Assign product/domain and engineering owners.
2. Obtain bank-security, legal, accounting/payroll and financial-domain specialist review as relevant.
3. Reconcile each module against the 38 shared capabilities and WP-03 API/event standards.
4. Confirm data retention, privacy basis, permissions and audit needs.
5. Define synthetic boundary fixtures and independently reviewed calculation/document test vectors.
6. Approve Android/web UX and Bengali, Banglish, Hindi, Hinglish and English terminology.
7. Record formal disposition and release decision separately from specification status.

## 6. Batch disposition

**Disposition:** Drafts created and tracker updated. Formal review pending. No external provider is approved, no integration is claimed, and no implementation or test execution is asserted.
