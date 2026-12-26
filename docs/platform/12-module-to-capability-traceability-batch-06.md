# WP-07 — Module-to-Capability Traceability, Batch 06

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — 102 × 38 capability traceability
- Batch: 06
- Module scope: mod_51–mod_60
- Status: Proposed mapping for product/domain and architecture review; not approved

## 1. Classification rules

Each capability is classified exactly once per module:
- **R — Required:** needed for the specified baseline workflow or a platform-wide mandatory non-functional control.
- **O — Optional:** user-selected enhancement that does not block the core workflow.
- **C — Conditional:** applies only if a separately specified feature, source, provider, permission or approval gate is enabled.
- **N — Not applicable:** no module-specific consumption is justified by the current draft.

The 38 capability IDs and exact names remain those in the shared capability register. Capability 05 document creation/export is distinct from capability 33 structured data import/export. Capability 09 local reminder scheduling is distinct from capability 27 remote push/SMS/email delivery. Capability 22 authenticity verification, 23 eSign, 24 government gateway and 25 DigiLocker are separate, gated adapters. OCR is not authentication; speech transcription is not voice identity verification.

## 2. Compact 38-capability mapping

| Module | Required (R) | Optional (O) | Conditional (C) | Not applicable (N) |
|---|---|---|---|---|
| mod_51 OCR Document Reader | 02, 03, 06, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 |  | 05, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_52 Voice Typing & Dictation | 02, 03, 07, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 13, 19, 29, 31, 32 | 05 | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38 |
| mod_53 Digital Safety Assistant | 02, 03, 04, 10, 16, 17, 18, 34, 36, 37 | 01, 07, 13, 19, 29, 31, 32 | 05, 35 | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 38 |
| mod_54 Phone & Internet Troubleshooter | 02, 03, 04, 10, 16, 17, 18, 34, 36, 37 | 01, 07, 13, 19, 29, 31, 32 | 05, 06, 27, 33 | 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 35, 38 |
| mod_55 Crop Disease Identification Assistant | 02, 03, 04, 10, 16, 17, 18, 34, 36, 37 | 01, 07, 13, 19, 29, 31, 32 | 05, 33 | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 35, 38 |
| mod_56 Weather & Rainfall Alert | 02, 03, 10, 12, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 30, 31, 32 | 09, 27 | 05, 06, 08, 11, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 33, 35, 38 |
| mod_57 Seed & Fertilizer Market Comparison | 02, 03, 10, 12, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 30, 31, 32 | 35 | 05, 06, 08, 09, 11, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 33, 38 |
| mod_58 Farm Equipment Rental Manager | 02, 03, 08, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 09, 12, 27, 33, 35 | 05, 06, 11, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 38 |
| mod_59 Dairy & Livestock Manager | 02, 03, 08, 09, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 13, 19, 29, 31, 32 | 27, 33 | 05, 06, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 30, 35, 38 |
| mod_60 Farmer Marketplace | 02, 03, 08, 10, 12, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 29, 30, 31, 32 | 09, 11, 26, 27, 33, 35 | 05, 06, 14, 15, 20, 21, 22, 23, 24, 25, 28, 38 |

## 3. Module-specific rationale and conditions

### mod_51 — OCR Document Reader
User-selected document/image capture, OCR extraction, confidence and human correction make OCR and secure processing core. Capability 05 remains conditional for document/PDF export. Authenticity verification (22), remote notification delivery (27) and structured data import/export (33) are Not applicable to the current OCR extraction/correction workflow. OCR itself never authenticates or certifies a document.

### mod_52 — Voice Typing & Dictation
Microphone permission, speech transcription, review and confirmed insertion are core. Capability 05 remains conditional for separately requested document/PDF export. OCR (06), remote notification delivery (27) and structured data import/export (33) are Not applicable to the current microphone-to-reviewed-text workflow. No always-on recording, voice identity proof or automatic send.

### mod_53 — Digital Safety Assistant
Safety education, suspicious-message review and bounded AI explanations are core. Capability 35 remains conditional only for explainable, user-requested suspicious-message risk signals subject to human review. OCR (06), document authenticity adapters (22), remote notification delivery (27) and structured import/export (33) are Not applicable to the current user-described incident and pasted-message workflow. Never promise malware detection or take control of accounts/devices.

