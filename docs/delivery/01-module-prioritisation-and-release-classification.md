# Module Prioritisation and Release Classification

- Status: Proposed release-planning baseline for review
- Planning scope: 102 modules and 38 shared platform capabilities
- Important: Inclusion in the catalogue is not automatic inclusion in Stable Release 1.0.

## 1. Prioritisation method

Score each candidate using:
- User value and frequency.
- Breadth of users served.
- Offline feasibility and resilience.
- Dependency readiness.
- Security, privacy and legal risk.
- Provider availability and operating cost.
- Delivery effort and testability.
- Support and maintenance burden.

Prioritise useful, low-risk workflows that establish reusable foundations. High-impact or provider-dependent workflows require stronger gates, even if user demand is high.

## 2. Proposed release stages

| Stage | Purpose | Scope rule |
|---|---|---|
| Foundation | Identity, app shell, design system, API, storage, security, language and sync foundations | Required before broad module delivery |
| Development Preview | Demonstrate core navigation and selected end-to-end local workflows | Test data and sandbox integrations only |
| Alpha | Internal testing of selected high-value modules | Feature flags and controlled users |
| Beta | Validate reliability, usability, security and operational support | Limited audience; production-like controls |
| Stable Release 1.0 | Deliver a coherent, dependable first product | Only modules meeting acceptance and operational gates |
| Advanced 1.x | Broaden workflows, integrations and automation | Based on stable foundations and user feedback |
| Supreme Ultra Expansion 2.x | Expand module breadth, AI, family, business and rural capabilities | Dependency- and risk-led |
| Global Expansion | International marketplace and regional localisation | Compliance and operational readiness required |

## 3. Candidate Stable Release 1.0 modules

The following is a **proposal for evaluation**, not a final approved release list.

| Candidate | Reason for consideration | Conditions |
|---|---|---|
| mod_10 Loan EMI & Total Interest Calculator | Clear, self-contained utility | Explain assumptions; no lending recommendation |
| mod_11 Post Office RD / SIP Savings Estimator | Useful estimator | Clearly distinguish estimate from actual product return |
| mod_12 GST Tax & Shop Profit Margin Calculator | Small-business utility | Validate formulas and disclaimers; tax professional review |
| mod_37 Family Budget & Expense Manager | Common local workflow | Offline-safe records and export |
| mod_39 Grocery & Household Shopping Manager | Simple repeat-use tool | Local storage and reminders |
| mod_40 Family Calendar & Reminder Centre | Shared platform utility | Consent and notification controls |
| mod_41 All-in-One Bill Reminder | Practical recurring task | No implied automatic bill payment |
| mod_43 Document Expiry & Renewal Reminder | Useful reminders | User-entered dates and source caveats |
| mod_48 Student Study Assistant | High-value guided workflow | Age-appropriate safeguards and content quality |
| mod_50 Translation & Letter Assistant | Multilingual value | User review; clear translation limitations |
| mod_51 OCR Document Reader | Shared document foundation | Accuracy warning and local file permissions |
| mod_52 Voice Typing & Dictation | Accessibility and language utility | Permission, language and transcription review |
| mod_54 Phone & Internet Troubleshooter | Self-help utility | Safe, reversible steps only |
| mod_62 Family Emergency Contact Manager | Important family utility | Explicit sharing and emergency-data protection |
| mod_66 Family Task & Responsibility Manager | Useful shared workflow | Granular family permissions |
| mod_68 Personal Goal & Habit Tracker | Local, low-risk workflow | User-controlled reminders |
| mod_69 Birthday, Anniversary & Occasion Manager | Reminder utility | Consent for imported contacts |
| mod_97 Email & Message Drafting Assistant | Productivity support | Draft only unless user explicitly sends via authorised integration |
| mod_99 QR Code & Barcode Utility | Self-contained utility | Safe link preview; no automatic opening |
| mod_101 Digital File Converter & Compressor | Common file utility | File-size, format and privacy constraints |

The first stable release should select a manageable subset after estimates, usability tests and acceptance criteria. It should not attempt to ship every candidate at once.

## 4. Shared platform prerequisites for Stable Release

- Authentication, account recovery and session management.
- User profile, language and accessibility preferences.
- Navigation, service catalogue, search and dashboard.
- Core permission, consent and audit framework.
- Local storage and reliable export/backup strategy.
- Offline classification and safe sync for included modules.
- Notifications and reminder scheduling.
- Document/file handling and malware-safe processing.
- AI Mitra limited to tested guidance, navigation and supported workflows.
- Support, feedback, crash reporting and operational monitoring.
- Privacy notices, deletion/export controls and incident response.

Payments, government integrations, advanced automation and high-risk integrations should be excluded from initial release unless separately proven and approved.

## 5. Advanced 1.x candidate scope

Potential additions after Stable 1.0:
- More personal/family management modules.
- Additional education, employment and small-business records.
- More sophisticated document and OCR workflows.
- Selected agriculture planning and verified information integrations.
- AI Mitra contextual workflows and carefully controlled automation.
- Additional notification and authorised provider adapters.
- Improved analytics and administration.

Every addition still requires module-specific approval and acceptance.

## 6. Supreme Ultra Expansion 2.x candidate scope

Potential expansion:
- Broader family and household coordination.
- Business stock, suppliers, customer and sales workflows.
- Expanded rural and cooperative services.
- Health records, appointment and insurance assistance with sensitive-data controls.
- Government application tracking and drafting where official channels permit.
- Advanced recommendation, fraud-risk signals and workflow automation.
- Domestic artisan marketplace when seller operations and disputes are ready.

## 7. Global Expansion

For mod_102, preserve the approved sequence:
1. Domestic artisan marketplace.
2. International storefront and overseas discovery.
3. International payments and shipping.
4. Export compliance, customs and returns.
5. Global wholesale and marketplace expansion.

No cross-border launch until legal, tax, customs, logistics, payments, returns, seller verification and customer support readiness are demonstrated.

## 8. Explicitly gated modules and integrations

These are not prohibited, but require heightened review:
- Banking and financial account integrations.
- Password storage or credential vault functionality.
- Medical records, health insurance and clinical decision support.
- Legal notices and legal interpretation.
- Identity, government and document verification.
- Payments, eSign and external submissions.
- Marketplace payouts, refunds, seller verification and cross-border trade.

## 9. Release acceptance gates

A module can enter a release only when:
- Its functional specification and owner are approved.
- Dependencies and data ownership are documented.
- Privacy, security and legal reviews are complete for its risk.
- Offline and sync behaviour are tested where applicable.
- User journeys and accessibility are validated.
- Automated tests and regression checks pass.
- Support, monitoring and recovery procedures exist.
- User-facing limitations, fees and provider states are clear.

## 10. Approval required

The proposed Stable Release candidate list and stage allocation are recommendations for review. They do not change the approved 102-module planning catalogue. Record any final release decision in the decision register after explicit approval.


## Candidate evaluation follow-up

The preliminary 20-module candidate set is evaluated in [Stable Release Candidate Evaluation Matrix](10-stable-release-candidate-evaluation-matrix.md), with the decision process recorded in [WP-04 Stable Release Scope Decision Pack](../governance/10-wp-04-stable-release-scope-decision-pack.md). These documents refine evaluation only; the candidate list remains unapproved until explicit product and release governance decisions are recorded.
