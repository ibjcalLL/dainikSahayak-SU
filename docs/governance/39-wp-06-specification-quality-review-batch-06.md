# WP-06 — Specification Quality Review, Batch 06

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-06 — Catalogue-wide specification quality review
- Batch: 06
- Scope: mod_61–mod_75 (15 module specifications)
- Review date: 2026-12-26
- Status: Documentation quality review completed; specialist and formal approvals remain pending
- Review basis: Canonical module catalogue, current specification template, tracker and all 15 in-scope drafts

## 1. Executive summary

Reviewed all 15 specifications from mod_61 through mod_75 against canonical identity, structure, scope, data classification, permissions, offline/sync behaviour, external integrations, AI Mitra boundaries, safety and acceptance evidence.

Results:
- All 15 IDs and exact catalogue names checked against the master catalogue.
- Added the explicit “Exact catalogue name” document-control field to all 15 specifications. A post-commit verification found that the two pilot specifications mod_63 and mod_71 had a canonical catalogue reference but not the explicit exact-name field; both were corrected after the initial pass.
- All 15 use the current 17-section structure.
- Existing tracker risk tiers were populated for all 15; no speculative risk-tier changes were made.
- All specifications remain Drafting; this review does not grant formal approval or release selection.

## 2. Corrections applied

Added exact catalogue-name metadata to all 15 modules:
- mod_61 — Fisheries & Poultry Manager
- mod_63 — Family Document Vault
- mod_62 — Family Emergency Contact Manager
- mod_64 — Household Maintenance Manager
- mod_65 — Home Inventory Manager
- mod_66 — Family Task & Responsibility Manager
- mod_67 — Travel & Journey Planner
- mod_68 — Personal Goal & Habit Tracker
- mod_69 — Birthday, Anniversary & Occasion Manager
- mod_70 — Personal Loan & Debt Manager
- mod_71 — Bank Transaction & Account Book
- mod_72 — Personal Income & Tax Record Manager
- mod_73 — Small Business Stock & Inventory Manager
- mod_74 — Supplier & Vendor Management
- mod_75 — Business Customer CRM

## 3. Findings and required follow-up

### F-41 — High: Fisheries and poultry management needs species-specific welfare and biosecurity review

mod_61 covers pond, fishery and poultry batch records. Separate species/production workflows and units; avoid treating fish and poultry husbandry as interchangeable. Distinguish observed mortality, feed, stocking, vaccination and harvest records from estimates or expert/provider-confirmed events. No veterinary diagnosis, medication/dose prescription, disease-control chemical advice, guaranteed yield or regulatory certification. Add biosecurity, animal welfare, disease outbreak escalation and local fisheries/veterinary authority source requirements. Farm, pond and production data need owner-scoped access and privacy controls.

### F-42 — Critical: Emergency contacts and alerts must never imply emergency dispatch

mod_62 must verify contact ownership/consent where feasible, support revocation and prevent coercive or unauthorised alerts. Clearly distinguish local alert preparation, user confirmation, queueing, provider acceptance, delivery receipt and unknown/failure states. A saved contact or queued message is not delivery; no guaranteed dispatch, silent location tracking or automatic authority contact. Emergency guidance must prioritise verified local emergency services and must not delay urgent real-world assistance.

### F-43 — Critical: Family document vault requires defence-in-depth and granular sharing

mod_63 is correctly classified R4 provisional. Require per-document/folder access grants, recipient-specific purpose, expiry and revocation; no blanket family access. Define encryption and key management, secure recovery, device loss, session expiry, backup protection, malware/file validation, audit access, export, deletion and recovery testing. Avoid sensitive document contents in telemetry or model prompts by default. OCR readability/storage does not prove authenticity. Specialist security/privacy review and threat testing are release blockers.

### F-44 — High: Household maintenance must route hazardous repairs to qualified help

mod_64 excludes professional inspection and hazard diagnosis. Make explicit that electrical, gas, structural, fire and other immediate hazards are not DIY troubleshooting workflows. No unsafe step-by-step repair instructions, certification, vendor dispatch or repair guarantees. Vendor contact and cost estimates are user-entered unless sourced and attributed. Reminders are not proof that maintenance occurred; household location and access notes need least-privilege sharing.

### F-45 — Medium: Home inventory is not proof of ownership or insured value

