# WP-07 — Module-to-Capability Traceability, Batch 01

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — 102 × 38 capability traceability
- Batch: 01
- Module scope: mod_01–mod_10
- Source: canonical 38-capability register, current module specifications and WP-03 capability-to-module matrix
- Status: Proposed mapping for product/domain and architecture review; not approved

## 1. Purpose and classification

This batch records a complete disposition for each of the 38 shared platform capabilities for modules mod_01–mod_10. Each capability is classified exactly once per module:

- **R — Required:** needed for the specified baseline workflow or a platform-wide mandatory non-functional control.
- **O — Optional:** may be offered as a user-selected enhancement without blocking the core workflow.
- **C — Conditional:** only applies if a separately specified feature, source, provider, permission or approval gate is enabled.
- **N — Not applicable:** no module-specific consumption is justified by the current draft.

The capability register remains authoritative for exact capability names and platform ownership. A Required classification for a platform-wide control (for example accessibility, privacy, backup or monitoring) does not mean the module owns or independently implements that platform service. PDF/document export (capability 05) is distinct from structured data import/export (capability 33). Reminder scheduling (09) is distinct from remote notification delivery (27). Payment policy/experience (11) is distinct from the technical UPI adapter (26).

## 2. Compact 38-capability mapping

Each list contains capability IDs, not module numbers. Across R/O/C/N, every ID 01–38 is represented exactly once for each module.

| Module | Required (R) | Optional (O) | Conditional (C) | Not applicable (N) |
|---|---|---|---|---|
| mod_01 Leave Application (School / Office) | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 09, 27 | 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 33, 35, 38 |
| mod_02 Bank KYC Update / Mobile Number Change | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 33 | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 35, 38 |
| mod_03 Lost Cheque / ATM Card Block Request | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 33 | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 35, 38 |
| mod_04 House / Shop Rent Agreement Draft | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_05 Lost Mobile / Document Police Complaint Draft | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 27 | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 33, 35, 38 |
| mod_06 Job Biodata / Resume Builder | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 30, 31, 32 | 06, 33 | 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 35, 38 |
| mod_07 Cash Memo / GST-Ready Retail Bill | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_08 Customer Udhaar (Credit) Ledger & Reminder | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 09, 13, 19, 29, 31, 32 | 27 | 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 33, 35, 38 |
| mod_09 Staff / Worker Monthly Salary Slip | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_10 Loan EMI & Total Interest Calculator | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 19, 31, 32 | 05 | 01, 04, 06, 07, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 33, 35, 38 |

## 3. Module-specific rationale and conditions

### mod_01 — Leave Application (School / Office)
- R05 covers editable leave drafts and local PDF/document export; it does not imply sending.
- C09 is limited to optional user-created leave reminders; C27 applies only if remote push/SMS/email delivery is later enabled with consent.
- O01/O04/O07/O29 are AI Mitra and voice-access paths; generated content remains a draft and must preserve user facts.
- O13/O19 support service discovery/dashboard entry, not access to employer records.
- Family capability 08 is not required: guardian authority and record permissions remain module-specific and must not be inferred from family membership.

### mod_02 — Bank KYC Update / Mobile Number Change
- R05 creates an editable request/checklist document; no bank submission is implied.
- C33 applies only if users import/export structured records beyond document export; imported data remains untrusted until reviewed.
- O35 is an explainable risk signal only if separately justified; it cannot decide KYC or block a user.
- N24/N25/N26 remain excluded: no government gateway, DigiLocker or UPI action is part of the baseline.
- No bank credentials, OTPs, PINs or remote account access.

### mod_03 — Lost Cheque / ATM Card Block Request
- R05 supports an incident draft and printable checklist; it does not block a card or stop a cheque.
- O35 may flag suspicious user-reported patterns for human review only; no automated bank-side action.
- C33 is limited to optional import/export of user-owned incident records.
- No emergency dispatch (28), payment reversal (11/26) or provider action is authorised. Remote notification delivery is not required by the current baseline.

### mod_04 — House / Shop Rent Agreement Draft
- R05 is required for editable agreement drafting and local export; no legal validity or eSign is implied.
- C33 applies only to optional structured party/property data import/export.
- O04 is constrained to explaining fields and drafting from supplied facts; legal review remains external.
- N23 eSign, government gateway and authenticity verification remain excluded until a separately approved legal/provider workflow exists.

