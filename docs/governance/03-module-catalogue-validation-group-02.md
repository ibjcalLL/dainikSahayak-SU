# Module Catalogue Validation — Group 02 (mod_21–mod_40)

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-01 — Catalogue validation
- Group: 02 of 05
- Review status: Initial domain, workflow and risk review complete; detailed specifications remain open
- Scope: Existing catalogue entries mod_21–mod_40; names and IDs preserved

## 1. Purpose and limits

This review converts the catalogue entries into initial specification and risk prompts. It is not legal, financial, medical, identity-provider or government-authority approval. It does not establish that any external integration is available. Catalogue inclusion is not a Stable Release commitment and does not mean implementation-ready.

The review applies the common module specification template: purpose, scope/exclusions, inputs and outputs, workflow states, roles and consent, data classification, retention/deletion, offline behaviour, provider/legal constraints, AI Mitra boundaries, accessibility/language, security/audit, acceptance tests, dependencies and release priority.

## 2. Group register

| ID | Exact catalogue name | Initial workflow boundary and review focus |
|---|---|---|
| mod_21 | Name / Spelling Correction Affidavit Draft | Collect only necessary identity and correction evidence; generate a clearly labelled draft. Affidavit format, stamp duty, notarisation/oath requirements and accepted evidence vary by jurisdiction and receiving authority. Never represent a generated draft as a sworn or registered affidavit. |
| mod_22 | School Transfer Certificate (TC) Request | Draft a request to the school; track user-entered status and follow-up dates. The school alone issues the certificate. Verify institution-specific process, fees, required records and guardian authority where applicable. |
| mod_23 | School / College Fee Concession Application | Draft an application and organise supporting-document checklist. Eligibility, income thresholds, deadlines and evidence are scheme/institution-specific; do not imply entitlement or guarantee approval. Minimise exposure of income, caste/community or other sensitive supporting records. |
| mod_24 | Medical Leave Application | Draft a leave request from user-supplied dates and wording; optionally record a private reminder. Avoid diagnosis, medical certification or fabricated clinical details. Health information is sensitive; allow omission of reason and strict access controls. |
| mod_25 | Employer No Objection Certificate (NOC) | Provide a request/template workflow only. The employer or authorised signatory issues an NOC; the app must not generate an employer-approved certificate or forge signatures/seals. Clarify purpose and institution-specific wording. |
| mod_26 | Job Resignation Letter | Draft a resignation communication and optional notice-period checklist. Employment terms and notice obligations depend on contract, policy and applicable law; avoid asserting legal conclusions. Do not send without explicit user review and confirmation. |
| mod_27 | Traditional Marriage Biodata Formatter | Format user-provided biodata with optional fields and privacy-aware sharing/export. Sensitive personal and family details must be optional; avoid discriminatory ranking, inferred traits or public-by-default sharing. Provide delete/export controls and recipient-aware warnings. |
| mod_28 | Money Recovery / Cheque Bounce Reminder | Draft polite reminders and maintain user-entered payment/follow-up records. Distinguish a reminder from a legal notice or court filing. Cheque-related deadlines, remedies and wording require jurisdiction-specific professional verification; no threats, harassment or automated mass messaging. |
| mod_29 | Aadhaar / PAN / Voter ID Helper | Provide checklists, safe guidance and draft assistance using official, verified sources where available. Do not collect full ID numbers or OTPs unless a verified workflow strictly requires them; never request passwords, biometrics or OTPs in chat. No claim of enrolment, correction or submission without provider confirmation. |
| mod_30 | Land Unit Converter & Mutation Draft | Separate deterministic unit conversion from document drafting. Show source unit, target unit, conversion basis and rounding; support locally relevant units only after validation. Mutation is an official land-record process: draft/checklist only unless an authorised integration is verified. Land records and ownership data need strong access controls. |
| mod_31 | Vehicle Sale NOC & RC Helper | Provide sale/transfer checklists and draft request support. Distinguish seller/buyer obligations, NOC requirements and registration transfer steps by jurisdiction and vehicle type. Do not claim RC transfer or NOC issuance; protect registration, address and ownership documents. |
| mod_32 | Old Age / Widow Pension Application | Explain eligibility checklists and help prepare an application from user-provided facts. Eligibility, income/age/residency criteria, documents and application channels vary by scheme and jurisdiction. Do not guarantee benefits or submit without verified authorised channel and consent. Treat age, marital status, income and identity data as sensitive. |
| mod_33 | Small Shop / Udyam MSME Helper | Provide registration-readiness guidance and document checklists; distinguish informational assistance from official registration or certification. Verify current official eligibility, classification, declarations and portal process before presenting guidance. Do not imply government affiliation or guarantee registration. |
| mod_34 | Shop Offer & Festival WhatsApp Banner | Create editable promotional copy/layout assets with user-supplied prices, dates and terms. Validate legibility, language and expiry details; avoid misleading discounts, false scarcity, unlicensed imagery and unapproved brand marks. Sharing must be user-initiated. |
| mod_35 | LPG Gas & Water Connection Helper | Provide provider/municipality-specific checklists, reminders and draft requests. Provider rules, fees, safety requirements and availability change; verify official sources. Do not provide unsafe LPG repair instructions or claim a connection/order has been booked. |
| mod_36 | Income & Scholarship Certificate Draft | Draft a request/application and checklist, not an official certificate. Income certificates and scholarship eligibility/requirements are authority- and scheme-specific. Avoid fabricating income, category, domicile or academic facts; protect financial and education records. |
| mod_37 | Family Budget & Expense Manager | Record, categorise and summarise user-entered household transactions; define family sharing and permissions. Budget outputs are estimates, not investment/tax advice. Require explicit consent before sharing financial data; support correction, export, deletion and offline-safe sync. |
| mod_38 | Medicine & Health Reminder | Store user-entered medicine schedules and send reminders; do not prescribe, change doses, diagnose or recommend stopping treatment. Require careful confirmation of medicine name, dose and schedule as entered by the user/clinician; handle missed-dose prompts conservatively by directing users to their prescription/clinician/pharmacist. Health data requires heightened privacy and notification controls. |
| mod_39 | Grocery & Household Shopping Manager | Maintain lists, quantities, household preferences and optional recurring reminders. Offline list editing should be supported; shared-list sync needs conflict handling and member permissions. Do not assume live inventory, pricing or delivery integration. |
| mod_40 | Family Calendar & Reminder Centre | Manage events, reminders, recurrence, time zones and optional family sharing. Events may reveal health, school, travel or relationship information; make calendars private by default and sharing granular. Define notification permission, offline scheduling limits and duplicate/reminder recovery behaviour. |

