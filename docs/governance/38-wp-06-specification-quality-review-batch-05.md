# WP-06 — Specification Quality Review, Batch 05

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-06 — Catalogue-wide specification quality review
- Batch: 05
- Scope: mod_46–mod_60 (15 module specifications)
- Review date: 2026-12-26
- Status: Documentation quality review completed; specialist and formal approvals remain pending
- Review basis: Canonical module catalogue, current specification template, tracker and all 15 in-scope drafts

## 1. Executive summary

Reviewed all 15 specifications from mod_46 through mod_60 against canonical identity, specification structure, purpose and exclusions, sensitive data, permissions, offline/sync behaviour, source/provider claims, AI Mitra boundaries, safety and acceptance evidence.

Results:
- All 15 IDs and exact catalogue names checked.
- Added the explicit “Exact catalogue name” document-control field to 14 specifications; mod_55 already contained it.
- 14 specifications use the current 17-section structure.
- mod_55 uses the legacy 11-section structure and requires deliberate migration or an approved section-equivalence map; do not pad with generic boilerplate.
- Existing tracker risk tiers were populated for all 15 modules. No speculative risk-tier changes were made.
- All specifications remain Drafting; no specialist approval, provider approval, implementation or release selection is implied.

## 2. Corrections applied

Added exact catalogue-name metadata to:
- mod_46 — Job Vacancy Finder
- mod_47 — Exam & Admit Card Reminder
- mod_48 — Student Study Assistant
- mod_49 — Online Application Assistant
- mod_50 — Translation & Letter Assistant
- mod_51 — OCR Document Reader
- mod_52 — Voice Typing & Dictation
- mod_53 — Digital Safety Assistant
- mod_54 — Phone & Internet Troubleshooter
- mod_56 — Weather & Rainfall Alert
- mod_57 — Seed & Fertilizer Market Comparison
- mod_58 — Farm Equipment Rental Manager
- mod_59 — Dairy & Livestock Manager
- mod_60 — Farmer Marketplace

mod_55 — Crop Disease Identification Assistant already had the exact catalogue-name field.

## 3. Findings and required follow-up

### F-29 — High: Job and application listings need source legitimacy and anti-fee-fraud controls

mod_46 must distinguish official employer/agency postings, third-party listings and user-submitted leads. Display source, publication/expiry date, location, retrieval time and verification state. Do not guarantee job legitimacy, employment, salary, visa/work eligibility or interview selection. Warn against recruitment fees, deposits, OTP requests and credential collection. Application preparation in mod_49 remains user-controlled; no auto-submit, account login, eligibility guarantee or claim of acceptance. Official portal links and requirements need jurisdiction, source and last-verified metadata.

### F-30 — High: Exam reminders and student learning require strong minor safeguards

- mod_47: candidate identifiers must be masked; exam dates and admit-card release states must be source-labelled. Never access exam accounts, issue/download restricted admit cards or imply a reminder guarantees attendance or successful application.
- mod_48: learning support must encourage understanding, not dishonest completion of graded work. Use age-appropriate content, guardian-authority and consent controls where required, minimal student profiles, safe communications and no behavioural advertising or unsupervised public sharing. Syllabus alignment and factual educational answers need versioned sources and teacher/specialist review where appropriate.

### F-31 — High: Translation and document OCR must preserve source provenance and human review

- mod_50: distinguish translation, transliteration and transcription. Preserve names, dates, amounts, negation, legal references and formatting where possible; explicitly flag uncertainty and untranslatable terms. Ordinary translation is not certified, sworn, legal or medical interpretation. No message is sent without user review and confirmation.
- mod_51: OCR output is uncertain extracted text, not document authentication, identity proof, legal validation or certified transcription. Preserve page order, confidence/low-confidence spans and original-to-output traceability. Test Bengali and other supported scripts, mixed scripts, numerals, handwriting, skew, low light, tables, stamps and degraded scans. User-selected documents require explicit permission, minimised retention and deletion controls.

