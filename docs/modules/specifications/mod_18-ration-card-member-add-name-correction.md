# Ration Card Member Add / Name Correction — Detailed Module Specification

## Document control

| Field | Value |
|---|---|
| Module ID | mod_18 |
| Exact catalogue name | Ration Card Member Add / Name Correction |
| Specification version | 0.2 |
| Status | Draft — first-pass WP-07 R3 High Wave C semantic review complete; independent West Bengal/public-distribution, legal, security and privacy review pending |
| Product/domain owner | Unassigned |
| Engineering owner | Unassigned |
| Reviewers | Pending: West Bengal/public distribution domain, legal/compliance, privacy, QA |
| Last updated | 2026-12-26 |
| Risk tier | R3 — High (provisional) |
| Release tier | Open |
| Source catalogue | docs/modules/01-master-service-module-catalogue.md |

## 1. Purpose and outcomes

Help ration-card holders and authorised household representatives understand distinct member-addition and name-correction workflows, organise minimum required information and prepare user-reviewed drafts/checklists. Eligibility and official record changes remain decisions of the competent authority.

## 2. Scope and exclusions

### In scope
- Separate add-member and name-correction journeys.
- Show jurisdiction-specific, source-dated checklists.
- Identify missing/inconsistent information without determining eligibility.
- Prepare editable draft text and supporting-document checklist.
- Provide verified official-channel handoff and user-controlled record deletion.

### Explicitly out of scope
- Eligibility adjudication, guaranteed approval or changing government records.
- Aadhaar authentication, OTP collection, portal login, scraping or automatic submission.
- Fabricating household relationships, dates, identity evidence or supporting documents.
- Legal advice or bypassing required verification.

### Boundaries with adjacent modules
Identity-document helper may provide generic guidance; document vault may provide a user-selected document through explicit consent. This module owns its application-preparation workspace, not identity records or government data.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
|---|---|---|---|---|---|
| MOD-18-FR-001 | Applicant | Select change | Choose add-member or correction | Load separate workflow and checklist | Must |
| MOD-18-FR-002 | Applicant | Select jurisdiction | State/district known or marked unknown | Show reviewed rules with source/effective date | Must |
| MOD-18-FR-003 | Applicant | Enter details | Consent and authority to act | Validate format/completeness, not legal eligibility | Must |
| MOD-18-FR-004 | System | Prepare draft | Required fields available | Generate editable, factual draft; flag missing facts | Must |
| MOD-18-FR-005 | Applicant | Official handoff | Verified link available | Explain external process; user initiates handoff | Must |
| MOD-18-FR-006 | Applicant | Correct/delete | Owner verified | Preserve correction audit; support deletion | Must |

## 4. User journeys and workflow state machine

Choose change type → select state/jurisdiction → read source-dated checklist → enter minimum details → review missing items → prepare draft → preview/export → user follows official channel → optionally record user-reported outcome.

States: draft, locally saved, checklist incomplete, ready for user review, exported, official handoff opened, user-reported submitted, deleted. “Ready” does not mean eligible; handoff does not mean submitted or accepted. Add-member and name-correction data must not be mixed.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
|---|---|---|---|---|---|
| Change type | Yes | Add member/name correction | Fixed enum | Low | User |
| Jurisdiction | Yes | State/district/local authority | Verified catalogue | Personal context | User |
| Existing card reference | Optional | Masked token | Avoid full number by default | Sensitive identifier | User |
| Applicant/member name | Conditional | Text | Script/format checks; no identity verification claim | Personal | User |
| Relationship/event details | Conditional | Controlled + text | No inferred relationship or event | Sensitive | User |
| Supporting documents | Optional | Checklist metadata | No upload unless separate consent | Sensitive | User |
| Source version | System | URL/date/version | Freshness and jurisdiction | Public metadata | Platform |

Outputs: checklist, missing-information report, editable draft and official source links. Avoid storing document images or full identity numbers by default.

## 6. Data classification, ownership and lifecycle

