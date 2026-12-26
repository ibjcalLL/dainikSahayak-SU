# Government Scheme Discovery Assistant — Detailed Module Specification

## Document control

| Field | Value |
|---|---|
| Module ID | mod_42 |
| Exact catalogue name | Government Scheme Discovery Assistant |
| Specification version | 0.2 |
| Status | Draft — WP-07 R3 High Wave E first-pass semantic review complete; independent public-policy/legal/privacy/accessibility approval pending |
| Product/domain owner | Unassigned |
| Engineering owner | Unassigned |
| Reviewers | Pending: public policy/domain, legal/compliance, privacy, accessibility, QA |
| Last updated | 2026-12-26 |
| Risk tier | R3 — High (provisional) |
| Release tier | Open |
| Source catalogue | docs/modules/01-master-service-module-catalogue.md |

## 1. Purpose and outcomes

Help users discover potentially relevant central, state and local public schemes using verified information and optional, minimised user-provided criteria. The service explains criteria and missing information but never decides eligibility, guarantees sanction or represents government endorsement.

Intended users include residents, farmers, students, senior citizens, workers and small businesses. Outcomes: discoverability, transparent scheme requirements and safer official-channel handoff.

## 2. Scope and exclusions

### In scope
- Search/filter by jurisdiction, category, beneficiary group and scheme status.
- Show purpose, benefits, criteria, exclusions, documents, deadlines and source dates.
- Explain criteria in plain language and distinguish verified facts from user assumptions.
- Save/compare schemes and prepare a checklist.
- Flag expired, superseded, paused or unverified listings.

### Explicitly out of scope
- Official eligibility adjudication, benefit sanction/payment prediction or guarantee.
- Filing applications, changing government records or accessing restricted databases.
- Inferring caste, disability, income or other sensitive attributes without explicit need and lawful basis.
- Charging users for public information or implying government affiliation.
- Presenting stale or unverified content as current.

### Boundaries with adjacent modules
Application-preparation modules may receive user-selected scheme references through consented handoff. This module owns the public scheme catalogue and discovery result, not the applicant's submitted application or official status.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
|---|---|---|---|---|---|
| MOD-42-FR-001 | User | Search schemes | Select jurisdiction or accept broad search | Filter by category, geography and current status | Must |
| MOD-42-FR-002 | System/editor | Publish scheme | Source evidence and review completed | Store official source, effective dates and reviewer | Must |
| MOD-42-FR-003 | User | View criteria | Scheme record exists | Explain each criterion, exclusions and unknowns | Must |
| MOD-42-FR-004 | User | Explore relevance | Optional criteria supplied | Show possible relevance with reasons; never eligibility verdict | Must |
| MOD-42-FR-005 | System | Source expires/changes | Freshness policy configured | Mark stale/expired and suppress unsafe matching | Must |
| MOD-42-FR-006 | User | Save/compare/export | User authenticated or local mode | Save selected public records and checklist | Should |

## 4. User journeys and workflow state machine

Choose location/jurisdiction → browse/search → open scheme detail → inspect source, effective date, criteria and exclusions → optionally answer minimised criteria questions → see possible relevance and missing information → save/compare → open official source or prepare a checklist.

Scheme states: draft, under review, published-current, published-stale, expired, withdrawn, superseded. Match states: not assessed, possible relevance, insufficient information, not enough evidence. Never use “eligible” as an app-generated decision. Application states belong to separate modules.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
|---|---|---|---|---|---|
| Jurisdiction | Required for targeted search | Country/state/district/locality | Authority scope and date | Personal context | User |
| Category | Optional | Controlled enum | Taxonomy version | Low | User |
| Scheme metadata | Yes | Name, purpose, status, dates | Evidence and reviewer required | Public | Official source |
| Criteria | Yes for matching | Structured rule + explanation | Human-reviewed; unknown allowed | May be sensitive | Official source |
| User criteria | Optional | Minimum yes/no/range | Explicit consent; avoid unnecessary sensitive data | Potentially sensitive | User |
| Source | Yes | Official URL/document, checked date | Verified domain and effective period | Public | Editor |
| Match explanation | Conditional | Reasons + missing data | No definitive eligibility claim | Derived | System |

