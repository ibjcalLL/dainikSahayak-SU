# WP-07 — Module-to-Capability Traceability, Batch 05

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — 102 × 38 capability traceability
- Batch: 05
- Module scope: mod_41–mod_50
- Source: canonical 38-capability register, current module specifications and WP-03 capability-to-module matrix
- Status: Proposed mapping for product/domain and architecture review; not approved

## 1. Classification rules

Each capability is classified exactly once per module:
- **R — Required:** needed for the specified baseline workflow or a platform-wide mandatory non-functional control.
- **O — Optional:** user-selected enhancement that does not block the core workflow.
- **C — Conditional:** applies only if a separately specified feature, source, provider, permission or approval gate is enabled.
- **N — Not applicable:** no module-specific consumption is justified by the current draft.

Capability 05 (document creation/export) is distinct from capability 33 (structured data import/export). Capability 09 (reminder scheduling) is distinct from capability 27 (remote notification delivery). Capabilities 21–25 are separate form, authenticity, eSign, government and DigiLocker adapters; none is enabled merely because a draft or checklist exists. Capability 11 (UPI payment experience) is distinct from capability 26 (technical UPI adapter).

## 2. Compact 38-capability mapping

| Module | Required (R) | Optional (O) | Conditional (C) | Not applicable (N) |
|---|---|---|---|---|
| mod_41 All-in-One Bill Reminder | 02, 03, 09, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 08, 11, 12, 27, 33 | 05, 06, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 35, 38 |
| mod_42 Government Scheme Discovery Assistant | 02, 03, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 30, 31, 32 | 12 | 05, 06, 08, 09, 11, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 33, 35, 38 |
| mod_43 Document Expiry & Renewal Reminder | 02, 03, 09, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 06, 08, 21, 22, 25, 27, 33 | 05, 11, 12, 14, 15, 20, 23, 24, 26, 28, 30, 35, 38 |
| mod_44 Public Grievance & Complaint Assistant | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 09 | 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_45 Senior Citizen Assistance | 02, 03, 08, 09, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 30, 31, 32 | 12, 27 | 05, 06, 11, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 33, 35, 38 |
| mod_46 Job Vacancy Finder | 02, 03, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 30, 31, 32, 35 | 09, 12, 27, 33 | 05, 06, 08, 11, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 38 |
| mod_47 Exam & Admit Card Reminder | 02, 03, 09, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 06, 08, 21, 22, 25, 27, 33 | 05, 11, 12, 14, 15, 20, 23, 24, 26, 28, 30, 35, 38 |
| mod_48 Student Study Assistant | 02, 03, 04, 10, 16, 17, 18, 34, 36, 37 | 01, 07, 13, 19, 20, 29, 30, 31, 32 | 08, 09, 27, 33 | 05, 06, 11, 12, 14, 15, 21, 22, 23, 24, 25, 26, 28, 35, 38 |
| mod_49 Online Application Assistant | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 06, 08, 09, 21, 22, 23, 24, 25, 27, 33, 35 | 11, 12, 14, 15, 20, 26, 28, 30, 38 |
| mod_50 Translation & Letter Assistant | 02, 03, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 05, 07, 13, 19, 29, 31, 32 | 06, 27, 33, 35 | 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 38 |

## 3. Module-specific rationale and conditions

### mod_41 — All-in-One Bill Reminder
Local bill records and reminder schedules are core. Remote delivery, family sharing, structured import/export, location-based biller discovery and payment-adjacent UPI features are conditional and require separate consent/provider gates. No payment initiation, provider account access or paid-status assertion is implied.

### mod_42 — Government Scheme Discovery Assistant
The core is source-aware scheme discovery, jurisdiction filtering and cautious possible-relevance explanations. Capability 12 remains conditional for location-aware discovery. OCR, form autofill, authenticity checks, government/DigiLocker adapters, remote notifications, structured data import/export and fraud/risk detection are Not applicable to the current discovery, comparison and checklist scope. Official source links are not gateway calls; no eligibility adjudication, application submission or benefit guarantee.

### mod_43 — Document Expiry & Renewal Reminder
Metadata-first expiry tracking and local reminders are core. OCR, controlled family access, form mapping, authenticity/DigiLocker checks, remote delivery and structured export are conditional. Reminder scheduling does not authenticate a document, establish legal validity or complete renewal.

### mod_44 — Public Grievance & Complaint Assistant
User-reviewed factual drafting, evidence checklists and official-channel guidance are core. Capability 09 remains conditional for user-configured local deadline/reminder scheduling. OCR, form autofill, evidence authenticity verification, government/DigiLocker adapters, remote channel delivery, structured data import/export and fraud/risk detection are Not applicable to the current scope. No fabricated allegations, automatic filing, guaranteed resolution or unsupported legal advice.