### mod_05 — Lost Mobile / Document Police Complaint Draft
- R05 supports a factual complaint draft and export; it does not file a police report or guarantee registration.
- C27 is only a future remote delivery channel for user-selected reminders or support notices; it does not send a complaint.
- C33 is optional structured import/export of user-owned incident records, with preview and provenance.
- No emergency dispatch, police database lookup, identity verification or official submission.

### mod_06 — Job Biodata / Resume Builder
- R05 supports resume/biodata document generation and export.
- C06 applies only if OCR/import of an existing resume or image is enabled; extracted fields require user confirmation and provenance.
- C33 applies only to supported resume/profile data import/export with preview and user control.
- O30 may support optional explainable job/skill recommendations only if the user opts in; it must not make hiring or eligibility decisions.
- No job portal submission or recruiter data sharing by default.

### mod_07 — Cash Memo / GST-Ready Retail Bill
- R05 is required for bill preview/export; capability 33 is separate structured transaction import/export.
- C11/C26 apply only if a separately approved merchant payment workflow is added; the current bill module does not settle payments or store UPI PINs.
- C27 is only for optional remote notifications and must not imply payment or invoice delivery confirmation.
- C33 requires schema mapping, provenance, preview and reconciliation before commit.
- O35 is a human-review signal only; it cannot accuse a customer or autonomously block billing.
- GST rules, invoice type and calculations remain governed by specialist-reviewed rulesets and golden vectors, not by the shared payment adapter.

### mod_08 — Customer Udhaar (Credit) Ledger & Reminder
- R05 supports printable/exportable ledger statements; C33 covers optional structured import/export and must preserve transaction provenance.
- O09 covers user-created reminders; C27 is conditional on remote delivery and must distinguish scheduled, attempted, delivered and acknowledged states.
- O35 may identify duplicate or unusual entries for user review only; it cannot make a credit decision or accuse a customer.
- No UPI payment collection, debt recovery automation or coercive messaging is included.

### mod_09 — Staff / Worker Monthly Salary Slip
- R05 supports draft payslip generation/export; final status remains employer-reviewed and is not proof of payment.
- C27 is only for optional remote delivery of a payslip notification/link after privacy and channel approval; it does not confirm receipt or salary payment.
- C33 applies only if structured payroll import/export is explicitly enabled with field mapping and provenance.
- No payroll disbursement, statutory deduction determination or employee surveillance is implied.

### mod_10 — Loan EMI & Total Interest Calculator
- Retains the WP-03 pilot mapping: R02/03/10/13/17; O19; C05 for PDF/report rendering.
- Capability 34 (low bandwidth) and 37 (service monitoring) are platform-wide NFRs, not special calculator integrations; this batch records them as Required baseline controls consistently across the module set.
- No lender integration, bank access, credit scoring, loan approval or recommendation to borrow.

## 4. Platform-wide controls and interpretation

The following controls are treated as Required baseline controls for this batch: 02 multilingual interface; 03 offline/online operating policy; 10 secure local data/backup primitives; 16 accessibility; 17 privacy/export/deletion orchestration; 18 modular boundaries; 34 low-bandwidth performance; 36 backup/disaster recovery; 37 service quality/availability monitoring. Module-specific owners remain responsible for their own data classification, retention, offline action policy, acceptance tests and permission checks.

Capability 38 (admin console) is not a module dependency. Platform operators may use it for approved operational metadata and moderation only; it grants no routine access to private module content.

## 5. Review and approval gates

- Product/domain owner review: Pending.
- Architecture/platform owner review: Pending.
- Security/privacy review: Pending according to module risk.
- Specialist review: Pending for tax, banking, legal, employment/payroll and other applicable domains.
- API/event contracts and test evidence: Pending.
- Capability mappings are proposals, not approved implementation dependencies.

## 6. Acceptance checklist

- [x] All 38 capability IDs classified once for each of the 10 modules (proposed).
- [x] Required, Optional, Conditional and Not applicable meanings defined.
- [x] Capability 05 separated from capability 33.
- [x] Capability 09 separated from capability 27.
- [x] Capability 11 separated from capability 26.
- [x] Platform-wide NFR overlay distinguished from module-specific integrations.
- [ ] Product/domain owners review each mapping.
- [ ] Architecture owners approve capability contracts and ownership.
- [ ] Security/privacy and specialist reviewers approve relevant data flows.
- [ ] API/event schemas, offline tests and acceptance evidence completed.

**Disposition:** Batch 01 is a complete proposed classification for mod_01–mod_10 only. It does not complete the 102 × 38 matrix, approve any capability, authorise external integrations, select Stable Release scope or establish implementation readiness.
