# WP-06 Specification Quality Review — Batch 08 (Final Module Group)

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-06 — Detailed module specification quality review
- Batch: 08 — final catalogue group
- Modules reviewed: mod_91–mod_102 (12 specifications)
- Review date: 2026-12-26
- Disposition: Final group reviewed; structural and metadata corrections recorded; all specifications remain drafts.

## 1. Review scope

Reviewed all twelve specifications against the canonical catalogue, current 17-section template, tracker and cross-platform security/safety principles. Checks covered exact ID/name, purpose/scope, workflows, data and provenance, roles/consent, offline/sync, integrations, AI Mitra boundaries, UX/localisation, safety, acceptance criteria, ownership and release status.

Canonical names were checked against `docs/modules/01-master-service-module-catalogue.md`. Risk tiers were checked against `docs/modules/module-specification-tracker.md`; no changes were justified by this pass. Capability mappings remain pending except the existing WP-03 pilot reconciliations recorded in the tracker.

## 2. Results

| Check | Result |
|---|---:|
| Specifications reviewed | 12/12 |
| Canonical IDs and names checked | 12/12 |
| Exact catalogue-name metadata added | 2 (mod_95, mod_102) |
| Exact catalogue-name metadata already present | 10 |
| Current 17-section structure | 2 (mod_95, mod_102) |
| Compact structures requiring migration/equivalence review | 10 |
| Tracker risk tiers checked | 12/12; no edits required |
| Formal approvals or implementation | None |

The ten compact specifications are mod_91–mod_94 and mod_96–mod_101. They contain useful module-specific content, but do not match the canonical 17-section structure. Migrate them or create an explicitly reviewed section-equivalence map. Preserve substantive content; do not fill gaps with generic boilerplate.

## 3. Findings

### F-42 — High: Cooperative governance, member rights and ledger transparency
**Affected:** mod_91.

Group creation, membership, office-bearer authority, voting/meeting records and contribution/distribution ledgers need explicit governance rules. Members must be able to see relevant records and request corrections; access must be role-scoped, auditable and revocable. Prevent unauthorised disclosure of member identity, landholding, finances or contact details. Distinguish proposed, approved, accrued and settled amounts.

### F-43 — Critical: Government status provenance and credential boundaries
**Affected:** mod_92.

Manual user-entered updates and verified provider responses must remain visibly distinct, timestamped and attributable. Do not scrape portals, capture OTPs or collect government credentials. A reminder or locally saved status is not an agency update. Any provider integration requires verified eligibility, terms, security and consent.

### F-44 — High: RTI drafting requires jurisdiction and procedure accuracy
**Affected:** mod_93.

Identify the appropriate public authority and applicable RTI regime using current authoritative sources. Explain fee, language, filing channel, exemptions, timelines and appeal routes with jurisdiction/source dates. Draft only from user-supplied facts; do not promise disclosure, legal outcome or submission. Avoid exposing third-party personal information unnecessarily.

### F-45 — High: Consumer complaints need factuality and remedy boundaries
**Affected:** mod_94.

Separate user-reported facts, documentary evidence, seller/provider statements and verified outcomes. Avoid invented allegations, threats or guaranteed compensation. Channel, limitation period and remedy information must be current and jurisdiction-specific. Preserve receipts and original evidence; minimise disclosure of payment, identity and contact data.

### F-46 — Critical: Legal notice/reply drafting requires qualified legal review
**Affected:** mod_95.

The 17-section pilot is structurally complete, but legal content must remain a draft-support tool, not legal representation or advice. Never invent facts, deadlines, statutes, case citations or admissions. Require jurisdiction and date context, source provenance, clear uncertainty, user review and referral to qualified counsel for consequential matters. Preserve original notices and evidence.

### F-47 — High: Public-service directory freshness and verification
**Affected:** mod_96.

Each listing needs source, verification status, last-checked date, jurisdiction/location and correction/reporting route. Emergency numbers and public facility details require a higher verification standard and escalation for stale/contradictory information. Do not expose private staff contact details or imply endorsement. Distinguish official listings from community-submitted suggestions.

### F-48 — High: Message drafting must not silently send or misaddress
**Affected:** mod_97.

Keep recipient, channel, attachments and final content under user control. Drafting, saving, queued sending, provider acceptance and delivery/read states must be distinct. Confirm before sending, especially for bulk, sensitive or consequential messages. Prevent accidental disclosure through wrong-recipient suggestions, quoted history, attachments or AI context.