## 3. Cross-module controls

### 3.1 Drafting is not official issuance or submission

For mod_21, mod_22, mod_23, mod_25, mod_26, mod_28, mod_29, mod_30, mod_31, mod_32, mod_33, mod_35 and mod_36, the default scope is information, checklists, user-reviewed drafts and locally recorded progress. Official issuance, attestation, registration, payment, filing or status confirmation belongs to the competent authority/provider. An external workflow may be added only after provider identity, authorisation, API terms, jurisdiction, consent, security and failure handling are verified.

### 3.2 Sensitive data and permissions

- Identity, land, vehicle and government records: mod_21, mod_29, mod_30, mod_31, mod_32, mod_33, mod_35, mod_36.
- Health and medicine data: mod_24 and mod_38.
- Financial and income data: mod_23, mod_28, mod_32, mod_36 and mod_37.
- Family, relationship and household data: mod_27, mod_37, mod_39 and mod_40.

Apply data minimisation, purpose-specific consent, least-privilege access, encryption at rest/in transit where applicable, secure export, retention/deletion controls and audit of sensitive access. Family membership must not automatically grant access to another adult's private records. Avoid placing sensitive details in notification previews or AI prompts unless necessary and consented.

### 3.3 AI Mitra boundaries

AI Mitra may explain a workflow, collect user-approved fields, identify missing information and prepare a draft. It must show uncertainty, distinguish user-provided facts from generated text, allow review/editing and obtain confirmation before sharing, sending, filing, paying or other consequential action. It cannot bypass module permissions, impersonate an authority/employer/clinician, fabricate evidence, or report success without a confirmed provider response.

