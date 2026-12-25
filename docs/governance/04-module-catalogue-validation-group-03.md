# Module Catalogue Validation — Group 03 (mod_41–mod_60)

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-01 — Catalogue validation
- Group: 03 of 05
- Review status: Initial domain, workflow and risk review complete; detailed specifications remain open
- Scope: Existing catalogue entries mod_41–mod_60; exact names and IDs preserved

## 1. Purpose and review limits

This document records initial domain, workflow, safety, privacy, offline and acceptance considerations for the third 20-module group. It is a planning review, not a certification of legal compliance, agronomic accuracy, forecast quality, provider access, institutional acceptance or implementation readiness.

Catalogue inclusion is approved planning scope only. It does not imply Stable Release inclusion or availability of any external API, government portal, market feed, job board, educational content provider or emergency service.

## 2. Group register

| ID | Exact catalogue name | Initial workflow boundary and review focus |
|---|---|---|
| mod_41 | All-in-One Bill Reminder | Let users record billers, due dates, amounts and payment status, with reminders and optional household sharing. A reminder is not a payment. Do not store payment credentials or claim a bill was paid without a verified provider response. Define recurrence, grace-period and duplicate-notification handling; avoid exposing account details in lock-screen notifications. |
| mod_42 | Government Scheme Discovery Assistant | Search and explain schemes using authoritative, region-specific sources with eligibility caveats, source links and last-verified dates. Treat eligibility as a preliminary screening, not an official determination or guarantee. Do not infer sensitive attributes or submit applications without a verified authorised channel and explicit consent. |
| mod_43 | Document Expiry & Renewal Reminder | Track document type, expiry date and user-selected reminder schedule. Keep document images/identifiers optional; reminders should work without uploading the document. Validate date/time zones, recurring reminders and renewal lead times. Protect identity, licence, insurance and travel-document data. |
| mod_44 | Public Grievance & Complaint Assistant | Help users classify an issue, organise evidence and draft a respectful complaint. Filing channels, escalation paths, deadlines and jurisdiction vary; distinguish general guidance from legal advice. No automated public posting or submission without review and confirmation; protect complainant identity and third-party information. |
| mod_45 | Senior Citizen Assistance | Provide accessible navigation, reminders, checklists and user-controlled support/delegation. Do not assume incapacity or transfer account control to a caregiver. Support large text, clear language, voice alternatives and consent-aware emergency contacts. Guard against impersonation, coercion, scams and unauthorised family access. |
| mod_46 | Job Vacancy Finder | Aggregate or link to vacancies only from permitted, identifiable sources; show employer/source, location, date posted, deadline and last-checked status. Do not imply a listing is verified unless checks are defined. Detect likely scams and requests for fees or sensitive documents; applications remain user-reviewed and external. |
| mod_47 | Exam & Admit Card Reminder | Track user-entered or verified exam dates, application deadlines and admit-card availability. Official schedules can change; show source and last verification. Do not claim an admit card is available or download it through unofficial channels. Protect candidate IDs and credentials; never request portal passwords or OTPs. |
| mod_48 | Student Study Assistant | Support explanations, study plans, revision, practice questions and progress tracking. Label generated answers as learning assistance; verify factual content and curriculum alignment. Avoid enabling academic dishonesty, fabricated citations or submission of generated work as the student's own where prohibited. Provide age-appropriate safeguards and privacy controls for minors. |
| mod_49 | Online Application Assistant | Help users understand forms, prepare field values and check completeness. Keep the user in control of final review, declaration, upload, payment and submission. Never invent facts or consent to declarations on the user's behalf. Use only verified official destinations; do not collect portal passwords, OTPs or unnecessary identity data. |
| mod_50 | Translation & Letter Assistant | Translate user-provided content and draft letters while preserving meaning, names, dates, figures and tone. Clearly distinguish translation from transliteration and explain uncertainty for legal/medical/official terminology. Require human review for consequential submissions; handle confidential source text with minimisation and retention controls. |
| mod_51 | OCR Document Reader | Extract text from user-selected images/documents with confidence indicators and correction tools. OCR output is not proof of authenticity or a certified transcription. Protect uploaded files, redact sensitive fields where practical, avoid logging extracted content and disclose cloud processing before transfer. |
| mod_52 | Voice Typing & Dictation | Convert speech to editable text with language selection, punctuation controls and correction. Obtain microphone permission only when needed; indicate recording state and provide stop/delete controls. Speech may be processed locally or remotely depending on implementation; disclose actual processing and retention. Do not treat transcription as a verified identity or consent signature. |
| mod_53 | Digital Safety Assistant | Provide practical guidance on account security, phishing, privacy settings, device safety and incident response. Never request passwords, OTPs, recovery codes or remote-control access. Keep advice current, avoid unsupported claims of device scanning/protection, and provide safe escalation guidance for compromised accounts or financial fraud. |
| mod_54 | Phone & Internet Troubleshooter | Offer stepwise diagnostic guidance for connectivity, device settings and common faults. Clearly separate reversible user actions from risky resets, data deletion or configuration changes; obtain confirmation before destructive steps. Do not claim to detect device/network state without permission and technical evidence. |
| mod_55 | Crop Disease Identification Assistant | Support image-based symptom triage and educational guidance with uncertainty, alternative causes and safe next steps. A photo-based suggestion is not a definitive diagnosis or pesticide prescription. Encourage local agricultural expert/lab confirmation for serious cases; do not recommend restricted chemicals or unsafe dosages. Record crop, growth stage, region and image provenance only with consent. |
| mod_56 | Weather & Rainfall Alert | Display forecast/observation data only from identified, permitted providers; show location, issue time, forecast period and freshness. Distinguish forecast from warning and observation. Do not imply guaranteed conditions; critical alerts need authoritative warning sources, delivery-health monitoring and clear limitations. Location permission must be optional where manual location entry works. |
| mod_57 | Seed & Fertilizer Market Comparison | Compare user-entered or sourced product, pack size, price, unit price, seller, date and availability. Identify source and freshness; do not imply endorsement or guaranteed stock. Agronomic suitability depends on crop, soil, region and authorised recommendations; price comparison must not become unqualified input advice. Disclose sponsored placement if introduced. |
| mod_58 | Farm Equipment Rental Manager | Manage equipment listings, availability requests, rental periods, rates and handover records. Verify owner/provider identity and clarify that a listing is not a confirmed booking until both parties agree. Define deposits, cancellation, damage, safety inspection, dispute and payment handling; do not hold funds without a compliant payment design. |
| mod_59 | Dairy & Livestock Manager | Record animal profiles, breeding/calving, feed, milk yield, vaccination and veterinary visits as user-entered records. Health events and productivity data are sensitive business/farm records. Reminders do not replace veterinary diagnosis or treatment; ensure units, dates, animal identity and shared-worker permissions are reliable. |
| mod_60 | Farmer Marketplace | Enable discovery/listing of agricultural goods or services with seller verification, listing moderation, clear prices/units, location privacy and dispute reporting. Define whether transactions are merely referrals or platform-facilitated; do not claim payment, delivery or quality assurance without evidence. Prevent counterfeit inputs, unsafe products, misleading claims and abusive contact. |