### mod_45 — Senior Citizen Assistance
Accessible multilingual guidance, user-controlled reminders and optional trusted contacts are core; family sharing requires explicit, revocable grants. Location-aware service discovery and remote delivery remain conditional. No emergency-alert trigger or automated fraud-scoring workflow is specified; scam/coercion safety guidance is not a risk score. Preserve autonomy and do not assume incapacity based on age or guarantee emergency response.

### mod_46 — Job Vacancy Finder
Approved-source vacancy discovery and user-controlled filters are core. Local reminders, location search, separately approved remote delivery and supported structured import/export remain conditional; suspicious recruitment-fee and impersonation signals remain optional for human review. OCR, form autofill and document-authenticity adapters are not part of the current vacancy-search workflow. Source freshness and anti-discrimination controls are required; no guarantee of employer legitimacy, employment or salary.

### mod_47 — Exam & Admit Card Reminder
Local exam milestones and reminders are core. OCR, guardian/family sharing, form mapping, document authenticity/DigiLocker checks, remote delivery and structured export are conditional. Distinguish user-entered expected dates from official release notices; no exam-account access or admit-card issuance.

### mod_48 — Student Study Assistant
AI-assisted explanation and practice are part of the core learning workflow, with age-appropriate safeguards and accessible multilingual interaction. Guardian/family sharing, local study reminders, separately approved remote delivery and supported structured study-plan export remain conditional. The current scope does not specify OCR or advanced fraud/risk scoring. No dishonest completion of assessed work, high-stakes assessment or unsupervised collection of minor data.

### mod_49 — Online Application Assistant
Guided checklists, user-entered information, editable drafts and document export are core. OCR, scoped family/delegate access, reminders, field autofill, authenticity/eSign/government/DigiLocker adapters, remote delivery, structured export and fraud-risk signals remain separately gated. Manual official-portal completion is the default; no credential/OTP harvesting, CAPTCHA bypass or unconfirmed submission.

### mod_50 — Translation & Letter Assistant
The core is user-controlled translation and letter drafting with preservation of source text, names, dates and meaning. Document export, OCR, remote processing/delivery, structured import/export and fraud-risk warnings are optional or conditional. Machine output is not certified translation or legal/medical interpretation; no message is sent without explicit confirmation.

## 4. Platform-wide controls and interpretation

Required baseline platform controls for this batch are 02 multilingual interface, 03 offline/online policy, 10 secure local data primitives, 16 accessibility, 17 privacy/export/deletion, 18 modular boundaries, 34 low-bandwidth behaviour, 36 backup/recovery and 37 privacy-safe monitoring. Capability 04 is additionally Required for mod_48 because AI-assisted explanation is part of its defining workflow. Capability 05 is Required for mod_44 and mod_49 because reviewed complaint/application documents are explicit core outputs. Capability 08 and 09 are Required for mod_45 and 09 is Required for bill, expiry and exam reminder workflows.

Capability 38 is platform operations only, not a module dependency. Capabilities 21–25 remain separate gated adapters and must never be treated as a single “government integration” entitlement. A conditional classification is not approval to connect a provider or perform an external action.

## 5. Review and approval gates

- Product/domain owner review: Pending.
- Architecture/platform owner review: Pending.
- Security/privacy review: Pending according to module risk.
- Specialist review: Pending for public schemes, document lifecycle, grievance/legal procedure, senior autonomy/emergency safeguards, employment fraud/fairness, student/minor safeguards, education content and application workflows.
- API/event contracts and test evidence: Pending.
- All mappings are proposals, not approved implementation dependencies.

## 6. Acceptance checklist

- [x] All 38 capability IDs classified once for each of the 10 modules (proposed).
- [x] Required, Optional, Conditional and Not applicable meanings retained.
- [x] Reminder scheduling separated from remote notification delivery.
- [x] Document generation/export separated from structured data import/export.
- [x] Form, authenticity, eSign, government and DigiLocker adapters remain separately gated.
- [x] Student/minor, senior autonomy, employment fraud and grievance safety boundaries recorded.
- [ ] Product/domain owners review each mapping.
- [ ] Architecture owners approve capability contracts and ownership.
- [ ] Security/privacy and specialist reviewers approve relevant data flows.
- [ ] API/event schemas, offline tests and acceptance evidence completed.

**Disposition:** Batch 05 is a complete proposed classification for mod_41–mod_50 only. It does not complete the 102 × 38 matrix, approve any capability, authorise external integrations, select Stable Release scope or establish implementation readiness.