| Data entity | Data subject/owner | Classification | Purpose | Local/server | Retention | Deletion/export |
|---|---|---|---|---|---|---|
| Application workspace | Applicant/household member | Sensitive personal data | Preparation | Local-first; server if sync | Minimum period | Export/delete |
| Member details | Named individual | Sensitive personal data | Draft | Local/server | Purpose-limited | Correct/delete |
| Checklist/source metadata | Applicant/platform | Low to sensitive | Track readiness/provenance | Local/cache | Source freshness | Export/delete |
| Audit metadata | Account owner | Sensitive security metadata | Accountability | Server | Defined policy | Restricted |

Minimise identity data, encrypt records, prohibit secret collection and define consent, correction, deletion, backup expiry and breach response. Household membership does not establish consent from every adult.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Card holder/owner | Own workspace | Yes | Own | Explicit export/share | Own |
| Authorised representative | Only granted workspace | If authorised | Granted scope | Explicit consent | Granted scope |
| Adult household member | Own data only by default | Own | Own | Own data | Own data |
| Guardian | Child/ward data only under approved authority rules | If authorised | If authorised | Restricted | Subject to law |
| Support/admin | No routine content access | No | No | No | Metadata-only audited support |

Record who is acting and on whose behalf. Require explicit authority confirmation and avoid representing self-declared authority as government-verified. No blanket family access.

## 8. Offline, sync and recovery contract

| Action | Offline class | Local data needed | Queue allowed? | Idempotency key | Conflict policy | User-visible state |
|---|---|---|---|---|---|---|
| Draft/checklist | Fully offline | Local workspace | Yes | UUID per mutation | Preserve both versions | Local/sync pending |
| Read cached rules | Limited offline | Versioned source cache | N/A | N/A | New reviewed version supersedes | Show last verified date |
| Official rule refresh | Online required | Jurisdiction | No | Request UUID | Source version authoritative | Fresh/stale/unavailable |
| Official handoff | Online/app required | Verified link | No automatic queue | Handoff UUID | User retries | Handoff opened |
| Delete | Offline tombstone | Workspace ID | Yes | Delete UUID | Deletion wins | Pending/confirmed |

Never auto-submit on reconnect. If rules are stale, continue only with clearly labelled general preparation; block claims about current requirements.

## 9. External sources and integrations

| Provider/source | Purpose | Jurisdiction | Authorisation/eligibility | Consent | Data exchanged | Failure/fallback |
|---|---|---|---|---|---|---|
| West Bengal Food & Supplies official sources | State ration-card process | West Bengal | Source/link verification required | User chooses to open | Public information | Manual official-channel guidance |
| Central/state public distribution sources | Policy context | Relevant jurisdiction | Current source review required | No personal data by default | Public rules | Mark unavailable/stale |
| Document export | Draft/checklist | Platform | Local capability | User initiates | User's draft | Text copy |

Do not assume a portal API or permission to automate. Verify exact authority, current forms, fees, deadlines, source dates and official URL before publishing instructions. No provider integration is approved.

## 10. Shared platform capability dependencies — WP-07 first-pass review

**Proposed Required (R):** 02, 03, 05, 10, 16, 17, 18, 34, 36, 37

**Proposed Optional (O):** 01, 04, 07, 13, 19, 29, 31, 32

**Proposed Conditional (C):** None

**Proposed Not applicable (N):** 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38

Rationale: The workflow is checklist guidance, factual editable draft preparation and user-initiated official-link handoff. No automatic field mapping/autofill, authenticity-verification provider, government API gateway or DigiLocker document retrieval is defined. A verified public link is not an authorised gateway integration. Platform-wide privacy, accessibility, audit, offline and recovery controls remain shared platform responsibilities; this mapping does not make the module an owner of those services. All classifications remain proposals pending product/domain, architecture and specialist approval.
## 11. AI Mitra assistance and tool contract