### F-49 — High: Image/document editing must preserve evidentiary integrity
**Affected:** mod_98.

Keep originals immutable and edits traceable. Redaction must remove underlying content/metadata rather than merely overlaying a visual block; provide a verification preview. Clearly label edited copies and prohibit deceptive alteration of official, financial, medical or legal evidence. Warn about lossy transformations and preserve provenance where required.

### F-50 — High: QR/barcode scanning needs anti-phishing and data minimisation
**Affected:** mod_99.

Treat decoded content as untrusted. Preview destination/action before opening, never auto-launch payment or login links, warn on suspicious schemes/domains and prevent arbitrary deep-link execution. Do not present a QR code as proof of payment or identity. Minimise camera access and avoid retaining scans unless the user chooses to save them.

### F-51 — Critical: Account safety must not drift into an unsafe password vault
**Affected:** mod_100.

Retain the conservative Digital Account Safety Assistant baseline: checklists, phishing education, incident-response guidance and user-controlled reminders. Do not store passwords, recovery codes, OTPs or authentication secrets under the current scope. Any vault proposal requires a separate threat model, cryptographic/key-recovery design, independent security review and explicit owner decision. Never ask users to disclose credentials to AI Mitra.

### F-52 — High: File conversion requires hardened parsing and resource limits
**Affected:** mod_101.

Use an allowlist of formats, patched/sandboxed parsers, file size/time/memory/expansion quotas, output validation and safe temporary-file cleanup. Preserve originals; disclose quality/metadata loss and licence constraints. Remote processing requires explicit consent. Malformed or hostile files must fail safely without exposing local paths or secrets.

### F-53 — Critical: Marketplace trust, payment, fulfilment and export claims
**Affected:** mod_102.

Retain the approved domestic-first staged rollout. Seller/artisan verification, product authenticity and provenance, counterfeit/unsafe goods controls, transparent fees, refunds/disputes, moderation, buyer/seller privacy and fraud reporting must precede scale. Payment success, order acceptance, dispatch, delivery, refund and settlement are separate provider-confirmed states. International payments, shipping, customs and export compliance remain gated future phases; do not imply availability or legal clearance.

## 4. Cross-cutting controls

1. All external information must carry source, jurisdiction and freshness where relevant; unverified/community data must be labelled.
2. User-provided, AI-generated, OCR-extracted, community-submitted and provider-confirmed records must remain distinguishable.
3. No workflow may claim official submission, payment, delivery, booking, claim acceptance or government status without authoritative confirmation.
4. High-impact edits, messages, submissions and financial actions require clear previews and explicit user confirmation.
5. Preserve originals and audit material changes; corrections must be attributable and recoverable.
6. Apply least privilege, consent, retention/deletion, encryption, rate limits, abuse reporting and safe offline conflict handling.
7. AI Mitra inherits module permissions, must not request secrets, must disclose uncertainty and must not act as a legal/government/payment authority.
8. Build adversarial tests for forged listings, QR phishing, malicious files, wrong recipients, stale government status, false payment callbacks, account recovery abuse and marketplace disputes.

## 5. Tracker and release disposition

- Provisional risk tiers for mod_91–mod_102 were reviewed; no changes made.
- Owners remain unassigned; formal domain, legal, security/privacy and accessibility reviews remain pending.
- Module-specific WP-03 capability mappings remain pending except where the tracker already records a pilot reconciliation.
- Release decisions remain Open; this review does not approve Stable Release inclusion.
- No implementation, external integration, automated test execution, CI result or release readiness is claimed.

## 6. WP-06 catalogue-wide close-out

All catalogue modules mod_01–mod_102 have now been covered by the eight WP-06 quality-review batches (01–08). This is completion of the first-pass documentation quality review, not formal approval of 102 specifications.

The consolidated follow-up should:
1. Resolve all findings across Batches 01–08 in a single traceable remediation register.
2. Migrate legacy/compact specifications to the canonical 17-section template or approve section-equivalence maps.
3. Complete module-by-module capability, API, data and permission reconciliation.
4. Assign owners and specialist reviewers, prioritising critical-risk modules.
5. Create test vectors and evidence requirements for every high/critical module.
6. Make Stable Release decisions separately through the approved WP-04 process.
7. Only then advance eligible specifications into implementation planning and authorised engineering execution.

**Current disposition:** WP-06 first-pass catalogue review complete for all 102 modules. All specifications remain drafts pending remediation, specialist review and formal approval.