### 3.4 Offline and synchronisation expectations

| Offline class | Candidate modules | Minimum expected behaviour |
|---|---|---|
| Offline-capable core | mod_27, mod_34, mod_37, mod_39, mod_40 | Local formatting, draft/list/budget/calendar editing and reminders where the platform permits; encrypted/private local storage for sensitive records; explicit sync state. |
| Offline-assisted | mod_21–mod_26, mod_28–mod_33, mod_35–mod_36, mod_38 | Cached templates/checklists, local draft preparation and locally stored reminders; current rules, eligibility, provider status, official submission and medical guidance require verified up-to-date information or professional/provider channels. |
| Online/provider-dependent | Any verified official submission, live eligibility/status, current fees/rules, live inventory/pricing or external delivery | Do not present cached information as current; disclose last-verified date, connectivity need and provider failure state. |

This is a provisional classification. Each module specification must define offline actions precisely, data-at-rest protections, queued operation semantics, idempotency, conflict resolution, retry behaviour and what must never be queued automatically.

## 4. Initial acceptance criteria to carry into detailed specifications

1. Exact catalogue ID and name are preserved in module metadata and tests.
2. Scope and exclusions explicitly separate guidance, drafting, local recordkeeping and official/provider actions.
3. Required fields are minimised; optional sensitive fields can be omitted.
4. Generated drafts identify themselves as drafts and retain a user-edit/review step.
5. No fabricated authority approval, signature, certificate, filing, payment, appointment or completion status is shown.
6. Jurisdiction/provider-dependent guidance records source, applicable region and last-verified date; stale data is visibly marked.
7. Permissions and consent are tested for owner, family member, caregiver and any delegated role.
8. Sensitive data is excluded from logs, analytics and notification previews by default.
9. Export, correction, deletion and retention behaviour is specified and tested.
10. Offline actions show local/pending/synced/failed states accurately; sync never silently overwrites conflicting user data.
11. Bengali, Banglish, Hindi, Hinglish and English workflows receive functional and content-quality tests, not merely translated labels.
12. AI Mitra tool access is permission-checked and consequential actions require explicit confirmation.

## 5. Open decisions and validation dependencies

- Define supported jurisdictions and official-source ownership for identity, land, vehicle, pension, MSME, utility and scholarship workflows.
- Establish an approved source register with review cadence and stale-content policy.
- Decide whether mod_29 provides navigation/checklists only or any verified identity-provider adapters.
- Decide the exact boundaries between mod_28 reminder drafting and any future legal-notice assistance.
- Define the calculation/conversion reference tables and validation authority for mod_30.
- Define whether mod_37 is purely a household ledger/budget or includes any regulated financial integrations; default is manual/user-authorised data.
- Validate reminder scheduling, background execution, notification permissions and encrypted local storage on supported Android/web targets.
- Complete threat/privacy review for family sharing and sensitive notification content.
- Determine module owners, dependencies, release priorities and test data strategy before implementation.

## 6. Group 02 disposition

| Review dimension | Result |
|---|---|
| Catalogue identity | 20 exact IDs and names checked against the master catalogue |
| Initial domain/workflow review | Completed at planning level |
| Legal, regulatory and official-provider validation | Open; jurisdiction/provider-specific |
| Privacy and security | Risks identified; module-level threat and data reviews required |
| Offline classification | Provisional; detailed per-action behaviour required |
| AI Mitra boundaries | Common controls defined; per-module tool contracts pending |
| Stable Release inclusion | Not decided by this review |
| Implementation readiness | Not established |

**Conclusion:** Group 02 is reviewed at an initial planning level. No module in this group should be treated as legally cleared, fully specified, externally integrated, implementation-ready or committed to Stable Release solely on the basis of this report.

## 7. Next WP-01 group

Proceed to Group 03: mod_41–mod_60, using the same review standard and preserving all catalogue identifiers and names.
