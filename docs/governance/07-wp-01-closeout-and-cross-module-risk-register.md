# WP-01 Close-out — Module Catalogue Review and Cross-Module Risk Register

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-01 — Catalogue validation
- Status: Five initial module review groups complete; WP-01 overall remains partially open pending capability-register review and detailed follow-up
- Canonical source: `docs/modules/01-master-service-module-catalogue.md`
- Review groups: mod_01–mod_20, mod_21–mod_40, mod_41–mod_60, mod_61–mod_80, mod_81–mod_102
- Important: This is a planning and documentation review. It is not legal, regulatory, professional, provider, security-audit, implementation or release approval.

## 1. Executive outcome

The module catalogue's structural baseline records 102 entries, 102 unique IDs and 102 unique names, with no duplicate IDs/names or missing IDs in mod_01–mod_102.

All five initial module-domain review groups are now documented:

| Group | Module range | Modules | Report | Status |
|---|---:|---:|---|---|
| 01 | mod_01–mod_20 | 20 | [Group 01 baseline and review](02-module-catalogue-validation-baseline-and-group-01.md) | Initial review complete |
| 02 | mod_21–mod_40 | 20 | [Group 02 review](03-module-catalogue-validation-group-02.md) | Initial review complete |
| 03 | mod_41–mod_60 | 20 | [Group 03 review](04-module-catalogue-validation-group-03.md) | Initial review complete |
| 04 | mod_61–mod_80 | 20 | [Group 04 review](05-module-catalogue-validation-group-04.md) | Initial review complete |
| 05 | mod_81–mod_102 | 22 | [Group 05 review](06-module-catalogue-validation-group-05.md) | Initial review complete |
| **Total** | **mod_01–mod_102** | **102** | | **Initial review coverage complete** |

The group reviews identify preliminary workflow boundaries, risks, privacy/security considerations, external dependencies, offline classifications and acceptance prompts. They do not amount to complete functional specifications, independent expert validation or module implementation sign-off.

**WP-01 is not fully closed:** the separate 38-item shared platform capability register has not yet received an equivalent item-by-item validation in this work package. Detailed module specifications, ownership, dependency traceability and release decisions also remain outstanding.

## 2. Consolidated cross-module risk register

Risk levels below are planning priorities, not a completed quantitative risk assessment. Each risk needs an accountable owner, likelihood/impact scoring, mitigation evidence and residual-risk acceptance during detailed specification.

| Risk ID | Cross-module risk | Affected scope | Priority | Required control / evidence |
|---|---|---|---|---|
| R-01 | Official draft, user-entered status or cached information is mistaken for an issued certificate, filed application, payment, booking or provider-confirmed result | Government, identity, education, utility, legal, insurance, travel and marketplace workflows | Critical | Separate draft/local/provider-confirmed states; source evidence; explicit confirmation; failure-state tests |
| R-02 | Sensitive identity, financial, health, student, family, employee, customer, land or location data is over-collected or exposed | Across modules, especially mod_02, mod_21–mod_32, mod_37–mod_45, mod_61–mod_91 | Critical | Data inventory, minimisation, purpose-bound consent, encryption, least privilege, audit, retention/deletion tests |
| R-03 | Family, caregiver, employer, cooperative or business roles expose another person's private records | Family, health, student, HR, CRM, cooperative and shared-vault workflows | Critical | Explicit role/relationship model, per-record sharing, adult consent, revocation and negative authorisation tests |
| R-04 | AI Mitra fabricates facts, overstates certainty, bypasses permissions or triggers an irreversible/external action | AI Mitra across all modules | Critical | Tool allowlists, permission checks, source provenance, review-before-action, explicit confirmation and provider-backed status |
| R-05 | Jurisdictional rules, fees, scheme eligibility, tax requirements, legal deadlines or provider policies are stale or incorrectly generalised | Government, legal, tax, identity, utility, insurance and financial modules | High | Source register, geography, effective date, last-verified timestamp, content owner and stale-data tests |
| R-06 | Financial estimates, ledgers, business dashboards or imported statements are inaccurate or mistaken for official balances/accounts | Finance and business modules, especially mod_07–mod_15, mod_37, mod_70–mod_76 | High | Versioned formulas, assumptions, reconciliation, provenance, duplicate detection and domain-reviewed test vectors |
| R-07 | Medical, medicine, veterinary, crop-disease, weather or wellness suggestions cause harm through false certainty | mod_24, mod_38, mod_55–mod_61, mod_82–mod_86, mod_87–mod_90 | Critical | Professional boundaries, trusted sources, uncertainty, escalation, no unsupported diagnosis/prescription, safety evaluation |
| R-08 | Offline sync duplicates external actions or silently overwrites financial, stock, family, health or application records | All offline-enabled modules | High | Per-action offline matrix, idempotency, durable queues, conflict UX, retry policy and recovery tests |
| R-09 | Untrusted documents, images, URLs, QR payloads or uploaded files compromise users or corrupt records | OCR, document vault, editor, QR, converter and AI workflows | High | File validation, safe parsing, malware controls, sandboxing, link warnings, original preservation and retention controls |
| R-10 | Third-party integrations are unavailable, unauthorised, contractually restricted or represented inaccurately | Payments, government, identity, banking, messaging, AI, travel, health and logistics | High | Provider eligibility register, permitted-use review, sandbox evidence, consent, credentials, fallback and operational owner |
| R-11 | Marketplace fraud, counterfeit goods, misleading provenance, unsafe products, exploitative terms or unresolved disputes damage users/artisans | mod_60 and mod_102, plus supplier/marketplace workflows | High | Seller verification, provenance consent, moderation, reporting, refunds/returns, dispute operations and staged go/no-go |
| R-12 | Children, older adults or low-literacy users are exposed to coercion, scams, inaccessible workflows or unsafe delegation | Education, senior assistance, family, health and financial workflows | High | Age-appropriate safeguards, accessible UX, scam warnings, trusted-contact controls and independent consent/revocation |
| R-13 | Language, script, speech or translation errors change legal, financial, health or identity meaning | Bengali, Banglish, Hindi, Hinglish and English across modules | High | Human-reviewed glossary, script/transliteration rules, locale-specific tests and critical-content review |
| R-14 | Modules overlap, duplicate data ownership or implement inconsistent workflows for the same shared domain | All 102 modules and 38 capabilities | Medium | Domain ownership, boundary definitions, capability mapping, canonical entities and ADRs |
| R-15 | Planning documents are mistaken for implemented, tested or released functionality | Entire repository/product | High | Status vocabulary, evidence links, release gates and explicit Not implemented / Not tested states |
| R-16 | mod_100 password-vault scope creates unacceptable credential/key-management risk if treated as a routine utility | mod_100 | Critical if vault scope is selected | Default to safety-assistant-only planning scope; require separate security architecture, independent review and explicit approval for any vault |
| R-17 | mod_102 international rollout begins before export, customs, tax, shipping, payment and returns readiness | mod_102 | High | Preserve five approved phases; separate go/no-go gates and jurisdiction/provider sign-off |