### mod_54 — Phone & Internet Troubleshooter
Safe, reversible troubleshooting guidance and user-reviewed steps are core. AI explanation is useful optional support; document/export and OCR apply only when user deliberately attaches diagnostic evidence. No remote control, destructive reset, credential capture or unsupported carrier diagnosis.

### mod_55 — Crop Disease Identification Assistant
Crop issue identification support is high-risk and must present uncertainty, provenance and safe escalation; no pesticide dosage or definitive diagnosis. AI assistance, reference/OCR inputs, export, remote delivery, structured data and risk warnings are conditional or optional, subject to agronomist review and locally validated sources.

### mod_56 — Weather & Rainfall Alert
Weather/rainfall awareness depends on selected location/region, source freshness and clear forecast uncertainty. Capability 12 is Required; local reminder scheduling (09) and approved remote alert delivery (27) remain Conditional. Structured data import/export (33) and advanced fraud/risk detection (35) are Not applicable to the current forecast, cache and alert-preference scope. Never present forecasts as guarantees or replace official severe-weather/emergency alerts.

### mod_57 — Seed & Fertilizer Market Comparison
Seed/fertilizer product and price comparison needs source/date/location context and clear distinction between seller claims, user observations and verified data. Capability 12 is Required and capability 35 remains Conditional for explainable seller/listing risk signals with human review. OCR (06), reminders (09), remote delivery (27) and structured import/export (33) are Not applicable to the current listing and price-comparison scope. No authenticity or agronomic suitability guarantee.

### mod_58 — Farm Equipment Rental Manager
Equipment rental records, availability, agreements and consented sharing require controlled family/business access and reliable offline recordkeeping. Booking/reminder notifications, location search, structured import/export and fraud signals are conditional. No payment settlement, equipment safety certification or dispute adjudication.

### mod_59 — Dairy & Livestock Manager
Animal profiles, production/feed/breeding records and routine schedules require privacy, offline data, reminders (09) and controlled access. Remote delivery (27) and structured import/export (33) remain Conditional. OCR (06), family emergency alerts (28) and advanced fraud/risk detection (35) are Not applicable to current animal-recordkeeping. No veterinary diagnosis, treatment prescription, animal-health certification or guaranteed yield.

### mod_60 — Farmer Marketplace
Marketplace listings, discovery and counterparty coordination require location/search, record-level access, privacy and offline/sync controls. Payment adapters, remote notifications, structured import/export and risk signals are conditional. No guarantee of seller identity, quality, settlement, delivery or export compliance.

## 4. Cross-cutting interpretation

Capabilities 02, 03, 10, 16, 17, 18, 34, 36 and 37 are treated as required platform baseline controls in this batch. Capability 04 is required where AI guidance is central to the module's defined workflow (mod_53–mod_55). Domain-specific capabilities are not implied to be available merely because they are classified Required, Optional or Conditional. External providers, data feeds and adapters remain unapproved until eligibility, legal basis, consent, security and test evidence are reviewed.

## 5. Review and approval gates

- Product/domain owner review: Pending.
- Architecture/platform owner review: Pending.
- Security/privacy review: Pending according to module risk.
- Specialist review: Pending for OCR/document handling, speech/audio privacy, digital fraud, device support, agronomy/crop protection, meteorology and emergency communication, agricultural inputs, equipment rental, animal welfare/veterinary boundaries and marketplace trust.
- API/event contracts, source provenance, offline behaviour and test evidence: Pending.
- All mappings are proposals, not approved implementation dependencies.

## 6. Acceptance checklist

- [x] All 38 capability IDs classified once for each of the 10 modules.
- [x] Required, Optional, Conditional and Not applicable meanings retained.
- [x] OCR separated from authenticity verification.
- [x] Speech transcription separated from voice identity verification.
- [x] Local reminders separated from remote notification delivery.
- [x] Agriculture, animal welfare, fraud and marketplace boundaries recorded.
- [ ] Product/domain owners review each mapping.
- [ ] Architecture owners approve capability contracts and ownership.
- [ ] Security/privacy and specialist reviewers approve relevant data flows.
- [ ] API/event schemas, offline tests and acceptance evidence completed.

**Disposition:** Batch 06 is a complete proposed classification for mod_51–mod_60 only. It does not complete the 102 × 38 matrix, approve any capability, authorise external integrations, select Stable Release scope or establish implementation readiness.
