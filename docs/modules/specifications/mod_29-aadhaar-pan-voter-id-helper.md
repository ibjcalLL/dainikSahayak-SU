# Aadhaar / PAN / Voter ID Helper — Detailed Module Specification

## Document control

| Field | Value |
|---|---|
| Module ID | mod_29 |
| Exact catalogue name | Aadhaar / PAN / Voter ID Helper |
| Specification version | 0.2 |
| Status | Draft — WP-07 canonical migration; critical privacy/legal review pending |
| Product/domain owner | Unassigned |
| Engineering owner | Unassigned |
| Reviewers | Pending: identity/legal compliance, security/cryptography, privacy, QA |
| Last updated | 2026-12-26 |
| Risk tier | R4 — Critical (provisional) |
| Release tier | Open |
| Source catalogue | docs/modules/01-master-service-module-catalogue.md |

## 1. Purpose and outcomes

Provide safe, source-linked guidance and user-controlled preparation checklists for selected Aadhaar, PAN and voter-ID tasks. The baseline is an information and preparation helper, not an identity repository, authentication intermediary, KYC service or government agent.

Intended users: adult document holders and legally authorised guardians/representatives under separately reviewed safeguards. Outcomes: safer navigation of official processes and reduced exposure of identity credentials.

## 2. Scope and exclusions

### In scope
- Separate Aadhaar, PAN and voter-ID task journeys.
- Explain current official process using verified sources and dates.
- Provide non-secret checklists and optional non-sensitive notes.
- Open verified official channels externally after user action.
- Provide safety warnings against sharing OTPs, PINs, passwords and biometrics.

### Explicitly out of scope
- Aadhaar authentication/e-KYC, biometric capture, identity verification or database lookup.
- PAN/voter database access, status lookup, document issuance or guaranteed correction.
- Collecting/storing full identity numbers, OTPs, PINs, passwords, biometrics or authentication tokens.
- Portal login, scraping, CAPTCHA bypass, application submission or impersonation.
- Legal advice or claims of government affiliation.

### Boundaries with adjacent modules
Document vault is a separate, explicitly permissioned owner of user-uploaded documents. This helper does not retain identity-document images or full identifiers in its baseline.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
|---|---|---|---|---|---|
| MOD-29-FR-001 | User | Choose document/task | Explicit selection | Load separate document-specific guidance | Must |
| MOD-29-FR-002 | System | Display guidance | Source reviewed and current | Show authority, jurisdiction, source and checked date | Must |
| MOD-29-FR-003 | User | Enter checklist data | Non-secret fields only | Reject/warn on identity secrets and minimise input | Must |
| MOD-29-FR-004 | User | Save checklist | Owner authenticated or local mode | Store task progress without credential values | Must |
| MOD-29-FR-005 | User | Open official channel | Link verified | Explain external handoff; user opens independently | Must |
| MOD-29-FR-006 | User | Clear data | Ownership verified | Delete checklist and local history per policy | Must |

## 4. User journeys and workflow state machine

Select document → select task → review source-dated instructions → follow checklist → open official site/app independently → return to mark user-reported completion. States: guidance viewed, checklist in progress, user-marked complete, source stale, external handoff opened, deleted. “Complete” means user-marked checklist completion only, not official identity verification or government approval.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
|---|---|---|---|---|---|
| Document type | Yes | Aadhaar/PAN/Voter ID | Enum | Low | User |
| Task type | Yes | Reviewed task catalogue | Document-specific | Personal | User |
| Jurisdiction | Conditional | State/constituency/authority | Only as needed | Personal context | User |
| Checklist state | Yes | Boolean/status | User-reported | Low | User |
| Optional note | Optional | Short text | Block secret-like patterns; no full IDs | Potentially sensitive | User |
| Official source | System | URL/title/date | Allowlisted HTTPS and verified owner | Public metadata | Platform |

Outputs: checklist, plain-language guidance and verified official links. Do not request or output full ID numbers or credential-like values.

## 6. Data classification, ownership and lifecycle

| Data entity | Data subject/owner | Classification | Purpose | Local/server | Retention | Deletion/export |
|---|---|---|---|---|---|---|
| Checklist | User | Private personal context | Task tracking | Local-first | User-controlled | Export/delete |
| Optional note | User | Potentially sensitive | Personal reminder | Local only by default | Minimum | Delete |
| Source catalogue | Platform | Public/reference | Guidance | Cached/versioned | Freshness schedule | Supersede |
| Security audit | User/platform | Sensitive metadata | Detect misuse | Server | Defined policy | Restricted |

Do not store document images, full identity numbers, biometrics, OTPs, passwords or tokens. Secret-like input must not be persisted, echoed, logged, indexed or sent to AI. Define retention, backup expiry, deletion and incident response.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Adult document holder | Own checklist | Yes | Own | Own export | Own |
| Guardian/representative | Only legally authorised scope | If approved | Granted scope | Restricted | Granted scope |
| Family member | No automatic access | Own | Own | Own | Own |
| Support/admin | No routine user data access | No | No | No | Metadata-only audited support |

No family sharing by default. Do not imply that possession of a document or family relationship proves legal authority. External link opening requires user action; the app does not pass identity data to the destination.

## 8. Offline, sync and recovery contract