## 3. Cross-cutting mandatory controls

### 3.1 Trustworthy workflow states

Every module with external actions must distinguish at least:
- Draft / locally prepared.
- Awaiting user review.
- User-confirmed action requested.
- Pending provider response.
- Provider-confirmed success.
- Provider-confirmed rejection or failure.
- Unknown / unable to verify.

A locally saved item, generated reference number or AI summary is not provider confirmation.

### 3.2 Data and permission governance

Every detailed specification must identify data owner, subject, classification, purpose, collection basis, local/server location, recipients, retention, deletion, export, audit events and recovery. Test both allowed and denied access. Do not assume family or organisational membership grants record access.

### 3.3 Offline and sync governance

Classify each action—not merely each module—as offline-capable, offline-assisted or online-required. Specify what can be cached, queued, retried or never queued. Consequential external actions must not auto-submit on reconnection. Resolve concurrent edits without silent overwrite.

### 3.4 Source and provider governance

For changing rules, schemes, rates, jobs, weather, directories, market prices and provider status, maintain source identity, jurisdiction, retrieval/verification time, content owner, update cadence and stale/unavailable behaviour. A provider integration is not approved merely because an API or portal exists.

### 3.5 AI Mitra governance

The assistant is a shared interface, not a permission bypass. Every tool/action must declare module scope, data access, side effects, confirmation level, audit event, offline behaviour and failure semantics. It must separate sourced information, user-provided facts and generated suggestions.

## 4. Decisions and items that remain open

1. Complete the item-by-item review of all 38 shared platform capabilities, including purpose, owner, consumers, API boundaries, data classification, offline behaviour, acceptance criteria and release tier.
2. Create detailed specifications for all 102 modules using the canonical template; initial group reviews are not substitutes.
3. Map all modules to the 38 shared capabilities and identify authoritative ownership for shared entities and workflows.
4. Approve a separate Stable Release matrix; the full 102-module planning catalogue does not imply a Stable 1.0 commitment.
5. Validate the proposed technical stack through reproducible proof of concept before locking architecture decisions.
6. Create provider/source eligibility registers for government, identity, banking, payments, messaging, health, education, weather, travel, logistics and marketplace workflows.
7. Complete jurisdiction-specific legal, tax, privacy, health, insurance, agriculture, labour and marketplace reviews where relevant.
8. Decide mod_100 scope. The conservative planning recommendation is a Digital Account Safety Assistant, not password storage, until a separate vault security programme is approved.
9. Preserve mod_102's domestic-first and five-phase international rollout; do not imply international payment, shipping or export readiness.
10. Establish named module/capability owners, measurable acceptance evidence, test fixtures and operational support responsibilities.

## 5. WP-01 exit assessment

| Exit criterion | Status | Evidence / next action |
|---|---|---|
| Catalogue has one stable entry per ID mod_01–mod_102 | Pass at recorded structural baseline | Baseline integrity check; rerun automated check during implementation setup |
| All 102 module IDs and exact names preserved across review groups | Pass at initial review level | Five group reports; detailed automated catalogue-to-spec trace remains required |
| Initial domain/workflow risk review covers all modules | Complete | Five group reports |
| Module specifications, owners and dependencies complete | Open | WP-02 and WP-03 |
| 38 shared capabilities item-by-item reviewed | Open | Capability review workstream |
| Capability-to-module mapping complete | Open | WP-03 |
| Stable Release scope approved | Open | WP-04 |
| Legal/provider/security expert validation complete | Open by module | Module-specific specialist reviews |
| Implementation/test/release readiness demonstrated | Not assessed / not established | Requires code, CI, tests and release evidence |

**WP-01 disposition:** The five-group module catalogue review is complete at an initial planning level. The broader WP-01 package remains partially open until the 38 shared capabilities and required traceability are reviewed. Do not mark all of WP-01 fully closed yet.

## 6. Recommended next work package — WP-02

Create the detailed module specification system:
- Canonical specification template with mandatory fields and status vocabulary.
- Module specification tracker covering mod_01–mod_102.
- Risk-tier and specialist-review rubric.
- Definition of Ready / Definition of Done for a module specification.
- Traceability fields for shared capabilities, APIs, data entities, UX flows, offline actions, tests and release tier.
- Pilot a small representative set of modules across low-, medium- and high-risk domains before scaling specification production.

WP-02 should produce a repeatable, reviewable specification process; it must not silently decide Stable Release scope or claim integrations are available.
