# Module Specification Tracker — mod_01–mod_102

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-02 — Detailed module specification system
- Status: Specification files exist for all 102 modules; the per-module tracker records Drafting for all 102. WP-07 proposed R/O/C/N mapping coverage is recorded for all 102 modules (3,876 classifications); formal mapping review and all specialist approvals remain pending
- Source of truth: `docs/modules/01-master-service-module-catalogue.md`
- Governance: Preserve every module ID and exact catalogue name. Planning approval is not specification or release approval.

## Accountability

Dr. Patitpaban Pal is the accountable owner for every service module mod_01–mod_102, including product/domain direction, design authority, content/editorial ownership, change/edit authority and permission-governance ownership. Engineering delivery roles and independent specialist reviewers remain distinct and are not implicitly appointed by this ownership assignment.

## 1. Status definitions

| Status | Meaning |
|---|---|
| Not started | No detailed specification has been drafted |
| Drafting | Specification is being prepared |
| In review | Draft is ready for domain/product/security review |
| Changes requested | Review identified required revisions |
| Approved specification | Required reviewers approved the specification; not implementation approval |
| Implemented | Code exists and implementation evidence is linked |
| Tested | Required tests passed and evidence is linked |
| Released | Included in a specifically approved release and release evidence is linked |
| Blocked | A named dependency or decision prevents progress |

Do not skip status stages or infer one status from another. A specification marked Approved does not mean the module is implemented, tested or released.

## 2. Master tracker

The five WP-01 review groups indicate initial planning-level domain/risk coverage only. They do not mean that detailed module specifications have been written.