| Action | Offline class | Local data needed | Queue allowed? | Idempotency key | Conflict policy | User-visible state |
|---|---|---|---|---|---|---|
| Read cached guidance | Limited offline | Versioned content | N/A | N/A | Latest reviewed source replaces cache | Cached with date |
| Edit checklist | Fully offline | Checklist only | Yes if sync enabled | UUID per mutation | Preserve edits | Local/sync pending |
| Verify official source | Online required | Source metadata | No | Refresh UUID | Source registry authoritative | Fresh/stale/unavailable |
| Open official channel | Online/app required | Verified link | No queue | Handoff UUID | User retries | Handoff opened |
| Delete checklist | Offline tombstone | Checklist ID | Yes | Delete UUID | Deletion wins | Pending/confirmed |

Never sync secret-like input. Offline guidance must display checked date and warn when current instructions cannot be verified.

## 9. External sources and integrations

| Provider/source | Purpose | Jurisdiction | Authorisation/eligibility | Consent | Data exchanged | Failure/fallback |
|---|---|---|---|---|---|---|
| UIDAI official sources | Aadhaar process guidance | India | Link/content review required | User chooses to open | Public info only | Generic safety guidance |
| Income Tax Department official sources | PAN process guidance | India | Link/content review required | User chooses to open | Public info only | Generic guidance |
| Election Commission/CEO sources | Voter ID guidance | India/state-specific | Link/content review required | User chooses to open | Public info only | Generic guidance |

No API, authentication, KYC or database integration is approved. Source register must capture exact official URL, task, jurisdiction, last checked date, owner and expiry. Do not use unofficial agents or paid intermediaries as authoritative sources.

## 10. Shared platform capabilities and dependencies

WP-07 Batch 03 records the following proposed mapping for the current checklist-only scope:

- **Required:** 02, 03, 05, 10, 16, 17, 18, 34, 36, 37.
- **Optional:** 01, 04, 07, 13, 19, 29, 31, 32.
- **Conditional:** None.
- **Not applicable:** 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 33, 35, 38.

Capabilities 21 (universal form autofill), 22 (document authenticity verification), 24 (government gateway), 25 (DigiLocker) and 35 (advanced fraud/risk detection) are not justified by the baseline: the module neither autofills official forms nor verifies identity/documents, connects to government systems or implements a fraud-scoring workflow. Reconsider only through a reviewed scope change with explicit consent, provider/legal/security controls. The helper does not store identity-document images or full identifiers. All classifications are proposed, not approved contracts.

## 11. AI Mitra assistance and tool contract

AI Mitra may explain public guidance, help navigate checklists and identify suspicious requests for credentials. It must refuse requests to collect/process OTPs, PINs, passwords, biometrics or tokens; cannot authenticate, verify identity, access portals or submit forms. It must state that checklist completion is user-reported and show source date. It must not echo accidentally shared secrets.

## 12. UX, accessibility and localisation

Separate Aadhaar, PAN and voter-ID entry points with distinct task lists and official-source panels. Prominent warnings: never share OTP/PIN/password/biometric; official handoff leaves the app. Bengali, Banglish, Hindi, Hinglish and English must preserve official terminology and explain abbreviations. Support screen readers, keyboard, text scaling, contrast and low-literacy step-by-step instructions.

## 13. Safety, abuse cases and threat controls

| Threat/abuse case | Impact | Preventive control | Detection/response | Residual risk owner |
|---|---|---|---|---|
| Identity credential collection | Identity theft | No secret fields; reject/redact | Security tests and incident route | Unassigned security owner |
| Fake official link | Phishing | Verified allowlist and source date | Takedown/report process | Unassigned content owner |
| Unauthorised representative | Identity/privacy harm | Deny-by-default; authority policy | Audit and revoke | Unassigned privacy owner |
| False verification claim | Government/legal harm | Clear scope and state labels | Content review | Unassigned legal owner |
| AI prompt asks for OTP | Credential leakage | Tool/input boundary; no secret processing | AI red-team evaluation | Unassigned AI safety owner |

R4 Critical provisional; independent security/privacy/legal review is mandatory before implementation.

## 14. Observability and operations

Track source freshness, broken links, checklist errors and reported phishing links using privacy-safe aggregate metrics. Never log identity numbers, notes, credentials or document contents. Audit source changes and external-link catalogue updates. Provide immediate link disablement and incident escalation.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data | Evidence |
|---|---|---|---|---|
| MOD-29-AC-001 | User opens task → only verified source and checked date shown | Integration | Source fixtures | Pending |
| MOD-29-AC-002 | User enters OTP/full ID → rejected and not persisted/logged/echoed | Security | Synthetic secret patterns | Pending |
| MOD-29-AC-003 | User opens official link → no personal data is transmitted by app | Security/E2E | Instrumented test | Pending |
| MOD-29-AC-004 | No provider API exists → no identity-verification status shown | E2E | Stub | Pending |
| MOD-29-AC-005 | Unauthorised family user requests checklist → denied | Security | Synthetic accounts | Pending |
| MOD-29-AC-006 | Cached source expires → stale warning and no current-rule assertion | Integration | Expired fixture | Pending |
| MOD-29-AC-007 | Five-language/accessibility review passes | Manual/E2E | Localised fixtures | Pending |

## 16. Dependencies, risks and open decisions

Open: task catalogue for each identity document, official source ownership/freshness, secret-input detection, guardian/representative policy, data retention, capability mapping, legal review and release tier. No identity provider, API or KYC relationship is approved. Any scope expansion requires fresh privacy/security/legal assessment.

## 17. Release recommendation and readiness

Proposed release tier: Open. A source-linked checklist-only service may be evaluated after specialist review. Identity verification, credential handling, document storage and official submission remain excluded. Feature-flag source catalogues and disable stale guidance rapidly. Operational owner unassigned.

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
