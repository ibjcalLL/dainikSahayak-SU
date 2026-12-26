# WP-07 — Module-to-Capability Traceability, Batch 10

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — 102 × 38 capability traceability
- Batch: 10
- Module scope: mod_91–mod_100
- Status: Proposed mapping for product/domain and architecture review; not approved

## 1. Classification rules

Each of the 38 shared capabilities is classified exactly once per module:
- **R — Required:** needed for the workflow or mandatory platform-wide non-functional control.
- **O — Optional:** user-selected enhancement that does not block the core workflow.
- **C — Conditional:** applies only when a separately specified feature, permission, source, provider or approval gate is enabled.
- **N — Not applicable:** no justified module-specific consumption in the current draft.

Document/PDF creation (05) is distinct from OCR (06) and structured import/export (33). Local reminders (09) are distinct from remote notification delivery (27). Authenticity (22), eSign (23), government gateway (24) and DigiLocker (25) are separate adapters, not assumed integrations. Search results, OCR output, decoded QR content and user-entered status are not proof of official verification.

## 2. Compact 38-capability mapping

| Module | Required (R) | Optional (O) | Conditional (C) | Not applicable (N) |
|---|---|---|---|---|
| mod_91 Farmer Cooperative & Group Manager | 02, 03, 10, 12, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 20, 31, 32 | 08, 09, 27, 33 | 05, 06, 11, 14, 15, 21, 22, 23, 24, 25, 26, 28, 29, 30, 35, 38 |
| mod_92 Government Application Status Tracker | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 09, 19, 31, 32 | 24, 27, 33 | 05, 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 25, 26, 28, 29, 30, 35, 38 |
| mod_93 RTI Application Drafting Assistant | 02, 03, 05, 10, 13, 16, 17, 18, 21, 34, 36, 37 | 01, 04, 07, 19, 31, 32 | 06, 09, 11, 22, 24, 25, 27, 33 | 08, 12, 14, 15, 20, 23, 26, 28, 29, 30, 35, 38 |
| mod_94 Consumer Rights & Complaint Assistant | 02, 03, 05, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 31, 32 | 09, 27 | 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 33, 35, 38 |
| mod_95 Legal Notice & Reply Draft Assistant | 02, 03, 05, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 31, 32 | 27 | 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 33, 35, 38 |
| mod_96 Public Service Directory | 02, 03, 10, 12, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 30, 31, 32 | 06, 27, 33 | 05, 08, 09, 11, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 35, 38 |
| mod_97 Email & Message Drafting Assistant | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 31, 32 | 06, 27, 33 | 08, 09, 11, 12, 13, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 35, 38 |
| mod_98 Image & Document Editing Studio | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 31, 32 | 06, 22, 33 | 08, 09, 11, 12, 13, 14, 15, 20, 21, 23, 24, 25, 26, 27, 28, 29, 30, 35, 38 |
| mod_99 QR Code & Barcode Utility | 02, 03, 05, 10, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 31, 32 | 06, 27, 33, 35 | 08, 09, 11, 12, 13, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 38 |
| mod_100 Password & Digital Account Safety Manager | 02, 03, 10, 13, 16, 17, 18, 34, 36, 37 | 01, 04, 07, 19, 31, 32 | 27 | 05, 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 33, 35, 38 |

## 3. Module-specific rationale and conditions

### mod_91 — Farmer Cooperative & Group Manager
Search and locality-aware group context support member, meeting and activity records; secure offline records, consent, privacy, audit, backup and accessible low-bandwidth use are mandatory. Family/group sharing, task automation, local/remote reminders, payment adapters, import/export and risk signals are gated by member acceptance, delegated roles and explicit transaction authorisation. Ledger statements remain internal records, not statutory audits or proof of payment.

### mod_92 — Government Application Status Tracker
Searchable private timelines, secure local storage, privacy, audit and offline access are required. AI explanation and local reminders are optional; OCR/import, government adapters and remote notifications are conditional on approved authorised sources and user consent. No portal scraping, credential/OTP capture, application submission or unverified status claims.

### mod_93 — RTI Application Drafting Assistant
Editable document/PDF output and search are core to preparing a request; privacy, offline drafts and data governance are mandatory. OCR, local reminders, fee payment, authenticity, government/DigiLocker and remote notices are conditional only when supported by current jurisdictional sources and authorised providers. Export is not submission; no legal advice or guarantee of disclosure.

### mod_94 — Consumer Rights & Complaint Assistant
Editable complaint documents and search are core; privacy, offline records and provenance are mandatory. OCR/evidence extraction, reminders, fee/payment, authenticity, government/consumer-platform gateways, remote notices and import/export are conditional on jurisdiction, provider approval and user confirmation. No adjudication, guaranteed remedy, chargeback or unsupported allegation.