## 3. Cross-module requirements

### 3.1 Source provenance and freshness

Modules that surface changing external information (mod_42, mod_44, mod_46, mod_47, mod_49, mod_53, mod_55, mod_56, mod_57 and mod_60) must identify the source, applicable geography, retrieval/verification time and known limitations. If data is cached, stale or unavailable, label it accordingly. Search results or AI-generated summaries must not be presented as official confirmation.

### 3.2 Safety-critical and vulnerable-user considerations

- Government, grievance and application workflows: mod_42, mod_44 and mod_49.
- Older adults and delegated support: mod_45.
- Students and minors: mod_47 and mod_48.
- Identity and document processing: mod_43, mod_47, mod_49 and mod_51.
- Device/account security: mod_52, mod_53 and mod_54.
- Agriculture and livelihood: mod_55–mod_60.

Apply data minimisation, least privilege, explicit consent, secure local/server storage, retention/deletion controls, audit of sensitive access and protection against coercive sharing. Family or caregiver roles must not automatically grant access to an adult's records. Avoid sensitive content in notification previews, logs and analytics by default.

### 3.3 AI Mitra boundaries

AI Mitra may explain options, guide navigation, draft text, summarise verified source material and help users complete reversible steps. It must distinguish sourced facts from generated suggestions, expose uncertainty and let users correct outputs. It must not submit applications, make declarations, pay fees, alter security settings, contact third parties, publish listings or book equipment without explicit confirmation and an authorised integration. It cannot replace qualified agricultural, veterinary, legal, educational or cybersecurity professionals.

### 3.4 Offline classification