| ID | Exact catalogue name | WP-01 initial review | Specification status | Owner | Risk tier | Shared capability mapping | Release decision |
|---|---|---|---|---|---|---|---|
| mod_01 | Leave Application (School / Office) | Initial review complete | Drafting | Dr. Patitpaban Pal | R1 — Standard (provisional) | WP-07 Batch 01 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_02 | Bank KYC Update / Mobile Number Change | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 Batch 01 first-pass semantic review complete; independent owner/security/specialist approval pending | Open |
| mod_03 | Lost Cheque / ATM Card Block Request | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 Batch 01 first-pass semantic review complete; independent owner/security/specialist approval pending | Open |
| mod_04 | House / Shop Rent Agreement Draft | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave B first-pass semantic review complete; independent legal/security/privacy approval pending | Open |
| mod_05 | Lost Mobile / Document Police Complaint Draft | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave B first-pass semantic review complete; independent public-safety/legal/security/privacy approval pending | Open |
| mod_06 | Job Biodata / Resume Builder | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 01 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_07 | Cash Memo / GST-Ready Retail Bill | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave B first-pass semantic review complete; independent tax/accounting/security/privacy approval pending | Open |
| mod_08 | Customer Udhaar (Credit) Ledger & Reminder | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave B first-pass semantic review complete; independent accounting/consumer-rights/security/privacy approval pending | Open |
| mod_09 | Staff / Worker Monthly Salary Slip | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave B first-pass semantic review complete; independent payroll/accounting/legal/security/privacy approval pending | Open |
| mod_10 | Loan EMI & Total Interest Calculator | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-03 pilot mapping retained; WP-07 Batch 01 proposed R/O/C/N mapping complete; formal review pending | 02, 03, 10, 13, 17, 19; 05 conditional for PDF/report rendering |
| mod_11 | Post Office RD / SIP Savings Estimator | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave C first-pass semantic review complete; independent financial-domain/security/privacy approval pending | Open |
| mod_12 | GST Tax & Shop Profit Margin Calculator | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave C first-pass semantic review complete; independent tax/accounting/security/privacy approval pending | Open |
| mod_13 | Gold Loan Value & Interest Estimator | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave C first-pass semantic review complete; independent financial-domain/security/privacy approval pending | Open |
| mod_14 | Crop Fertilizer & Seed Cost Calculator | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 02 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_15 | Mandi Harvest Profit & Transport Calculator | Initial review complete | Functional prototype slice | Dr. Patitpaban Pal | R3 — High (provisional) | API estimate and dashboard form implemented; CI/device acceptance and independent agriculture/security/privacy approval pending; no persistence or live mandi feed | Open |
| mod_16 | Kisan Credit Card (KCC) Application Draft | Initial review complete | Functional prototype slice | Dr. Patitpaban Pal | R4 — Critical (provisional) | Bounded editable request-letter endpoint and dashboard form added; CI, device acceptance and independent banking/legal/security/privacy approval pending; no eligibility decision, persistence or bank submission | Open |
| mod_17 | Electricity Bill / Meter Complaint Draft | Initial review complete | Functional prototype slice | Dr. Patitpaban Pal | R2 — Elevated (provisional) | Bounded editable complaint draft API and dashboard form added; API CI, device acceptance and independent utility/security/privacy review pending; no provider verification, persistence or complaint submission | Open |
| mod_18 | Ration Card Member Add / Name Correction | Initial review complete | Functional prototype slice | Dr. Patitpaban Pal | R3 — High (provisional) | Separate add-member/name-correction editable draft journeys implemented; self-declared facts only; no eligibility, jurisdiction-verified checklist, persistence or official submission; independent West Bengal/public-distribution, legal, security, privacy and QA approval plus CI pending | Open |
| mod_19 | Birth / Death Certificate Late Registration Request | Initial review complete | Functional prototype slice | Dr. Patitpaban Pal | R4 — Critical (provisional) | Privacy-minimised birth/death request-for-guidance draft implemented; no jurisdictional checklist, deadline calculation, event verification, legal determination, persistence or official submission; domain specialist, privacy/security, accessibility, CI and release reviews pending | Open |
| mod_20 | Character / Domicile Certificate Application | Initial review complete | Functional prototype slice | Dr. Patitpaban Pal | R3 — High (provisional) | Character/domicile request-for-guidance draft and dashboard form implemented; no police/background check, residence verification, eligibility determination, jurisdiction-verified checklist, persistence or official submission; domain specialist, privacy/security, accessibility, CI and release reviews pending | Open |
| mod_21 | Name / Spelling Correction Affidavit Draft | Initial review complete | Functional prototype slice | Dr. Patitpaban Pal | R3 — High (provisional) | User-entered current/desired spelling request draft and dashboard form implemented; no sworn affidavit, notarisation, legal advice, identity verification, official record change, persistence or submission; legal/domain, privacy/security, accessibility, CI and release reviews pending | Open |
| mod_22 | School Transfer Certificate (TC) Request | Initial review complete | Functional prototype slice | Dr. Patitpaban Pal | R2 — Elevated (provisional) | Bounded editable request-draft API, dashboard form and API tests added; CI/device acceptance and independent education/privacy/security review pending; no school verification, persistence or submission | Open |
| mod_23 | School / College Fee Concession Application | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave D first-pass semantic review complete; independent education-domain/child-safety/privacy/security approval pending | Open |
| mod_24 | Medical Leave Application | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 03 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_25 | Employer No Objection Certificate (NOC) | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 03 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_26 | Job Resignation Letter | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 03 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_27 | Traditional Marriage Biodata Formatter | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave D first-pass semantic review complete; independent privacy/security/accessibility and anti-discrimination review pending | Open |
| mod_28 | Money Recovery / Cheque Bounce Reminder | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 Batch 03 first-pass semantic review complete; independent owner/security/specialist approval pending | Open |
| mod_29 | Aadhaar / PAN / Voter ID Helper | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave B first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_30 | Land Unit Converter & Mutation Draft | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave D first-pass semantic review complete; independent land/revenue-domain/legal/security/privacy approval pending | Open |
| mod_31 | Vehicle Sale NOC & RC Helper | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave F first-pass semantic review complete; independent vehicle/RTO/legal/security/privacy approval pending | Open |
| mod_32 | Old Age / Widow Pension Application | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave B first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_33 | Small Shop / Udyam MSME Helper | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave F first-pass semantic review complete; independent MSME/public-policy/tax/security/privacy approval pending | Open |
| mod_34 | Shop Offer & Festival WhatsApp Banner | Initial review complete | Drafting | Dr. Patitpaban Pal | R1 — Standard (provisional) | WP-07 Batch 04 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_35 | LPG Gas & Water Connection Helper | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave E first-pass semantic review complete; independent utility/safety/legal/security/privacy approval pending | Open |
| mod_36 | Income & Scholarship Certificate Draft | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave B first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_37 | Family Budget & Expense Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave E first-pass semantic review complete; independent finance-domain/security/privacy/accessibility approval pending | 02, 03, 08, 09, 10, 17; 33 conditional for supported import/export; 35 optional |
| mod_38 | Medicine & Health Reminder | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave E first-pass semantic review complete; independent clinical-safety/security/privacy/accessibility approval pending | 02, 03, 07, 08 optional, 09, 10, 16, 17; 27 conditional for approved remote channel delivery |
| mod_39 | Grocery & Household Shopping Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 04 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_40 | Family Calendar & Reminder Centre | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 04 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_41 | All-in-One Bill Reminder | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 05 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_42 | Government Scheme Discovery Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave E first-pass semantic review complete; independent public-policy/legal/privacy/accessibility approval pending | Open |
| mod_43 | Document Expiry & Renewal Reminder | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 05 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_44 | Public Grievance & Complaint Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave E first-pass semantic review complete; independent public-service/legal/security/privacy/accessibility approval pending | Open |
| mod_45 | Senior Citizen Assistance | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave F first-pass semantic review complete; independent ageing/accessibility/safeguarding/security/privacy approval pending | Open |
| mod_46 | Job Vacancy Finder | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave F first-pass semantic review complete; independent employment/fairness/security/privacy/accessibility approval pending | Open |
| mod_47 | Exam & Admit Card Reminder | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 05 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_48 | Student Study Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave F first-pass semantic review complete; independent education/child-safety/security/privacy/accessibility approval pending | Open |
| mod_49 | Online Application Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave J first-pass semantic review complete; independent domain, security/privacy and specialist approval pending | 02, 03, 04, 06, 17, 21; 22 and 24 conditional on authorised provider/agency approval |
| mod_50 | Translation & Letter Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 05 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_51 | OCR Document Reader | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave G first-pass semantic review complete; independent OCR/document-security/privacy/accessibility approval pending | Open |
| mod_52 | Voice Typing & Dictation | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave G first-pass semantic review complete; independent speech/privacy/security/accessibility approval pending | Open |
| mod_53 | Digital Safety Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave G first-pass semantic review complete; independent digital-safety/security/privacy approval pending | Open |
| mod_54 | Phone & Internet Troubleshooter | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 06 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_55 | Crop Disease Identification Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave B first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_56 | Weather & Rainfall Alert | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave G first-pass semantic review complete; independent meteorology/source-quality/privacy approval pending | Open |
| mod_57 | Seed & Fertilizer Market Comparison | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave G first-pass semantic review complete; independent agriculture/input-quality/market-source/security/privacy approval pending | Open |
| mod_58 | Farm Equipment Rental Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 06 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_59 | Dairy & Livestock Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave H first-pass semantic review complete; independent veterinary/agriculture, security/privacy and accessibility approval pending | Open |
| mod_60 | Farmer Marketplace | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave H first-pass semantic review complete; independent marketplace, payment/fraud, legal, security/privacy approval pending | Open |
| mod_61 | Fisheries & Poultry Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave H first-pass semantic review complete; independent fisheries/veterinary, agriculture, security/privacy approval pending | Open |
| mod_62 | Family Emergency Contact Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave H first-pass semantic review complete; independent emergency-operations, safeguarding, security/privacy approval pending | Open |
| mod_63 | Family Document Vault | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave B first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | 02, 03, 04 conditional, 06 conditional, 08, 10, 13, 17, 18, 36 |
| mod_64 | Household Maintenance Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 07 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_65 | Home Inventory Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 07 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_66 | Family Task & Responsibility Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 07 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_67 | Travel & Journey Planner | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave H first-pass semantic review complete; independent travel/source-quality, accessibility, security/privacy approval pending | Open |
| mod_68 | Personal Goal & Habit Tracker | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 07 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_69 | Birthday, Anniversary & Occasion Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 07 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_70 | Personal Loan & Debt Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave C first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_71 | Bank Transaction & Account Book | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave J first-pass semantic review complete; independent domain, security/privacy and specialist approval pending | 02, 03, 06 conditional, 10, 13, 17, 33, 35 optional |
| mod_72 | Personal Income & Tax Record Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave C first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_73 | Small Business Stock & Inventory Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave I first-pass semantic review complete; independent domain-specific, security/privacy and accessibility approval pending | Open |
| mod_74 | Supplier & Vendor Management | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave I first-pass semantic review complete; independent domain-specific, security/privacy and accessibility approval pending | Open |
| mod_75 | Business Customer CRM | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave I first-pass semantic review complete; independent domain-specific, security/privacy and accessibility approval pending | Open |
| mod_76 | Business Sales & Performance Dashboard | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave I first-pass semantic review complete; independent domain-specific, security/privacy and accessibility approval pending | Open |
| mod_77 | Online Learning & Course Tracker | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 08 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_78 | Competitive Exam Preparation Centre | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave I first-pass semantic review complete; independent domain-specific, security/privacy and accessibility approval pending | Open |
| mod_79 | Interview Preparation Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 08 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_80 | Skill Development & Career Planner | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 08 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_81 | Student Attendance & Academic Record Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave C first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_82 | Doctor Appointment & Visit Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave C first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_83 | Health Record & Medical Report Vault | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave C first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_84 | Family Health & Vaccination Tracker | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave C first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_85 | Health Insurance & Claim Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave C first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_86 | Fitness, Water & Wellness Tracker | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave J first-pass semantic review complete; independent domain, security/privacy and specialist approval pending | Open |
| mod_87 | Farm Land & Crop Planning Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave A first-pass semantic review complete; independent agronomy/security/privacy approval pending | Open |
| mod_88 | Irrigation & Water Management Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave J first-pass semantic review complete; independent domain, security/privacy and specialist approval pending | Open |
| mod_89 | Farm Labour & Work Management | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave J first-pass semantic review complete; independent domain, security/privacy and specialist approval pending | Open |
| mod_90 | Agricultural Insurance & Claim Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave C first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_91 | Farmer Cooperative & Group Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave A first-pass semantic review complete; independent cooperative-governance/security/privacy approval pending | Open |
| mod_92 | Government Application Status Tracker | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave A first-pass semantic review complete; independent public-service/legal/security/privacy approval pending | Open |
| mod_93 | RTI Application Drafting Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 Wave K final R3 High first-pass semantic review complete; independent specialist approval pending | Open |
| mod_94 | Consumer Rights & Complaint Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave A first-pass semantic review complete; independent consumer/legal/security/privacy approval pending | Open |
| mod_95 | Legal Notice & Reply Draft Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 R3 High Wave A first-pass semantic review complete; independent qualified legal/security/privacy approval pending | Open |
| mod_96 | Public Service Directory | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 Wave K final R3 High first-pass semantic review complete; independent specialist approval pending | Open |
| mod_97 | Email & Message Drafting Assistant | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 10 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_98 | Image & Document Editing Studio | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 Wave K final R3 High first-pass semantic review complete; independent specialist approval pending | Open |
| mod_99 | QR Code & Barcode Utility | Initial review complete | Drafting | Dr. Patitpaban Pal | R2 — Elevated (provisional) | WP-07 Batch 10 proposed R/O/C/N mapping complete; formal review pending | Open |
| mod_100 | Password & Digital Account Safety Manager | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave C first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | Open |
| mod_101 | Digital File Converter & Compressor | Initial review complete | Drafting | Dr. Patitpaban Pal | R3 — High (provisional) | WP-07 Wave K final R3 High first-pass semantic review complete; independent specialist approval pending | Open |
| mod_102 | Village-Specific Products & Artisan Marketplace | Initial review complete | Drafting | Dr. Patitpaban Pal | R4 — Critical (provisional) | WP-07 R4 Critical Wave C first-pass semantic review complete; independent domain/security/privacy/specialist approval pending | 02, 03, 12, 13, 17, 27, 31, 32, 35, 36, 38; 11 and 26 conditional |

## 3. Required tracker updates

For every module, maintain:
- Specification document path and version.
- Product/domain owner and engineering owner.
- Risk tier with rationale and specialist reviewer.
- Shared capability IDs and API/data dependencies.
- UX flow/screen references.
- Data classification and permission model.
- Offline action classification and sync contract.
- Acceptance-test IDs and evidence links.
- Open decisions, blockers and risk acceptances.
- Release tier decision and approval reference.

## 4. Governance rules

1. IDs and exact names are copied from the canonical catalogue and must not be changed here.
2. Owners must be assigned before a specification enters formal review.
3. Risk tier is assessed using the WP-02 rubric; do not guess it from module title alone.
4. Eight pilot mappings retain their WP-03 reconciliation history; all 102 modules now have proposed WP-07 R/O/C/N mappings. Formal product/domain, architecture, security/privacy and specialist review remains pending.
5. Stable Release, Advanced and Supreme Ultra placement remains open until WP-04 approval.
6. External integrations remain unapproved until provider eligibility and legal/security checks are evidenced.
7. Every material status change must link to review or implementation evidence.
