# Stable Release 1.0 Candidate Evaluation Matrix

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 — Stable Release scope decision preparation
- Version: 0.1
- Status: Draft evaluation; product, engineering, domain and specialist review pending
- Decision authority: Unassigned
- Scope baseline: 102 approved planning modules and 38 shared platform capabilities
- Important: This matrix is a recommendation for evaluation, not an approved Stable Release commitment.

## 1. Purpose

Convert the existing Stable Release candidate list into a traceable, risk-aware decision aid. It distinguishes a module worth evaluating early from a module that is ready to ship. No module is Stable-ready solely because it appears in this table.

The evaluation is intentionally preliminary. Only eight representative modules have detailed pilot specifications; the remaining candidate modules have not yet completed equivalent specification, owner assignment, estimation or testing.

## 2. Evaluation method

Assess each candidate against the following dimensions before making an inclusion decision:

| Dimension | Review question |
|---|---|
| User value | Does it solve a frequent, understandable problem for a defined user group? |
| Workflow boundedness | Can the first release deliver a complete, useful workflow without hidden external steps? |
| Dependency readiness | Are identity, storage, notifications, documents and other required capabilities defined and available? |
| Risk and data sensitivity | Can privacy, security, legal, financial, health and safeguarding risks be controlled for the proposed scope? |
| Offline behaviour | Is the offline/online boundary clear and recoverable? |
| Provider independence | Can the baseline function without an unapproved third-party or government provider? |
| Testability | Can acceptance criteria and meaningful end-to-end tests be defined? |
| Operational burden | Can support, monitoring, recovery and user communication be delivered reliably? |
| Language and accessibility | Can the initial workflow be made usable in supported languages and assistive modes? |

Use qualitative outcomes until estimates and evidence exist:
- **Early candidate:** suitable for detailed specification and prototype evaluation; not release approval.
- **Conditional candidate:** evaluate only after named prerequisites and specialist review are met.
- **Defer from initial Stable shortlist:** retain in the 102-module plan, but do not make it a first-wave commitment on current evidence.

## 3. Candidate evaluation

| Module | Exact catalogue name | Preliminary disposition | Rationale and first-release boundary | Required evidence before any inclusion |
|---|---|---|---|---|
| mod_10 | Loan EMI & Total Interest Calculator | Early candidate | Self-contained deterministic calculation; pilot draft exists. Keep to transparent estimates, assumptions and scenario comparison; no lending advice or lender claims. | Formula/domain review, rounding and frequency tests, accessible inputs, export decision and privacy review. |
| mod_11 | Post Office RD / SIP Savings Estimator | Conditional candidate | Similar utility value but financial-product assumptions, return conventions and source freshness require careful treatment. | Approved formula and product assumptions, disclaimers, no implied guaranteed returns, specialist review and tests. |
| mod_12 | GST Tax & Shop Profit Margin Calculator | Conditional candidate | Useful small-business utility, but tax rules and jurisdiction/date changes raise accuracy and maintenance burden. | Current-rule source strategy, versioned calculations, tax-professional review, boundary tests and clear non-advice limits. |
| mod_37 | Family Budget & Expense Manager | Conditional candidate | Strong household value; pilot draft exists. Sharing, financial records, consent and concurrent edits increase risk. | Explicit sharing grants, audit and revocation tests, offline conflict tests, retention/export policy and finance/privacy review. |
| mod_39 | Grocery & Household Shopping Manager | Early candidate | Bounded household list and planning workflow can operate locally with low provider dependence. | Detailed specification, shared-list permission model, sync conflict tests, accessibility and notification controls if used. |
| mod_40 | Family Calendar & Reminder Centre | Early candidate | Useful repeat workflow that can demonstrate local scheduling and notification foundations. | Detailed specification, timezone/recurrence rules, permission controls, duplicate/retry tests and notification opt-in. |
| mod_41 | All-in-One Bill Reminder | Early candidate | Clear reminder value if limited to user-entered bill dates and local notifications. | Detailed specification, recurrence/timezone handling, safe notification previews, no automatic payment claim. |
| mod_43 | Document Expiry & Renewal Reminder | Early candidate | Useful if users enter or confirm dates; does not need to verify documents or submit renewals. | Detailed specification, date provenance, OCR optionality, privacy-safe reminders and no authenticity claims. |
| mod_48 | Student Study Assistant | Conditional candidate | Potentially high value, but learning quality, age-appropriate design and generated-content safety need evaluation. | Curriculum/content boundary, minor safeguards, language quality, source/provenance and educational review. |
| mod_50 | Translation & Letter Assistant | Conditional candidate | Strong multilingual value; quality varies by language, script, domain and legal/official context. | Translation evaluation set for all supported languages, script/transliteration rules, user review and high-impact content warnings. |
| mod_51 | OCR Document Reader | Conditional candidate | Reusable document capability, but file privacy, OCR quality and retention create meaningful risk. | File validation, local/cloud processing choice, confidence and correction UX, secure deletion and data leakage tests. |
| mod_52 | Voice Typing & Dictation | Conditional candidate | Accessibility and multilingual value; microphone permissions, transcription accuracy and audio retention need explicit controls. | Language-specific speech tests, device/provider fallback, permission and retention design, transcript correction and accessibility review. |
| mod_54 | Phone & Internet Troubleshooter | Early candidate | Can be bounded to safe, reversible diagnostic guidance without remote device control. | Detailed specification, device/version coverage, safe-step review, stop/rollback instructions and no credential collection. |
| mod_62 | Family Emergency Contact Manager | Conditional candidate | Useful family function, but contact sharing and emergency expectations are safety-sensitive. | Explicit consent, access/revocation model, emergency disclaimer, delivery limitations and abuse/safeguarding review. |
| mod_66 | Family Task & Responsibility Manager | Early candidate | Bounded coordination workflow with no automatic access to other family data. | Detailed specification, granular invitations/roles, minors safeguards, offline conflict and notification tests. |
| mod_68 | Personal Goal & Habit Tracker | Early candidate | Self-contained personal workflow with limited external dependencies. | Detailed specification, private-by-default records, user-controlled reminders and accessibility tests. |
| mod_69 | Birthday, Anniversary & Occasion Manager | Early candidate | Straightforward reminder workflow if contact import and sharing remain optional. | Detailed specification, date/timezone rules, contact permission minimisation and reminder opt-in. |
| mod_97 | Email & Message Drafting Assistant | Conditional candidate | Drafting can be local, but connected-account sending creates separate provider and security risks. | Draft-only baseline, clear recipient/content preview, connected provider review before send feature, no implied delivery. |
| mod_99 | QR Code & Barcode Utility | Early candidate | Self-contained utility; safe link handling is essential. | Detailed specification, malicious-link warning/preview, no automatic URL opening, barcode parsing tests. |
| mod_101 | Digital File Converter & Compressor | Conditional candidate | Useful utility but file parsing, malware, format compatibility and storage exhaustion require robust engineering. | Allowlisted formats, sandboxing, file-size limits, malware controls, privacy/retention and corruption tests. |