### mod_95 — Legal Notice & Reply Draft Assistant
Editable legal draft/document output and searchable matter records are core, alongside strict privacy, access control, audit and offline safeguards. OCR, reminders, eSign, authenticity, government gateway, DigiLocker and remote delivery are conditional and require qualified legal review, jurisdiction validation and explicit authority. No legal representation, fabricated law/citations or deadline guarantee.

### mod_96 — Public Service Directory
Search and location-aware discovery are core, with verified source metadata, privacy, secure caching, correction/moderation and accessibility controls. AI ranking/recommendations and dashboards are optional; OCR/import, remote alerts and risk detection are conditional. Listings must distinguish official, community-submitted and unverified data; no emergency dispatch or implied endorsement.

### mod_97 — Email & Message Drafting Assistant
Draft creation, editing, language support and privacy controls are core; local drafts should remain usable offline. AI writing and translation may be optional enhancement; remote notifications/provider draft save and import/export are conditional. Sending must remain a distinct explicit user action; no unsolicited bulk messaging, impersonation or delivery/read claims.

### mod_98 — Image & Document Editing Studio
Document/image editing and PDF/document output are core; secure handling, privacy, audit, offline processing and recovery are mandatory. OCR and import/export are conditional by supported formats and consent; authenticity verification is not implied by editing. Preserve originals, securely remove redacted content and label exports as edited copies.

### mod_99 — QR Code & Barcode Utility
QR/barcode generation, scanning and printable output are core; camera permission, secure handling, privacy and offline operation are mandatory. OCR/import, remote sync and risk signals are conditional; decoded URLs must be previewed and never auto-opened. A successful decode is not a safety or payment verification.

### mod_100 — Password & Digital Account Safety Manager
Searchable non-secret account-safety checklists, privacy controls, secure local storage, offline access, audit and recovery are required. AI explanations and reminders are optional; external source feeds, remote notifications, import/export and fraud/risk signals are conditional. Strictly no password vault, password/passkey/recovery-code/OTP/PIN/CVV/private-key storage, autofill, credential testing or third-party login.

## 4. Cross-cutting interpretation

Cooperative membership requires invitation acceptance, role scoping, member-visible corrections and transparent dispute states; group membership is not blanket access or statutory governance approval. Government application tracking must use manual user-entered updates unless an authorised provider confirms status; never scrape portals or collect credentials/OTPs. RTI, consumer and legal drafting must show jurisdiction, current source dates, editable drafts and clear professional/legal boundaries; exporting a document does not submit it. Public directory listings need source, verification date, moderation and expiry controls. Email/message workflows must never send without explicit review of recipients and complete content. Document editing must preserve originals, make redaction irreversible in exported bytes and label edited copies. QR scanning must preview destinations before any user-initiated open. mod_100 remains a non-secret Digital Account Safety Assistant, not a password vault.

## 5. Review and approval gates

- Product/domain owner review: Pending.
- Architecture/platform owner review: Pending.
- Security/privacy review: Pending; priority attention to cooperative member records, identity/application references, legal/consumer evidence, public directory moderation, message content and account-safety data.
- Specialist review: Pending for cooperative governance/member rights and accounting semantics (mod_91); government source and agency authorisation (mod_92); RTI jurisdiction/procedure (mod_93); consumer remedies and evidence (mod_94); qualified legal review and deadline rules (mod_95); directory verification and safety escalation (mod_96); messaging consent and provider controls (mod_97); secure parsing, redaction and evidentiary integrity (mod_98); QR phishing and camera privacy (mod_99); cryptography and account-safety scope (mod_100).
- Source provenance, jurisdiction, API/event contracts, offline behaviour, test vectors and acceptance evidence: Pending.
- All mappings remain proposals, not approved implementation dependencies.

## 6. Acceptance checklist

- [x] All 38 capability IDs classified once for each of the 10 modules.
- [x] R/O/C/N partitions validated without overlap or omissions.
- [x] External actions distinguished from local drafts, exports and user-entered status.
- [x] Government, legal, consumer and cooperative authority limits recorded.
- [x] Document, QR and account-safety security boundaries recorded.
- [ ] Product/domain owners review each mapping.
- [ ] Architecture owners approve capability contracts and ownership.
- [ ] Security/privacy and specialist reviewers approve relevant data flows.
- [ ] Source evidence, offline tests, golden vectors and acceptance evidence completed.

**Disposition:** Batch 10 is a complete proposed classification for mod_91–mod_100 only. It does not complete the 102 × 38 matrix, approve any capability, authorise external integrations, select Stable Release scope or establish implementation readiness.
