# Government Application Status Tracker — Detailed Module Specification

## Document control

| Field | Value |
|---|---|
| Module ID | mod_92 |
| Exact catalogue name | Government Application Status Tracker |
| Specification version | 0.2 |
| Status | Draft — first-pass WP-07 R3 High semantic review complete; independent public-service/legal/security/privacy review pending |
| Product/domain owner | Unassigned |
| Engineering owner | Unassigned |
| Reviewers | Pending: public-service domain, legal/compliance, security/privacy, accessibility, QA |
| Last updated | 2026-12-26 |
| Risk tier | R3 — High (provisional) |
| Release tier | Open; no Stable Release decision |
| Source catalogue | docs/modules/01-master-service-module-catalogue.md |

## 1. Purpose and outcomes

Help applicants organise and track status updates they enter or obtain from a verified, authorised source. The product must distinguish user-entered information, public information and provider-confirmed application status. It does not influence an agency decision.

Intended users: applicants and explicitly authorised representatives. Outcomes: reliable personal timeline, reminders and clear official-source handoff.

## 2. Scope and exclusions

### In scope
- Create a private tracker for an application/agency/category.
- Store minimal and masked reference information, submission date and user-entered status.
- Record source, observation date and notes for manual updates.
- Display provider-confirmed status only through an approved authorised integration with timestamp and provenance.
- Remind users to check official channels and correct their own records.

### Explicitly out of scope
- Portal scraping, automated login, CAPTCHA bypass, credential or OTP collection.
- Submitting applications, changing official records or influencing decisions.
- Claiming approval, rejection or progress without source evidence.
- Legal advice or guarantee of eligibility/outcome.

### Boundaries with adjacent modules
Application drafting and government service directory may provide user-controlled handoff links. This tracker is canonical owner of its private tracking timeline, not official agency data.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
|---|---|---|---|---|---|
| MOD-92-FR-001 | Applicant | Create tracker | Authenticated owner | Store minimum agency, category, masked reference and dates | Must |
| MOD-92-FR-002 | Applicant | Record status | Tracker exists | Label as user-entered; capture observation date/source | Must |
| MOD-92-FR-003 | System | Fetch status | Verified provider integration and explicit consent | Show provider, retrieval time and exact returned state | Conditional |
| MOD-92-FR-004 | Applicant | Set reminder | Valid date/time | Schedule local reminder; disclose delivery state | Should |
| MOD-92-FR-005 | Applicant | Correct status | Own record | Preserve audit history and distinguish correction | Must |
| MOD-92-FR-006 | Applicant | Export/delete | Ownership verified | Export or delete tracker and explain retention | Must |
| MOD-92-FR-007 | System | Provider unavailable | Prior verified result exists | Preserve last-known result and label it stale/unavailable | Must |

## 4. User journeys and workflow state machine

Create tracker → enter agency/category and masked reference → save locally → add user-observed updates → view timeline and provenance → optionally follow official link → set reminder → correct/export/delete.

States: draft, locally saved, sync pending, user-reported status, provider check pending, provider-confirmed status, stale provider result, provider unavailable, deleted. A local tap or reminder does not change official application status. Retries must not duplicate status events.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
|---|---|---|---|---|---|
| Agency | Yes | Controlled + free text | Jurisdiction and spelling validation | Personal context | User |
| Application category | Yes | Text/controlled | No false official category | Personal | User |
| Reference | Optional | Masked token | Store minimum; avoid full ID by default | Sensitive | User |
| Submitted date | Optional | Date | Valid date | Personal | User |
| Status | Yes for update | Controlled status + notes | Mark user-entered unless verified | Sensitive | User/provider |
| Source | Yes for update | URL/name/source class | Validate URL scheme; no auto-open | Personal | User/provider |
| Checked time | System | Timestamp | Server/provider timestamp distinguished | Metadata | System |

Outputs: chronological timeline, source labels, stale indicator, reminders and user export. Never present an estimated timeline as official.