mod_65 should distinguish user-entered item descriptions, receipts/photos, estimates and insurer/provider-confirmed records. Serial numbers, valuables, room-level location and photos create theft/privacy risk; minimise and protect them. Inventory reports are preparation aids, not proof of title, authenticity, valuation, insurance coverage or successful claim. Provide export, correction, deletion, access history and safe sharing controls.

### F-46 — High: Family task allocation needs autonomy, child safeguards and conflict handling

mod_66 must avoid coercive task assignment, surveillance, punitive scoring and public ranking. Define age-appropriate participation, guardian authority, consent, private task visibility and fair role changes. Acknowledged or marked complete is a user-reported state, not independently verified completion. Offline edits need actor/time/version and conflict resolution; notifications must not expose sensitive task details on lock screens by default.

### F-47 — High: Travel planning must separate estimates from live operational facts

mod_67 must show source, retrieval time, validity/freshness and jurisdiction for route, timetable, fare, weather, accessibility and disruption information. Estimated journey times are not guarantees; planned itineraries are not tickets or confirmed bookings. Do not determine visa/immigration eligibility or guarantee travel safety. Precise location, travel dates and household travel patterns are sensitive; minimise, obtain consent and avoid exposing exact itineraries to shared profiles. External booking actions require user review and provider-confirmed receipts.

### F-48 — Medium: Goal and habit tracking must remain non-clinical and non-coercive

mod_68 appropriately excludes diagnosis and guaranteed behaviour change. Do not infer health, mental-health, employment or insurance suitability from habit data. Make reminders adjustable and easy to pause/delete; no shame-based language, manipulative nudges or default public sharing. Private reflections may contain sensitive content and require retention, export, deletion and optional local-only handling. Progress metrics must disclose how they are calculated and handle missed/paused days without punitive assumptions.

### F-49 — Medium: Occasion reminders require consent and culturally respectful defaults

mod_69 should avoid importing contacts or dates without explicit user selection and permission. Distinguish private reminders from sent greetings; no message is sent without user confirmation. Respect cultural/religious diversity and user-defined calendars, time zones and date formats without inferring sensitive identity or beliefs. Protect contact details and occasion dates; provide quiet hours, opt-out and lock-screen privacy.

### F-50 — Critical: Loan and debt tracking needs independently tested arithmetic and anti-coercion boundaries

mod_70 is correctly R4 provisional. Define reproducible calculations for simple/compound interest where applicable, reducing/fixed balance methods, fees, irregular payments, partial payments, payment dates, rounding, overdue periods and corrections. Do not assume contract terms or silently compound. Separate user-entered obligations, estimates, receipts and lender-confirmed balances. No credit scoring, loan recommendation, legal enforcement advice, automatic payment, debt collection, public shaming or guaranteed settlement. Protect counterparties' data and prevent abusive access/delegation. Financial/legal specialist review and golden test vectors are mandatory before release.

### F-51 — Critical: Bank account book must not become a banking credential or transaction channel

mod_71 is a user-controlled recordkeeping tool. Keep manual entries and user-supplied statement imports as the baseline; no bank login, password, PIN, OTP, scraping or payment initiation. Imported records are not live balances until reconciled. Define duplicate detection, reversals, transfers, opening/closing balances, currency, statement period, CSV/PDF parsing errors and audit correction. Any future account-data provider requires separate provider/legal/security review, explicit account-specific consent, revocation and tested data provenance. Maintain strict separation from other finance modules; exports are user-selected, not automatic.

### F-52 — Critical: Personal tax records require jurisdiction/year-specific specialist controls

mod_72 is R4 provisional. Tax year, jurisdiction, residency, income type, deductions, filing status and statutory rule versions must be explicit. Distinguish record organisation and preparation summaries from tax advice, return filing, official submission, acknowledgement or tax authority decisions. Every rate/rule needs an authoritative source, effective date and review date; stale or incomplete data must not silently calculate a definitive liability. Protect PAN/identity, income, employer and bank data. Tax professional review, deterministic calculation vectors and jurisdiction-specific legal review are prerequisites.

### F-53 — High: Small business stock needs auditable movements and unit/cost integrity

mod_73 should define stock movement types (opening, receipt, sale, return, damage, adjustment, transfer), unit conversions, negative-stock policy, batch/expiry where relevant, cost method assumptions and reconciliation. Do not treat draft sales or payment notes as completed transactions. Inventory valuation is an estimate unless supported by an approved accounting policy; no certified audit, tax compliance or guaranteed valuation. Role separation, audit trails, offline concurrent edits and stock-count reconciliation need test coverage.

