# WP-01 — Catalogue Validation: Baseline and Review Group 01

- **Status:** Catalogue integrity check completed; functional/domain validation in progress
- **Review date:** 2026-12-26
- **Scope:** Canonical module catalogue mod_01–mod_102; detailed first review group mod_01–mod_20
- **Source of truth:** `docs/modules/01-master-service-module-catalogue.md`
- **Important:** This is a documentation-level validation. It is not legal clearance, provider approval, implementation, testing or Stable Release approval.

## 1. Executive result

A structured check of the current canonical catalogue found:

| Integrity check | Result |
|---|---:|
| Catalogue entries parsed | 102 |
| Expected IDs present | 102 / 102 |
| Unique IDs | 102 |
| Unique names | 102 |
| Duplicate IDs | 0 |
| Duplicate names | 0 |
| Missing IDs in mod_01–mod_102 | 0 |

**Disposition:** Pass for catalogue structure and identifier integrity. Functional completeness, overlap resolution, domain accuracy, dependency mapping and release readiness remain open.

## 2. Validation boundaries

The integrity check confirms that the current Markdown catalogue contains one row for each expected ID and no duplicate names. It does not prove that each module is sufficiently scoped, feasible, legally permissible, safe, non-overlapping or ready to build.

Preserve every approved module ID and exact catalogue name. Corrections to scope descriptions may be proposed, but do not rename, merge, delete or renumber an approved module without explicit governance approval.

## 3. Review group 01 — mod_01 to mod_20

| ID | Exact catalogue name | Initial review focus | Preliminary status |
|---|---|---|---|
| mod_01 | Leave Application (School / Office) | Distinguish draft generation from actual institutional submission; templates and recipient context | Review required |
| mod_02 | Bank KYC Update / Mobile Number Change | Bank-specific process guidance; identity data minimisation; no claim of bank-side change without confirmation | High-sensitivity review |
| mod_03 | Lost Cheque / ATM Card Block Request | Urgent provider contact guidance; distinguish instructions/draft from verified block completion | High-sensitivity review |
| mod_04 | House / Shop Rent Agreement Draft | Jurisdiction-specific template limits, parties, clauses and legal review disclaimer | Legal review required |
| mod_05 | Lost Mobile / Document Police Complaint Draft | Separate complaint drafting from police filing; sensitive identity/location information | High-sensitivity review |
| mod_06 | Job Biodata / Resume Builder | Personal data handling, editable templates, export and user-controlled sharing | Review required |
| mod_07 | Cash Memo / GST-Ready Retail Bill | Tax-rule accuracy, invoice fields, applicability and versioned jurisdictional rules | Tax/provider review required |
| mod_08 | Customer Udhaar (Credit) Ledger & Reminder | Customer consent, access control, correction history and respectful reminder practices | Privacy review required |
| mod_09 | Staff / Worker Monthly Salary Slip | Employer authority, payroll data confidentiality, calculation accuracy and audit trail | High-sensitivity review |
| mod_10 | Loan EMI & Total Interest Calculator | Transparent assumptions, rate/tenure inputs, rounding and estimate-only disclosure | Calculation specification required |
| mod_11 | Post Office RD / SIP Savings Estimator | Separate product assumptions; rates and returns may change; no guaranteed-return language | Financial-content review |
| mod_12 | GST Tax & Shop Profit Margin Calculator | Separate tax calculation from business margin; configurable rates and effective dates | Tax-rule review required |
| mod_13 | Gold Loan Value & Interest Estimator | Explicit valuation, purity, lender and rate assumptions; estimate-only status | Financial-content review |
| mod_14 | Crop Fertilizer & Seed Cost Calculator | Crop/area/unit inputs, regional assumptions and user-editable price data | Agriculture review |
| mod_15 | Mandi Harvest Profit & Transport Calculator | Quantity, grade, price source, fees and transport assumptions; stale-price warning | Agriculture/data-source review |
| mod_16 | Kisan Credit Card (KCC) Application Draft | Eligibility guidance versus official approval; document checklist and authorised channel | Government/financial review |
| mod_17 | Electricity Bill / Meter Complaint Draft | Utility-specific complaint details; drafting versus actual submission/status | Provider workflow review |
| mod_18 | Ration Card Member Add / Name Correction | State-specific process variation, family data protection and official submission boundary | Government/privacy review |
| mod_19 | Birth / Death Certificate Late Registration Request | State/local authority rules, evidence checklist and legal time-limit variation | Legal/government review |
| mod_20 | Character / Domicile Certificate Application | Issuing-authority and jurisdiction differences; avoid representing a draft as a certificate | Government workflow review |

## 4. Cross-cutting requirements for this group

1. **Draft versus submission:** A generated letter, form or checklist is not an application submission. Display submission status only when an authorised provider confirms it.
2. **Jurisdiction and rule dates:** Government, tax, utility and legal workflows must identify applicable jurisdiction and effective date. Avoid hard-coded assumptions presented as universal.
3. **Sensitive data:** Bank, identity, household, employee and customer information needs data minimisation, purpose limitation, access controls, retention and deletion rules.
4. **Financial estimates:** Calculators must show inputs, assumptions, formula/version and estimate limitations. They must not promise a lender, investment or market outcome.
5. **Audit and correction:** Important user edits and externally consequential actions need traceable history, without exposing private content to unauthorised administrators.
6. **Offline truthfulness:** Drafting and local calculations may be offline where supported; live rates, official submission, verification and provider status require connectivity and an eligible provider.
7. **Language and accessibility:** Each workflow needs reviewed Bengali, Banglish, Hindi, Hinglish and English content, plus accessible labels, error messages and readable exports.
8. **AI Mitra boundary:** AI Mitra may explain, navigate and help prepare information, but module permissions, validation and explicit confirmations remain authoritative.

## 5. Required module specification record

For every module, create a record containing:

- Stable module ID and exact catalogue name.
- Purpose, target users, user stories and non-goals.
- Primary workflows, inputs, outputs and state transitions.
- Data inventory, classification, owner and retention.
- Roles, permissions, consent and audit events.
- Online/offline tier and sync/conflict behaviour.
- External providers, jurisdiction, eligibility and fallback.
- Shared capability dependencies.
- AI Mitra assistance boundaries.
- Accessibility and localisation acceptance criteria.
- Abuse cases, security controls and failure recovery.
- Unit, integration, end-to-end and manual acceptance tests.
- Proposed release tier, owner and approval evidence.

## 6. Open questions to resolve before implementation

- Which official sources and rule versions govern tax, banking, utility and government workflows?
- Which actions can only be drafted, and which may be submitted through a verified authorised integration?
- What user roles can create, view, export, correct and delete business or family records?
- Which calculations require independent domain review and test vectors?
- Which modules need local-only mode, encrypted offline storage or online-only operation?
- What evidence is required to mark an external workflow as submitted, accepted, rejected or completed?

## 7. Group 01 disposition

- Catalogue ID/name integrity: **Passed**.
- Functional specification completeness: **Not yet assessed in full**.
- Domain/legal/provider validation: **Open**.
- Security and privacy review: **Required by module risk**.
- Offline classification: **To be specified per module**.
- Stable Release inclusion: **Not decided**.
- Implementation readiness: **Not ready for approval on this review alone**.

## 8. Next validation group

Continue with **mod_21–mod_40**, preserving the same checks and explicitly recording overlap, sensitive-data exposure, external dependencies, offline feasibility and acceptance evidence.