## 6. Data classification, ownership and lifecycle

| Data entity | Data subject/owner | Classification | Purpose | Local/server | Retention | Deletion/export |
|---|---|---|---|---|---|---|
| Tracker metadata | Applicant | Private personal data | Organisation | Local/server | User-configurable policy | Export/delete |
| Reference token | Applicant | Sensitive identifier | Match user record | Prefer local/masked | Minimum necessary | Delete with tracker |
| Status event | Applicant | Private personal data | Timeline | Local/server | Defined policy | Export/correct/delete |
| Provider response metadata | Applicant/provider | Sensitive | Evidence of retrieval | Server/local cache | Bounded; source policy | Export/delete as permitted |

Minimise identifiers, encrypt data, restrict access, provide correction/deletion, audit changes and define backup expiry. No credential, OTP, password or session-cookie collection. Retention and legal basis require jurisdiction review.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Applicant/owner | Own trackers | Yes | Own records | Explicit export/share | Own records |
| Representative | Only explicitly shared tracker | If granted | If granted | No onward share by default | No |
| Family member | No automatic access | Own tracker | Own tracker | Own data | Own data |
| Support/admin | No routine content access | No | No | No | Metadata-only support with audit |

Delegation must identify scope, purpose and expiry. Consent for provider lookup is separate from consent to store a manual tracker. Revocation stops future lookups where possible.

## 8. Offline, sync and recovery contract

| Action | Offline class | Local data needed | Queue allowed? | Idempotency key | Conflict policy | User-visible state |
|---|---|---|---|---|---|---|
| Create/edit tracker | Fully offline | Tracker data | Yes | UUID per mutation | Preserve both versions/field merge | Saved locally/sync pending |
| Add manual status | Fully offline | Status/source/date | Yes | Status event UUID | Append event; corrections link prior event | User-reported |
| Reminder | Offline capable | Local schedule | Local scheduler | Reminder UUID | Latest owner edit | Scheduled/delivered/unknown |
| Provider refresh | Online required | Consent + masked reference | No silent retry after consent expiry | Request UUID | Provider response timestamp wins | Pending/verified/failed/stale |
| Delete tracker | Offline tombstone | Tracker ID | Yes | Delete UUID | Deletion wins | Pending/server-confirmed |

Provider refresh must never auto-run after reconnection without valid consent. Sync is encrypted, idempotent and conflict-visible.

## 9. External sources and integrations

| Provider/source | Purpose | Jurisdiction | Authorisation/eligibility | Consent | Data exchanged | Failure/fallback |
|---|---|---|---|---|---|---|
| Official agency portal | User handoff/reference | Agency-specific | Link verification; no scraping | User chooses to open | No data by default | Manual status entry |
| Authorised status API | Verified status | Jurisdiction/agency specific | Not verified; written eligibility and terms required | Explicit per agency/application | Minimum masked reference | Show unavailable and last checked |
| Notification provider | Reminders | User jurisdiction | Provider not selected | Notification permission | Reminder metadata | In-app reminder |

No government API or portal integration is approved or connected. Record agency, source URL, jurisdiction, checked date, terms, authentication model, sandbox and failure behaviour before any adapter is enabled.

## 10. Shared platform capability dependencies — WP-07 first-pass review

**Proposed Required (R):** 02, 03, 10, 13, 16, 17, 18, 34, 36, 37

**Proposed Optional (O):** 01, 04, 07, 09, 19, 31, 32

**Proposed Conditional (C):** 24, 27, 33

**Proposed Not applicable (N):** 05, 06, 08, 11, 12, 14, 15, 20, 21, 22, 23, 25, 26, 28, 29, 30, 35, 38