### F-32 — Critical: Voice capture must be visible, bounded and consent-based

mod_52 correctly excludes always-on recording, covert listening, voice identity verification, call recording and automatic sending. Require clear recording start/stop indicators, microphone permission at point of use, local/remote processing disclosure, audio retention/deletion rules, background interruption handling and no raw audio in logs. Distinguish transcription confidence from certainty; names, amounts, addresses and negation require user review before insertion/export. Bengali, Banglish, Hindi, Hinglish and English speech accuracy must be tested across accents, noise and code-switching.

### F-33 — High: Digital safety guidance must avoid false security assurances

mod_53 may explain suspicious messages and safe next steps, but must not guarantee malware/phishing detection, request credentials, remotely access accounts/devices or impersonate banks/law enforcement. Treat pasted messages, URLs and attachments as untrusted content. Redact tokens, OTPs, phone numbers and identity data before external processing where feasible. For suspected financial fraud, provide current, jurisdiction-appropriate official reporting/contact routes only when verified; never claim a report or account block occurred.

### F-34 — Medium: Troubleshooting must remain reversible and avoid destructive device actions

mod_54 should prioritise safe, reversible checks and clearly identify actions that may interrupt connectivity or remove user data. No remote control, security bypass, device unlocking, factory reset, credential disclosure, SIM replacement or carrier-account modification. Escalation routes must be source-labelled; distinguish user-observed symptoms from confirmed carrier/device faults. Ask confirmation before any step with data-loss, cost or service interruption risk.

### F-35 — Critical: Crop disease suggestions must be regionally validated and non-prescriptive

mod_55 has the legacy structure and a critical provisional risk tier. Image-based candidate causes must be limited to validated crop/region/model combinations and show uncertainty, source/model version and evidence limitations. No diagnosis certainty, pesticide dosage, chemical mixing, treatment guarantee or unsafe agronomy instruction. If evidence is weak, request better observations or refer to a qualified local agriculture expert. Any chemical label/source must be authoritative, current, crop- and jurisdiction-applicable and independently reviewed. Image consent, upload, retention and deletion require explicit controls.

### F-36 — High: Weather alerts must not be presented as guaranteed or authoritative emergency warnings

mod_56 needs authoritative source provenance, geographic coverage, forecast issue time, validity period, retrieval time, uncertainty and stale/unavailable states. Do not replace official severe-weather alerts, issue evacuation orders or infer safe conditions from absence of an alert. Notification scheduling is not proof of delivery or acknowledgement. Location must be coarse/minimised by default; precise location requires explicit need and consent. Test stale feeds, conflicting sources, alert expiry and offline conditions.

### F-37 — High: Agricultural input comparison must not imply product safety, authenticity or agronomic suitability

mod_57 must separate listing claims, seller-provided details, official registration/label evidence and verified facts. Compare unit price, pack size, location, date and seller transparently. Do not prescribe seed/fertilizer choice, dosage, pesticide use, guarantee yield or certify quality/authenticity. Flag suspicious claims and stale listings. Require agricultural-domain review and source/label verification before any safety-related statement.

### F-38 — High: Equipment rentals and livestock records require counterparty, animal-welfare and dispute safeguards

- mod_58: owner confirmation is required for availability, booking and changes. Clearly state rental terms, deposit/refund responsibility, condition evidence, operator competence and insurance as unverified unless independently evidenced. No payment settlement, title guarantee or dispute adjudication. Test double-booking, cancellation, damage reports, offline conflicts and identity/role abuse.
- mod_59: distinguish user-entered observations, estimates, provider-confirmed events and official veterinary records. No veterinary diagnosis, drug/dose prescription, vaccination certification, breeding outcome or guaranteed milk yield. Medication/vaccination reminders do not establish treatment or administration. Urgent animal-welfare concerns need qualified veterinary escalation, not AI diagnosis. Restrict animal-owner/caregiver record access and protect farm/commercial data.