AI Mitra may explain the two workflows, help users complete fields, identify missing information and draft factual text. It must not infer eligibility, fabricate relationships, alter official records, collect credentials/OTP or submit applications. It must show source jurisdiction/date and uncertainty. Sharing or external handoff requires explicit confirmation.

## 12. UX, accessibility and localisation

Separate journey labels and forms are mandatory. Show state/district, authority, source date, required-vs-optional documents, review and export. Bengali and Banglish are important for West Bengal, alongside Hindi, Hinglish and English. Localise official terminology carefully; do not translate names/IDs ambiguously. Support screen readers, keyboard, large text, contrast and assisted use without exposing household data.

## 13. Safety, abuse cases and threat controls

| Threat/abuse case | Impact | Preventive control | Detection/response | Residual risk owner |
|---|---|---|---|---|
| False eligibility claim | Benefit disruption | No eligibility adjudication; source-dated criteria | Content correction route | Unassigned domain owner |
| Household impersonation | Identity/privacy harm | Authority declaration and least privilege | Audit and revoke | Unassigned privacy owner |
| Identity/OTP collection | Account compromise | Prohibit secret fields and reject secrets | Security tests | Unassigned security owner |
| Stale state rules | Rejected application | Jurisdiction/effective-date governance | Expiry and source review | Unassigned content owner |
| Fabricated supporting evidence | Legal harm | User-supplied facts only; no certificate generation | Abuse reporting | Unassigned product owner |

## 14. Observability and operations

Track aggregate workflow completion, source freshness, validation failures and export outcomes. Do not log names, card references, household relationships or document contents. Audit access, authority declarations, export and deletion. Maintain state-specific source owner and review schedule; provide a rapid stale-content takedown process.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data | Evidence |
|---|---|---|---|---|
| MOD-18-AC-001 | User selects add-member vs correction → distinct workflow and fields appear | E2E | Synthetic cases | Pending |
| MOD-18-AC-002 | Jurisdiction source is stale → warning shown; no current-rule claim | Integration | Versioned fixture | Pending |
| MOD-18-AC-003 | Missing relationship/evidence → system flags missing, does not infer | Unit/AI eval | Synthetic data | Pending |
| MOD-18-AC-004 | No API approved → handoff only; no submitted/approved state | E2E | Stub | Pending |
| MOD-18-AC-005 | Adult household member lacks grant → access denied | Security | Synthetic accounts | Pending |
| MOD-18-AC-006 | OTP/full ID secret entered → rejected and not persisted/logged | Security | Synthetic secrets | Pending |
| MOD-18-AC-007 | Bengali/Banglish and accessibility review passes | Manual/E2E | Localised fixtures | Pending |

## 16. Dependencies, risks and open decisions

Open: current West Bengal and other jurisdiction process sources, household authority model, document retention, identity minimisation, capability mapping, API schema, translation glossary and release tier. Legal/public-service, privacy and security reviewers remain unassigned. No official integration or submission is authorised.

## 17. Release recommendation and readiness

Proposed release tier: Open. A checklist/draft-only workflow may be evaluated after current-source and privacy review. Official status changes and submissions remain out of scope. Feature-flag source-specific content and retain a generic safe fallback. Operational owner unassigned.

### Definition of Ready check
- [ ] Purpose, users, scope and exclusions agreed.
- [ ] Product/domain owner assigned.
- [ ] Data, permissions, consent and risk tier assessed.
- [ ] External dependencies and unverified assumptions identified.
- [ ] Shared capability and adjacent-module boundaries mapped.
- [ ] Offline action expectations recorded.
- [ ] UX and language requirements identified.
- [ ] Acceptance criteria are testable.

### Definition of Done for the specification
- [ ] All applicable sections completed or marked N/A with rationale.
- [ ] Product/domain, engineering, security/privacy and relevant specialist reviews recorded.
- [ ] Requirements trace to UX, data/API contracts and tests.
- [ ] Risks, decisions, dependencies and owners recorded.
- [ ] Open issues have owners and target resolution gates.
- [ ] Specification version and approval evidence recorded.

Specification completion is not code completion, test passage or release approval.