Rationale: secure private timelines, source provenance, search, offline records and privacy controls are required. The authorised status API (24) is conditional only for an agency-specific approved integration with written eligibility, consent and evidence; reminders/remote delivery and structured exchange remain separately gated. Capability 06 is N because the current workflow accepts masked references and manual status entries but defines no OCR/document-scanning workflow. Capability 35 is N because status provenance and phishing controls are not an advanced fraud-scoring workflow. No portal scraping, credential capture or submission is permitted. All classifications remain proposals pending agency, legal, security and privacy review.
## 11. AI Mitra assistance and tool contract

Allowed: explain how to maintain a tracker, summarise user-entered events, identify missing source/date fields and guide users to official links. Draft/preparation: create a reminder or user-reviewed status note. Prohibited: claim an application has progressed, log in, collect credentials/OTP, scrape portals or submit/alter official applications. AI Mitra must label source and timestamp, inherit permissions and request confirmation before sharing or creating external effects.

## 12. UX, accessibility and localisation

Android/web: tracker list, create form, timeline, source/provenance detail, reminder editor, official-link handoff, export/delete. Make manual and provider-confirmed status visually distinct and display “last checked” prominently. Bengali, Banglish, Hindi, Hinglish and English require public-service terminology review. Support screen readers, keyboard, text scaling, contrast, low-bandwidth and simple explanations.

## 13. Safety, abuse cases and threat controls

| Threat/abuse case | Impact | Preventive control | Detection/response | Residual risk owner |
|---|---|---|---|---|
| False official status | Missed deadline or harm | Provenance labels; no inferred confirmation | Correction/report route | Unassigned domain owner |
| Credential harvesting | Account compromise | No credentials/OTP; no scraping | Input rejection and security monitoring | Unassigned security owner |
| Fake agency link | Phishing | Verified link registry, safe preview, scheme allowlist | Report and disable listing | Unassigned content owner |
| Unauthorised representative | Privacy breach | Explicit, expiring grants | Access audit and revoke | Unassigned privacy owner |
| Stale provider response | Misleading timeline | Timestamp/freshness display | Mark stale and disable unsupported claims | Unassigned integration owner |

## 14. Observability and operations

Metrics: tracker creation, reminder outcomes, provider lookup availability, stale result rate and sync failures. Audit status corrections, consent, delegation, provider lookup and export/delete without logging full identifiers or private notes. Maintain agency source registry with verification date and owner. Provide incident escalation for false status or phishing links; feature-flag provider adapters and preserve manual fallback.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data | Evidence |
|---|---|---|---|---|
| MOD-92-AC-001 | Manual status entered → timeline labels it user-reported | E2E | Synthetic tracker | Pending |
| MOD-92-AC-002 | No authorised API → refresh attempted → no provider-confirmed claim | Integration | Stub unavailable | Pending |
| MOD-92-AC-003 | Provider result stale → timeline shows last checked and stale state | Integration | Timestamp fixtures | Pending |
| MOD-92-AC-004 | Offline status edit → reconnect → no duplicate event | Sync | Synthetic queue | Pending |
| MOD-92-AC-005 | User revokes provider consent → no future refresh without renewed consent | Security/E2E | Test consent | Pending |
| MOD-92-AC-006 | User enters credential/OTP → system rejects and does not persist/log it | Security | Synthetic secret strings | Pending |
| MOD-92-AC-007 | Five-language core journey and accessibility review completed | Manual/E2E | Localised fixtures | Pending |

## 16. Dependencies, risks and open decisions

Open: target agencies and jurisdictions; verified source catalogue; authorised API eligibility; legal/terms review; masked reference policy; retention; delegation model; capability mapping; API/event schema; notification provider; language glossary; performance budgets and release classification. Critical provider claims remain blocked until written evidence and security/privacy review exist.

## 17. Release recommendation and readiness

Proposed release tier: Open. A manual tracker/reminder workflow may be evaluated independently; provider-confirmed status requires agency-by-agency approval and integration testing. No government integration is assumed. Roll out adapters behind feature flags with manual fallback and rollback. Operational owner unassigned.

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
