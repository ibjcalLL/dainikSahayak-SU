# WP-07 — Module-to-Capability Traceability, Batch 08

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — 102 × 38 capability traceability
- Batch: 08
- Module scope: mod_71–mod_80
- Status: Proposed mapping for product/domain and architecture review; not approved

## 1. Classification rules

Each of the 38 shared capabilities is classified exactly once per module:
- **R — Required:** needed for the specified workflow or a mandatory platform-wide non-functional control.
- **O — Optional:** user-selected enhancement that does not block the core workflow.
- **C — Conditional:** applies only when a separately specified feature, permission, source, provider or approval gate is enabled.
- **N — Not applicable:** no justified module-specific consumption in the current draft.

Capability 05 document/PDF generation is distinct from capability 33 structured data import/export. Capability 09 local reminders are distinct from capability 27 remote push/SMS/email delivery. Capabilities 11 and 26 are payment-related adapters and do not authorise payments in bookkeeping, tax records, supplier management or sales dashboards. Capabilities 22–25 remain distinct verification, eSign, government and DigiLocker adapters; none is implied by a document or tax workflow.

## 2. Compact 38-capability mapping

| Module | Required (R) | Optional (O) | Conditional (C) | Not applicable (N) |
|---|---|---|---|---|
| mod_71 Bank Transaction & Account Book | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 31, 32, 35 | 06, 27, 33 | 05, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 38 |
| mod_72 Personal Income & Tax Record Manager | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 31, 32 | 05, 27, 33 | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 35, 38 |
| mod_73 Small Business Stock & Inventory Manager | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 19, 31, 32 | 09, 27, 33 | 05, 06, 07, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 35, 38 |
| mod_74 Supplier & Vendor Management | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 31, 32 | 05, 27, 33 | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 35, 38 |
| mod_75 Business Customer CRM | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 29, 31, 32 | 27, 33 | 05, 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 35, 38 |
| mod_76 Business Sales & Performance Dashboard | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 19, 30, 31, 32 | 27, 33 | 05, 06, 07, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 35, 38 |
| mod_77 Online Learning & Course Tracker | 02, 03, 09, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 30, 31, 32 | 05, 27, 33 | 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 35, 38 |
| mod_78 Competitive Exam Preparation Centre | 02, 03, 09, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 29, 31, 32 | 05, 27, 30, 33 | 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 35, 38 |
| mod_79 Interview Preparation Assistant | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 19, 29, 31, 32 | 07, 27, 33 | 05, 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 35, 38 |
| mod_80 Skill Development & Career Planner | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 20, 29, 30, 31, 32 | 09, 12, 27, 33, 35 | 05, 06, 08, 11, 14, 15, 21, 22, 23, 24, 25, 26, 28, 38 |

## 3. Module-specific rationale and conditions

### mod_71 — Bank Transaction & Account Book
Capabilities 02/03/10/16/17/18/34/36/37 are mandatory platform controls for private financial records. Search supports transaction review. OCR, remote notifications, structured imports/exports and risk signals are gated enhancements; statement imports require preview, confidence, duplicate review and retained source provenance. No bank credentials, OTPs, scraping, transfers or payment execution.

### mod_72 — Personal Income & Tax Record Manager
Private income/tax-year records require secure offline-capable storage, privacy controls, accessible multilingual workflows and recovery. Search is core to organising records. Document export, form autofill and structured import/export are conditional preparation aids only; no tax filing, authority representation, guaranteed liability calculation or official government integration is implied. Jurisdiction and tax-year rules require dated specialist validation.

### mod_73 — Small Business Stock & Inventory Manager
Stock/SKU and movement records require searchable, secure local records. Reorder reminders, remote delivery and structured import/export remain conditional on user opt-in; task automation and advanced fraud/risk detection are not justified. Stock movements remain user-confirmed; no automatic sale/payment inference, certified stock audit or guaranteed valuation.

### mod_74 — Supplier & Vendor Management
Supplier profiles, quotations, purchase requests and issue histories require search and scoped business access. Purchase-order document generation, remote notices and data exchange are conditional. Advanced fraud/risk detection is not justified by the current workflow; supplier accreditation, credit scoring, automated payment and unverified reputation ranking remain excluded. Delivery state is not proof of receipt.

### mod_75 — Business Customer CRM
Customer profiles and interaction history require search, privacy, role-scoped access and correction/audit trails. Remote messaging/notifications and structured import/export require separate consent and verified integrations. Advanced fraud/risk detection is not justified; no unsolicited messaging, family access inheritance, automated profiling or unsupported customer identity verification.

