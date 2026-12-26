# WP-07 — R3 High Semantic Review, Wave B

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-07 — Capability traceability and specification reconciliation
- Review wave: R3 High, Wave B (five modules)
- Review date: 2026-12-26
- Status: First-pass semantic review and proposed mapping refinements recorded; independent approval pending
- Modules: mod_04, mod_05, mod_07, mod_08, mod_09

## 1. Scope and method

Reviewed each current module specification against its declared workflows, exclusions, data and permission model, acceptance criteria and corresponding 38-capability R/O/C/N mapping. Refinements remove platform capabilities inferred from generic phrases such as "notifications", "export" or "risk controls" when the module does not define a corresponding workflow.

This is an internal first-pass semantic review. It is not tax/legal advice, public-safety authorisation, domain-specialist sign-off, security certification, provider approval, implementation validation or release authorisation.

## 2. Module dispositions

| Module | Proposed refinements | Principal boundary / remaining gate |
|---|---|---|
| mod_04 House / Shop Rent Agreement Draft | Capability 33 moved C → N. | PDF/document output is capability 05, not structured data import/export 33. No eSign, registration or legal-validity guarantee. Jurisdiction-specific legal and stamp-duty claims require authoritative dated sources and qualified review. |
| mod_05 Lost Mobile / Document Police Complaint Draft | Capability 33 moved C → N; capability 27 remains C with narrower rationale. | Complaint/PDF export is not structured data exchange. Capability 27 is only a future user-requested reminder/support channel; it cannot submit a police complaint. No emergency response, FIR filing, device tracking, SIM block or remote wipe. |
| mod_07 Cash Memo / GST-Ready Retail Bill | Capabilities 11, 26, 27, 33 and 35 moved to N (11/26 C → N; 27/33 C → N; 35 O → N). | Invoice creation and local issue are not payment settlement, notification delivery, structured import/export or advanced fraud detection. GST/tax calculations require current jurisdictional rules, approved rule versions and golden vectors. |
| mod_08 Customer Udhaar (Credit) Ledger & Reminder | Capability 33 moved C → N; capability 35 moved O → N; capability 27 remains C. | Ledger statement/document export is not structured data exchange. Duplicate-entry checks are deterministic ledger validation, not fraud scoring. Remote reminder delivery requires exact recipient/content review and explicit confirmation. No credit scoring or coercive collection. |
| mod_09 Staff / Worker Monthly Salary Slip | Capabilities 27 and 33 moved C → N. | Current scope is local employer-entered salary calculation and payslip export; remote delivery and structured payroll import/export are not specified. No payroll disbursement, statutory deduction determination or payment confirmation. |

## 3. Findings added to the consolidated remediation register

### WP07-R105 — Rent agreement document export is not structured data exchange (mod_04)

- The current workflow creates editable residential/commercial draft agreements, clause explanations, missing-field checks and document export.
- No structured schema import/export workflow is specified; capability 33 is proposed N.
- Jurisdiction-specific clauses, stamp-duty and registration information must remain source-dated, clearly qualified and subject to specialist review. No eSign, registration or enforceability claim.

### WP07-R106 — Police complaint drafting does not justify structured import/export (mod_05)

- The current workflow captures user-stated lost-property facts, creates a complaint draft and offers source-dated channel guidance.
- Capability 33 is proposed N because printable complaint/document output is not structured data exchange.
- Capability 27 remains conditional only for a future, approved user-requested reminder/support notification; no complaint submission or police integration is implied.
- No emergency dispatch, device tracking, SIM block, remote wipe, FIR registration or recovery guarantee.

### WP07-R107 — Retail billing does not imply payment, notification, data-exchange or fraud engines (mod_07)

- The baseline owns invoice snapshots, decimal-safe calculations, local issue, correction/void history and document export.
- Capabilities 11, 26, 27, 33 and 35 are proposed N. Payment settlement, remote delivery, structured data import/export and fraud scoring are not in the defined workflow.
- GST-ready wording must not be presented as a compliance guarantee. Tax modes, rates, HSN/SAC, rounding and invoice-type rules require qualified tax/accounting review and versioned golden vectors.

### WP07-R108 — Customer credit ledger validation is not fraud detection or structured data exchange (mod_08)

- The module records immutable credit/repayment entries, calculates balances and prepares respectful reminder drafts.
- Capability 33 is proposed N because no structured import/export schema is defined; capability 35 is proposed N because duplicate/unusual-entry checks are ledger integrity controls, not an advanced fraud engine.
- Capability 27 remains conditional for a separately approved remote reminder channel with exact recipient/message preview, consent and delivery-state distinction.
- No credit scoring, automated debt collection, threats, bank reconciliation or payment collection.

### WP07-R109 — Payslip export does not imply remote delivery or payroll data exchange (mod_09)

- The module calculates employer-entered earnings/deductions and prepares draft/final salary statements with revision history.
- Capabilities 27 and 33 are proposed N because no remote delivery or structured payroll import/export workflow is specified.
- No payroll disbursement, statutory deduction determination without expert-approved current rules, employee surveillance or claim that a payslip proves payment.
- Independent payroll/accounting/legal and privacy/security review remains mandatory.

## 4. Positive controls retained

- mod_04: draft labels, no invented clauses/facts, jurisdiction/source dates, party preview and qualified legal review.
- mod_05: factuality, unknown fields left blank, masked identifiers, source freshness and no official submission claims.
- mod_07: decimal-safe arithmetic, explicit tax assumptions, immutable issued snapshots, append-only correction/void history and distinction between cash memo and tax invoice.
- mod_08: immutable transactions, deterministic balance allocation, respectful reminder language, exact-recipient confirmation, role-scoped customer records and audit.
- mod_09: itemised calculation, employer review, version history, draft/final distinction, employee/employer role access and no payment-confirmation claim.
- All five: privacy-safe telemetry, least privilege, encryption, offline/sync integrity, explicit sharing/deletion confirmation and no false provider-success claims.

## 5. Artefact and tracker reconciliation

- Updated five module specification capability sections and first-pass review status.
- Updated five mapping rows in WP-07 Batch 01; each row retains all 38 unique capability IDs exactly once.
- Updated tracker rows to record first-pass R3 High Wave B semantic review complete; specification status remains Draft and release decisions remain Open.
- Updated capability-to-module matrix consumer lists and documentation index.
- Added WP07-R105–R109 to the consolidated remediation register; all remain Open.

## 6. Acceptance and closure conditions

- [x] Five R3 High module drafts and mapping rows reviewed against actual scope.
- [x] Unsupported capability assignments refined with explicit rationale.
- [x] All five mapping rows retain 38 unique capability IDs with no overlap or omission.
- [x] Specifications, tracker and traceability artefacts reconciled.
- [ ] Product/domain and engineering owners assigned.
- [ ] Independent legal, public-safety, tax/accounting, payroll, security and privacy specialists sign off.
- [ ] Jurisdiction/source evidence and tax calculation golden vectors approved where applicable.
- [ ] Synthetic tests, abuse tests, localisation/accessibility and recovery evidence accepted.
- [ ] Residual risk owners and final risk tiers confirmed.

**Disposition:** First-pass R3 High semantic review complete for mod_04, mod_05, mod_07, mod_08 and mod_09. WP07-R105–R109 are Open. WP07-R005 remains Open. No module is approved, implemented, tested or released by this review.