### F-39 — Critical: Farmer marketplace needs trust, moderation, fraud and transaction boundaries

mod_60 must clearly distinguish unverified listings from verified seller identity and confirmed inventory. Require reporting, moderation, seller suspension, dispute evidence, contact privacy, listing expiry, prohibited-goods policy and fraud escalation. No guaranteed product quality, ownership, price, delivery, payment settlement, export compliance, escrow or lending. User-to-user contact and any external payment remain outside platform guarantees unless a separately approved and tested provider contract exists. Protect exact farm location and personal contact details.

### F-40 — Medium: Reusable specification language and evidence need module-specific tailoring

Some drafts include broad generic examples of unrelated outputs, data categories or workflow states. Before implementation, tailor these to each module so that OCR, voice, weather, agriculture and marketplace requirements do not inherit irrelevant assumptions. Prepare synthetic acceptance vectors for job scam patterns, exam source expiry, minor/guardian permissions, translation preservation, OCR script accuracy, voice consent and confidence, suspicious-link handling, destructive troubleshooting confirmation, crop/region model coverage, forecast staleness, input unit pricing, double-booking, animal record provenance and marketplace fraud/reporting. No tests are claimed as executed.

## 4. Cross-module boundary checks

Preserve these distinctions:
- A job listing is not a verified offer; application preparation is not submission or acceptance.
- Exam reminders are not exam-authority notices; study assistance is not dishonest completion of assessed work.
- Translation and OCR are derived outputs requiring review, not certified or authenticated records.
- Voice transcription is not proof of speaker identity or consent to send.
- Digital safety guidance is not a guarantee of detection or remediation.
- Troubleshooting does not authorise remote control, bypasses or destructive resets.
- Crop image analysis is not a definitive diagnosis or chemical prescription.
- Forecasts are not guaranteed local conditions or a substitute for official emergency alerts.
- Product comparison is not agronomic recommendation, authenticity verification or quality certification.
- Rental records do not guarantee availability, condition, payment or insurance.
- Livestock reminders do not prove veterinary treatment or animal health.
- Marketplace listings do not guarantee seller, goods, payment or delivery.
- AI Mitra inherits module permissions and must disclose uncertainty, source freshness and user-confirmation requirements.

## 5. Status and governance

- All 15 specifications remain Drafting.
- Product/domain and engineering owners remain unassigned.
- Specialist reviews remain pending, including employment, education/minor safety, translation/localisation, OCR, speech, cybersecurity, device support, agronomy, meteorology, agricultural inputs, equipment rental, veterinary and marketplace operations.
- Module-specific WP-03 capability/API mapping remains pending for these modules.
- Stable Release / Advanced / Supreme Ultra placement remains open.
- No external provider or model is approved by this review.
- No implementation issue, source code, CI workflow, test execution or APK is created by this review.

## 6. Completion checklist

- [x] Verify canonical IDs and exact names for mod_46–mod_60.
- [x] Review all 15 drafts against scope, data, permissions, offline, integrations, AI Mitra and acceptance criteria.
- [x] Add exact catalogue-name metadata to 14 specifications.
- [x] Confirm tracker risk fields are populated; no speculative changes made.
- [x] Record domain-specific findings and acceptance-evidence requirements.
- [ ] Migrate or equivalence-map legacy mod_55 structure.
- [ ] Complete specialist and independent security/privacy/accessibility reviews.
- [ ] Reconcile module-specific capability/API mappings.
- [ ] Add reviewed test vectors and evidence before implementation.
- [ ] Record accountable owner decisions and release placement.

## 7. Review disposition

**Batch 05 quality review is complete as a documentation review only.** All 15 drafts remain unapproved. Proceed to WP-06 Batch 06 (mod_61–mod_75) while retaining the findings above in the cross-batch issue list.
