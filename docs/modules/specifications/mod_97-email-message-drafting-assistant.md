# Email & Message Drafting Assistant — Detailed Module Specification

- Module ID: mod_97
- Exact catalogue name: Email & Message Drafting Assistant
- Specification version: 0.2
- Status: Draft — WP-07 Batch 03 canonical migration; formal review pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R2 — Elevated (provisional)
- Release tier: Open
- Shared capability mapping: Pending module-specific WP-03 reconciliation
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and users
Help users compose, rewrite, translate and organise email or message drafts while retaining user control over recipients, content and sending. Intended for general users, students, employees and small businesses.

## 2. Scope and exclusions
In scope: draft composition, tone/clarity adjustment, templates, multilingual drafting, proofreading, subject suggestions and copy/export. Optional connected-provider draft creation may be considered after separate approval.
Out of scope: unsolicited bulk messaging, deceptive impersonation, automatic sending, harvesting contacts, bypassing provider protections or representing a draft as delivered/read.

## 3. Functional requirements
- FR-001 Start from a blank prompt or user-supplied text.
- FR-002 Preserve names, dates, amounts, commitments and factual meaning unless the user explicitly changes them.
- FR-003 Offer tone and length adjustments with a visible editable preview.
- FR-004 Support translation while retaining source text for comparison.
- FR-005 Identify missing facts with placeholders rather than inventing details.
- FR-006 Validate recipient fields syntactically without claiming address ownership.
- FR-007 Save locally or to an explicitly connected provider as a draft only, where authorised.
- FR-008 Require a separate explicit send confirmation showing recipients, subject, full body and attachments.

## 4. Workflow and states
Compose → refine → preview → save/copy draft → optional connected draft save → user-initiated send through provider. States: local draft, provider draft saved, send pending, provider-confirmed sent, failed/unknown. Never infer delivery or read status from send acceptance.

## 5. Inputs and outputs
Inputs: purpose, audience, facts, recipient, tone, language and optional source text/attachments. Outputs: editable draft, subject, translation and missing-information checklist. Use placeholders for unknown facts and commitments.

## 6. Data classification and lifecycle
Message bodies, recipient addresses, attachments and contact lists are private/restricted. Minimise retention; encrypt saved drafts; provide deletion/export. Do not use private correspondence for analytics or training without explicit lawful consent.

## 7. Permissions and consent
Only account owner or delegated authorised user can access drafts. Connected email permissions must be least-privilege and explained. Reading inboxes or sending messages is outside the baseline unless separately enabled and consented. Sending always requires a final confirmation.

## 8. Offline and sync
Local drafting works offline. Provider save/send requires connectivity. Preserve draft versions across devices; conflicts create separate versions rather than silently overwriting.

## 9. Integrations
Provider connectors are optional and unapproved until scopes, token storage, revocation, provider terms and audit controls are reviewed. No credentials are entered into the assistant; OAuth or provider-authorised flow only.

## 10. AI Mitra boundaries
AI Mitra may draft, explain, translate and revise. It must not invent sender identity, attachments, facts or promises; send, forward, reply or add recipients without explicit confirmation; or claim delivery/read absent provider evidence.

## 11. UX and accessibility
Offer concise templates, tone previews, keyboard/screen-reader support, voice dictation with review, multilingual script fidelity and clear draft/sent labels. Make recipient and attachment review prominent.

## 12. Risks and controls
Risks: accidental disclosure, wrong recipient, fabricated commitments, phishing and overbroad mailbox permissions. Controls: no-send-by-default, exact recipient/content confirmation, least privilege, secret redaction and audit.

## 13. Acceptance criteria
- Generated drafts preserve supplied facts and flag unknowns.
- No message is sent without explicit final confirmation.
- Connected-provider scopes are visible and revocable.
- Draft saved, sent, failed and delivered states are not conflated.
- Offline edits never silently overwrite another version.
- Credentials and one-time codes are never requested.

## 14. Open decisions and readiness
Confirm provider strategy, local retention, attachment scanning, translation QA and accessibility testing. Privacy/security and language review required. Draft only; no implementation, testing or release approval.

## 15. Observability, operations and support

### Operational metrics
Track draft generation failures, user edits, translation corrections, local save/export outcomes and optional provider-draft failures without collecting message bodies or contact lists. Audit connected-provider permission grants, revocations and any separately authorised send confirmation metadata.

### Support and incident handling
Provide recovery for lost/conflicted drafts, wrong-recipient near misses and provider permission concerns. Support immediate connector revocation and token invalidation where supported. Investigate reports of fabricated commitments or meaning-changing translations without retaining private correspondence unnecessarily.

## 16. Dependencies, risks and open decisions

- Decide local-only baseline versus optional provider draft adapters; no provider is currently approved.
- Define secure draft storage, versioning, attachment scanning, retention and connected-account revocation.
- Map AI Mitra, localisation, document export, secure storage, consent, audit and optional notification capabilities.
- Sending, inbox reading, bulk messaging and contact harvesting remain outside baseline unless separately approved.
- Risks include wrong-recipient disclosure, fabricated commitments, phishing and overbroad OAuth scopes.

## 17. Release recommendation and readiness

Proposed release tier: Open; no Stable Release commitment. Local draft composition, editing and copy/export may be evaluated after privacy, localisation and accessibility testing. Connected-provider saving or sending requires separate provider/security review and explicit user approval; sending must remain disabled by default. Rollback must preserve local drafts and revoke optional connector access.

Specification completion is not implementation, test passage, specialist approval or release authorisation.