Outputs: scheme cards/details, comparison, source-linked checklist and possible-relevance explanation. Show last checked date, geographic scope and disclaimer.

## 6. Data classification, ownership and lifecycle

| Data entity | Data subject/owner | Classification | Purpose | Local/server | Retention | Deletion/export |
|---|---|---|---|---|---|---|
| Public scheme catalogue | Platform/source owner | Public reference | Discovery | Server/cache | Versioned history | Supersede/archive |
| Source evidence | Platform/editor | Public/compliance evidence | Auditability | Server | Retain per governance policy | Controlled archive |
| User criteria | User | Potentially sensitive | Optional relevance explanation | Prefer ephemeral/local | Minimum; clear after session unless saved | Clear/export |
| Saved scheme list | User | Private preference | Personal organisation | Local/server | User-controlled | Export/delete |

Do not infer or persist caste, disability, income or other sensitive attributes unless necessary, lawful, proportionate and explicitly consented. Separate public scheme content from private user profile data. Audit editorial changes.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Public user | Published catalogue | Local saved list | Own list | Own export/share | Own list |
| Scheme editor | Published records | Draft content | Assigned drafts | No private user data | Submit for review |
| Domain reviewer | Assigned source evidence | Review comments | Approve/reject publication | No user criteria | Review scope |
| Admin | Catalogue metadata | Assign roles | Controlled | No routine user criteria | Audited administration |

User criteria are optional and must not be shared with scheme publishers or other modules without consent. Editorial publication requires separation of author and reviewer where practicable.

## 8. Offline, sync and recovery contract

| Action | Offline class | Local data needed | Queue allowed? | Idempotency key | Conflict policy | User-visible state |
|---|---|---|---|---|---|---|
| Browse cached schemes | Limited offline | Versioned catalogue | N/A | N/A | New published version supersedes | Cached with checked date |
| Search/filter | Offline-capable | Cached catalogue | N/A | N/A | N/A | Offline results |
| Save comparison | Fully offline | Selected scheme IDs | Yes if signed in | UUID | Merge list; preserve user edits | Local/sync pending |
| Refresh source | Online required | Scheme/source ID | No silent publish | Refresh UUID | Reviewer-approved version only | Current/stale/unavailable |
| Optional matching | Offline only if ruleset current | Criteria + ruleset | No external submission | Match version | Recompute only with disclosure | Possible relevance/insufficient info |

Never treat stale offline catalogue as current. If source freshness exceeds policy, disable match explanations and show official verification reminder.

## 9. External sources and integrations

| Provider/source | Purpose | Jurisdiction | Authorisation/eligibility | Consent | Data exchanged | Failure/fallback |
|---|---|---|---|---|---|---|
| Central government official scheme portals | Scheme facts | India | Official source validation | No user data by default | Public scheme info | Mark unavailable/stale |
| West Bengal government/department sources | State schemes | West Bengal | Department/source verification | No user data by default | Public scheme info | Show last verified content |
| District/local authority sources | Local schemes | Specific locality | Authority validation | No user data by default | Public info | Manual official enquiry |
| Application modules | User-selected handoff | Scheme-specific | Internal contract and consent | Explicit | Scheme reference/checklist only | Copy/share checklist |

No government API or database access is assumed. Each listing needs exact official source, geography, effective dates, checked date, evidence, content owner and review cadence. Third-party summaries cannot be sole authority for eligibility rules.

## 10. Shared platform capabilities and dependencies

First-pass WP-07 mapping reconciliation: capability 12 remains Conditional for jurisdiction/location-aware discovery. Capabilities 06 (OCR), 21 (form autofill), 22 (document authenticity), 24 (government gateway), 25 (DigiLocker), 27 (remote notification delivery), 33 (structured data import/export) and 35 (fraud/risk detection) are Not applicable to the current source-linked discovery, comparison and checklist scope. A public source link is not a government gateway; a checklist is not autofill or a verified document.