### F-54 — High: Supplier/vendor records must distinguish quotations, orders and deliveries

mod_74 should keep supplier claims, user-entered notes, quotation documents, purchase requests, accepted orders and delivery evidence distinct. No supplier accreditation, credit scoring, guaranteed delivery, payment initiation or unverified reputation ranking. Protect commercial pricing, contact details, bank/payment information and contract documents. Require authorised business roles, change history, dispute evidence and explicit confirmation before sharing or sending purchase requests.

### F-55 — Critical: CRM requires purpose limitation, consent lifecycle and anti-spam safeguards

mod_75 must support lawful/purpose-specific contact collection, consent evidence, withdrawal/suppression, retention limits and correction/deletion. No scraped contacts, unconsented marketing, sensitive profiling, discriminatory segmentation or automatic message sending. Enforce organisation/workspace boundaries, staff role restrictions and export controls; audit access to customer notes and attachments. AI-generated summaries must be labelled and reviewed, with no invented commitments or sensitive inference. Define duplicate merge, record ownership transfer, data-subject requests and breach response.

### F-56 — Medium: Shared boilerplate must be made domain-specific

Some generic workflow and output examples include unrelated artefacts across modules. Before implementation, replace them with module-specific entities, state transitions, input validation and acceptance criteria. Prepare synthetic test vectors for mortality/feed/batch units, alert delivery/revocation, vault permission/recovery, hazardous maintenance escalation, inventory provenance, task conflicts, stale travel data, habit pause/deletion, timezone reminders, debt calculations, statement reconciliation, tax-year boundaries, stock movement/unit conversion, purchase order states and CRM consent suppression. No tests are claimed as executed.

## 4. Cross-module boundary checks

Preserve these distinctions:
- Fisheries/poultry records are not veterinary advice or verified production outcomes.
- Emergency contact storage is not emergency dispatch.
- Family document storage is not authenticity verification or blanket family sharing.
- Household maintenance reminders are not safety certification or permission for hazardous DIY.
- Home inventory is not proof of title, valuation or insurance.
- Family task completion is not independently verified performance.
- Travel itinerary estimates are not tickets, bookings or guaranteed arrival.
- Habit tracking is not diagnosis or behavioural scoring.
- Occasion reminders are not permission to message another person.
- Debt records are not credit scoring, debt collection or legal enforcement.
- Account book imports are not live bank balances or banking transactions.
- Tax records are not professional tax advice or official filing.
- Stock records are not statutory accounts or certified valuation.
- Supplier records are not accreditation or guaranteed delivery.
- CRM data is not permission for unsolicited marketing.
- AI Mitra inherits module permissions, must disclose uncertainty and cannot claim an external action succeeded without provider evidence.

## 5. Status and governance

- All 15 specifications remain Drafting.
- Product/domain and engineering owners remain unassigned.
- Specialist reviews remain pending, including fisheries/veterinary, emergency communications, cryptographic security, home safety, insurance, child/family safeguarding, travel, behavioural design, localisation, financial arithmetic, banking/data protection, taxation, accounting/inventory, procurement and CRM/privacy.
- Module-specific WP-03 capability/API mapping remains pending except the previously reconciled pilot specifications mod_63 and mod_71; those mappings remain provisional and require review.
- Stable Release / Advanced / Supreme Ultra placement remains open.
- No external provider or integration is approved by this review.
- No application implementation, provider integration, CI workflow, executed test suite or APK is created by this review.

## 6. Completion checklist

- [x] Verify canonical IDs and exact names for mod_61–mod_75.
- [x] Review all 15 drafts against scope, data, permissions, offline, integrations, AI Mitra and acceptance criteria.
- [x] Add exact catalogue-name metadata to all 15 specifications.
- [x] Confirm tracker risk fields are populated; no speculative changes made.
- [x] Record domain-specific findings and acceptance-evidence requirements.
- [ ] Complete specialist and independent security/privacy/accessibility reviews.
- [ ] Reconcile module-specific capability/API mappings.
- [ ] Add reviewed test vectors and evidence before implementation.
- [ ] Record accountable owner decisions and release placement.

## 7. Review disposition

**Batch 06 quality review is complete as a documentation review only.** All 15 drafts remain unapproved. Proceed to WP-06 Batch 07 (mod_76–mod_90) while retaining these findings in the cross-batch issue list.