### mod_76 — Business Sales & Performance Dashboard
Sales summaries and performance indicators require searchable, attributable business data. Dashboard presentation and AI explanation are optional; remote alerts and data import/export are conditional. Task automation and advanced fraud/risk detection are not justified by a read-oriented dashboard. Calculations need documented definitions, currency/tax treatment, date windows and reconciliation; dashboard metrics are not certified accounts or proof of payment.

### mod_77 — Online Learning & Course Tracker
Course enrolment references, provider/course metadata and learner progress need secure records, search and local deadline reminders. Exportable progress reports, remote reminders and structured data exchange are conditional. Provider enrolment/certificate status requires source verification; learning history and any minor data require strict learner/guardian authority and purpose limitation.

### mod_78 — Competitive Exam Preparation Centre
Study plans, syllabus versions, practice records and exam deadlines require search and local reminders. AI question answering, speech and recommendations are optional; study-plan exports, remote notifications and data exchange are conditional. Voice-command navigation remains optional for accessibility. Syllabus and exam dates need dated official sources; prohibit leaked papers, cheating, impersonation and guaranteed outcomes.

### mod_79 — Interview Preparation Assistant
Practice prompts, user-supplied experience and feedback records require privacy controls and search. AI guidance and voice workflow are optional; speech processing, remote notifications and data exchange are conditional on explicit consent. No fabricated credentials, discriminatory scoring, covert recording or guaranteed job offers.

### mod_80 — Skill Development & Career Planner
User-described skills, goals and milestones require search and secure personal records. AI guidance, task automation and recommendations are optional; reminders, coarse location discovery, remote notices, import/export and risk signals are conditional. Do not infer protected traits, guarantee employment, diagnose aptitude or rank people for consequential decisions.

## 4. Cross-cutting interpretation

Capabilities 02, 03, 10, 16, 17, 18, 34, 36 and 37 are required platform baseline controls. Capability 13 is required where the module's core work depends on finding and reviewing records or current learning/career information. Capability 09 is required for exam/course deadlines where local reminder scheduling is a core workflow; elsewhere it remains conditional or not applicable. Remote delivery (27) is never equated with a scheduled local reminder or a successful notification. User-entered, imported, calculated, generated, externally sourced and provider-confirmed information must remain distinguishable.

Financial and business modules must preserve record provenance, role-specific permissions, attributable corrections, currency/unit/date semantics and export controls. No bank credential/OTP collection, account scraping, payment initiation, tax filing, supplier accreditation, credit scoring or certified accounting is authorised by these mappings. Education and career modules must apply age-appropriate privacy, source freshness, learner/guardian authority and non-discrimination safeguards.

## 5. Review and approval gates

- Product/domain owner review: Pending.
- Architecture/platform owner review: Pending.
- Security/privacy review: Pending; priority attention to mod_71 and mod_72 financial/tax records, mod_75 customer data and mod_77 learner records.
- Specialist review: Pending for statement parsing/reconciliation and banking data boundaries (mod_71); tax jurisdiction/year and statutory record distinctions (mod_72); stock valuation/movement semantics (mod_73); supplier procurement and delivery-state semantics (mod_74); customer-data protection and messaging consent (mod_75); sales metric definitions/reconciliation (mod_76); course-provider provenance and minor safeguards (mod_77); exam syllabus/date sources and academic integrity (mod_78); recording consent and employment fairness (mod_79); career recommendation transparency and non-discrimination (mod_80).
- Calculation golden vectors, source provenance, API/event contracts, offline behaviour and acceptance evidence: Pending.
- All mappings remain proposals, not approved implementation dependencies.

## 6. Acceptance checklist

- [x] All 38 capability IDs classified once for each of the 10 modules.
- [x] R/O/C/N partitions validated without overlap or omissions.
- [x] Local reminder scheduling separated from remote delivery.
- [x] Statement imports distinguished from bank access and payment execution.
- [x] Tax preparation distinguished from filing and official government integration.
- [x] Supplier/customer workflows distinguished from payment, accreditation and identity verification.
- [x] Learning and career records include learner privacy, source freshness and fairness gates.
- [ ] Product/domain owners review each mapping.
- [ ] Architecture owners approve capability contracts and ownership.
- [ ] Security/privacy and specialist reviewers approve relevant data flows.
- [ ] Golden vectors, source evidence, offline tests and acceptance evidence completed.

**Disposition:** Batch 08 is a complete proposed classification for mod_71–mod_80 only. It does not complete the 102 × 38 matrix, approve any capability, authorise external integrations, select Stable Release scope or establish implementation readiness.