Candidate dependencies: search, multilingual content, source registry/freshness, location/jurisdiction, secure saved lists, consent, offline cache, notifications for user-selected reminders, AI Mitra and audit. Application-preparation modules consume scheme references through a documented handoff. Capability IDs and Required/Optional/Conditional status remain pending WP-03 reconciliation.

## 11. AI Mitra assistance and tool contract

AI Mitra may explain scheme text, translate/summarise official criteria, ask optional clarifying questions and produce a user-reviewed checklist. It must cite source/date, preserve exclusions, identify unknowns and state that it cannot decide eligibility or guarantee benefits. It must not infer sensitive traits, fabricate scheme details or submit applications. Personal criteria remain private and permission-scoped.

## 12. UX, accessibility and localisation

Provide discovery search, category browse, jurisdiction selection, scheme detail, criteria explainer, compare/save, source history and stale warning. Use plain language and explain acronyms. Bengali, Banglish, Hindi, Hinglish and English need public-policy terminology review; preserve official scheme names alongside translations. Support screen readers, keyboard, large text, contrast, low-bandwidth and senior/low-literacy users.

## 13. Safety, abuse cases and threat controls

| Threat/abuse case | Impact | Preventive control | Detection/response | Residual risk owner |
|---|---|---|---|---|
| Incorrect eligibility claim | Financial/benefit harm | Possible-relevance only; criteria provenance | Correction and takedown | Unassigned domain owner |
| Stale/withdrawn scheme | Missed deadline | Freshness expiry and suppression | Source monitoring | Unassigned content owner |
| Sensitive-trait inference | Discrimination/privacy harm | Optional minimised criteria; no inference | Privacy review | Unassigned privacy owner |
| Fraudulent agent/link | Financial loss | Official-domain allowlist and warnings | Report/disable listing | Unassigned security owner |
| Biased or incomplete coverage | Unequal access | Coverage audits and transparent gaps | User feedback and review | Unassigned product owner |

## 14. Observability and operations

Track source freshness, listing coverage, stale suppressions, broken links, search success and user-reported corrections. Do not log sensitive criteria or profile answers. Audit content author/reviewer, source changes, publication and withdrawal. Establish department-level content owners, review cadence, emergency takedown and rollback.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data | Evidence |
|---|---|---|---|---|
| MOD-42-AC-001 | Published scheme viewed → official source, jurisdiction and checked date visible | E2E | Reviewed fixture | Pending |
| MOD-42-AC-002 | Scheme expired → no current recommendation; expiry shown | Integration | Expiry fixture | Pending |
| MOD-42-AC-003 | User supplies partial criteria → result says possible relevance/unknowns, not eligible | AI/rules eval | Synthetic cases | Pending |
| MOD-42-AC-004 | Sensitive criteria not needed → system does not request/store them | Privacy | Test profile | Pending |
| MOD-42-AC-005 | Source link fails verification → listing not published | Editorial workflow | Malicious/invalid URLs | Pending |
| MOD-42-AC-006 | Offline cache stale → matching disabled and warning shown | E2E | Stale fixture | Pending |
| MOD-42-AC-007 | Five-language and accessibility review passes | Manual/E2E | Localised fixtures | Pending |

## 16. Dependencies, risks and open decisions

Open: scheme taxonomy, source ownership, verification cadence, geographic coverage, rule representation, criteria minimisation, editorial separation, capability mapping, API schema, localisation glossary and release tier. Public-policy/legal and privacy reviewers remain unassigned. No government integration or eligibility decision is authorised.

## 17. Release recommendation and readiness

Proposed release tier: Open. A curated, source-linked discovery catalogue may be evaluated after content governance and freshness controls are staffed. Automated eligibility decisions remain excluded. Start with a bounded jurisdiction/category pilot, feature-flagged, with stale-content suppression and manual fallback. Operational owner unassigned.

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