## 4. Suggested first-wave evaluation order

This order prioritises bounded local workflows and reusable platform learning. It is not a release sequence commitment.

1. **Prototype first:** mod_10, mod_39, mod_40, mod_41, mod_43, mod_54, mod_68, mod_69, mod_99.
2. **Evaluate after foundations and specialist review:** mod_37, mod_66, mod_97, mod_101.
3. **Require additional domain, language, safeguarding or document review:** mod_11, mod_12, mod_48, mod_50, mod_51, mod_52, mod_62.

The order may change after user research, engineering estimates, risk assessment and prototype evidence.

## 5. Foundation capabilities required for any Stable release

The following are platform prerequisites, not optional feature add-ons:

- Identity, authentication, account recovery and session security.
- Consent, authorisation, least-privilege access and audit.
- Privacy notices, data inventory, export/deletion request handling and retention.
- Secure local storage, key protection, account separation and safe backup/recovery.
- Versioned API/error contracts and observable operation states.
- Offline capability declaration, durable sync, idempotency and conflict recovery for every included workflow.
- Navigation, service catalogue, language preferences and accessible design system.
- Local notification scheduling and user controls where reminders are included.
- Secure document/file handling for any included file workflow.
- AI Mitra navigation/help with permission-checked tools, clear limitations and exact-action confirmation.
- Support, feedback, incident response, monitoring and operational ownership.
- Release automation, signed build/artifact process, rollback and tested recovery.

The exact capability IDs required for the final chosen module set must be recorded in a release dependency matrix. Not all 38 capabilities need to be fully delivered in Stable 1.0.

## 6. Explicit exclusions unless separately approved

Do not include by implication:
- Real-money payments, UPI execution, refunds or marketplace payouts.
- Government portal submission, identity verification or document authenticity claims.
- DigiLocker/eSign or other provider integrations without documented authorisation.
- Automated bank access, bank credentials or OTP collection.
- Password vault functionality under mod_100.
- Clinical diagnosis, medication advice, legal representation or tax advice.
- Autonomous high-impact AI actions.
- International marketplace payments, shipping or export workflows.
- Email/message sending without explicit connected-provider approval and exact-payload confirmation.

## 7. Release decision record required

For every module proposed for Stable 1.0, record:
- Exact module ID and catalogue name.
- Included scope and explicit exclusions.
- Product/domain owner and engineering owner.
- Risk tier and specialist reviewers.
- Required capability IDs and API/event contracts.
- Data classification, permissions, consent and retention.
- Offline class and tested conflict/recovery behaviour.
- Provider status and fallback.
- Estimates, support model and operational SLOs.
- Acceptance criteria, test evidence and unresolved defects.
- Decision, approver, date and rationale.

## 8. Current disposition

**No Stable Release module is approved by this document.** The 20 candidates above remain proposals. The eight pilot specifications are drafts, and the other candidates need detailed specifications. The product owner and decision authority must explicitly select the release scope after reviewing evidence, capacity, user research and dependencies.

Next WP-04 work: create a separate capability/release dependency matrix for the selected shortlist, obtain domain-owner estimates and review the candidate dispositions. Record final inclusion/exclusion decisions in the architecture decision register only after explicit approval.