| Offline class | Candidate modules | Minimum expected behaviour |
|---|---|---|
| Offline-capable core | mod_41, mod_43, mod_45, mod_47, mod_48, mod_50, mod_52, mod_59 | Local reminders, user-entered records, saved study material, draft/translation work where local capability exists, and clear sync state. Speech recognition and translation availability depend on installed/local models and must be disclosed. |
| Offline-assisted | mod_44, mod_49, mod_51, mod_53, mod_54, mod_58, mod_60 | Cached checklists/guides, local draft preparation, local OCR where supported, saved listings/records and queued user edits. Official destinations, current threat guidance, cloud OCR, live availability and transactions require connectivity. |
| Online/provider-dependent | mod_42, mod_46, mod_55, mod_56, mod_57 | Current scheme/job/weather/market information, image-model analysis and live comparison require current provider data or online processing. Clearly label cached content and unavailable sources. |

This classification is provisional. Each module specification must define precisely which actions work offline, local data protection, queue/idempotency behaviour, sync conflict handling and actions that must never be queued automatically.

## 4. Initial acceptance criteria

1. Exact module IDs and catalogue names are preserved in metadata, navigation and tests.
2. Every external result includes source identity and freshness metadata where applicable.
3. Unverified, stale, incomplete or unavailable data is visibly distinguished from current/official data.
4. No official submission, payment, booking, publication or completion status is claimed without confirmed provider evidence.
5. User-facing advice identifies uncertainty and escalation paths for high-impact cases.
6. Permissions are requested just in time; location, microphone, camera and file access remain optional unless an explicitly requested feature requires them.
7. Sensitive content is excluded from logs, analytics and notification previews by default.
8. Users can review, correct, export and delete their data and generated drafts, subject to clearly disclosed retention requirements.
9. AI Mitra actions are permission-checked; consequential or externally visible actions require explicit confirmation.
10. Offline actions show local, pending, synced or failed state accurately; conflicts never silently overwrite user data.
11. Bengali, Banglish, Hindi, Hinglish and English are tested for task accuracy, script handling, pronunciation/transcription and accessible wording.
12. Domain-specific safety tests cover older adults, minors, scams, agricultural uncertainty and misleading marketplace listings.

## 5. Open decisions and validation dependencies

- Define authoritative scheme, grievance, exam, job and public-service source registers, regional coverage and update cadence.
- Decide whether job discovery uses approved feeds, curated links or user-submitted listings; establish scam moderation and reporting.
- Define minor/student account and guardian-consent model for education features.
- Establish OCR processing modes, supported formats/languages, confidence thresholds and deletion guarantees.
- Validate local versus cloud speech/translation capabilities on supported Android/web devices and document recording/retention behaviour.
- Define the scope and escalation playbook for digital safety incidents without implying endpoint protection or professional incident response.
- Establish safe agricultural knowledge sources, crop/region coverage, image-quality thresholds and expert referral pathways for mod_55.
- Identify authoritative weather warning/forecast providers and service-level/failure behaviour for mod_56.
- Define comparable units, seller/source verification, freshness and conflict-of-interest disclosures for mod_57.
- Define seller/provider verification, listing moderation, payments boundary, cancellation and dispute processes for mod_58 and mod_60.
- Determine ownership, permissions and retention for farm and livestock records in mod_59.
- Complete threat modelling, offline tests, language evaluation and release prioritisation before implementation.

## 6. Group 03 disposition

| Review dimension | Result |
|---|---|
| Catalogue identity | 20 exact IDs and names checked against the master catalogue |
| Initial domain/workflow review | Completed at planning level |
| External source/provider validation | Open; source and regional coverage required |
| Privacy and security | Risks identified; module-level reviews required |
| Safety and professional boundaries | Initial boundaries recorded; expert validation required |
| Offline classification | Provisional; per-action specifications required |
| AI Mitra boundaries | Common controls defined; per-module tool contracts pending |
| Stable Release inclusion | Not decided by this review |
| Implementation readiness | Not established |

**Conclusion:** Group 03 has passed an initial planning-level review only. This report does not certify source accuracy, legal compliance, agronomic or weather reliability, provider availability, marketplace safety, implementation readiness or Stable Release inclusion.

## 7. Next WP-01 group

Proceed to Group 04: mod_61–mod_80. Note that the group boundary intentionally begins with mod_61 because Group 03 covers mod_41–mod_60; the next group should be mod_61–mod_80 to maintain contiguous coverage without changing any module IDs.
