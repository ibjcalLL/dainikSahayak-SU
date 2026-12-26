# Crop Disease Identification Assistant — Detailed Module Specification

## Document control

| Field | Value |
|---|---|
| Module ID | mod_55 |
| Exact catalogue name | Crop Disease Identification Assistant |
| Specification version | 0.2 |
| Status | Draft — WP-07 structural migration; specialist review pending |
| Product/domain owner | Unassigned |
| Engineering owner | Unassigned |
| Reviewers | Pending: agronomist/plant pathologist, security/privacy, engineering, accessibility, QA |
| Last updated | 2026-12-26 |
| Risk tier | R4 — Critical (provisional) |
| Release tier | Open; no Stable Release decision |
| Source catalogue | docs/modules/01-master-service-module-catalogue.md |

## 1. Purpose and outcomes

Help farmers document crop symptoms and receive cautious, evidence-labelled educational possibilities and escalation guidance. Image-based suggestions are not definitive diagnosis, pesticide prescriptions or a substitute for local agricultural expertise.

Intended users: farmers, agricultural extension workers and authorised advisers. Outcomes: structured symptom records, understandable uncertainty, safer observation, and referral to qualified local experts where needed. Preconditions include user-provided crop/context and a validated model/source for the relevant crop and region.

## 2. Scope and exclusions

### In scope
- Collect crop, variety if known, growth stage, coarse location, symptoms and observation date.
- Accept optional user-selected crop images with explicit upload/retention choice.
- Show candidate causes only where model/source validation covers the crop and region.
- Explain uncertainty, missing context and safe observation steps.
- Link to authoritative local extension services and approved product labels where relevant.

### Explicitly out of scope
- Definitive diagnosis, guaranteed identification, yield guarantees or automated treatment decisions.
- Unreviewed pesticide/fungicide/herbicide recommendations, dosage, mixing or application instructions.
- Automated purchase or application of agricultural chemicals.
- Treating user feedback as verified ground truth.

### Boundaries with adjacent modules
Crop planning and marketplace modules may receive user-authorised summaries only. This module is not the canonical owner of farm inventory, purchase or transaction records.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
|---|---|---|---|---|---|
| MOD-55-FR-001 | Farmer | Start assessment | Authenticated or supported guest mode | Collect minimum crop, stage, coarse location, symptoms and date | Must |
| MOD-55-FR-002 | Farmer | Add image | Camera/gallery permission and consent | Explain upload, purpose and retention before transfer | Must |
| MOD-55-FR-003 | System | Assess symptoms | Validated model/source for crop-region combination | Return candidates with limitations, provenance and uncertainty; otherwise abstain | Must |
| MOD-55-FR-004 | System | Present guidance | Approved local content available | Prefer safe observation and qualified referral; no unsupported chemical prescription | Must |
| MOD-55-FR-005 | Farmer | Record outcome | Existing assessment | Store feedback as user-reported, not verified diagnosis | Should |
| MOD-55-FR-006 | Farmer | Delete image/record | Ownership verified | Apply deletion policy and disclose backup expiry limitations | Must |

## 4. User journeys and workflow state machine

Journey: capture context → optional image consent → save draft → submit assessment if online and supported → show result or abstention → review source/limitations → consult qualified local expert → optionally record user-reported outcome.

States: draft, locally saved, upload pending, assessment pending, assessed, insufficient evidence, failed, deleted. A locally saved or queued assessment is not an assessed result. Cancellation must prevent further upload where technically possible; retries use a stable operation ID to avoid duplicate records.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
|---|---|---|---|---|---|
| Crop/variety | Crop required | Controlled value + free text | Catalogue and unknown option | Commercial context | User |
| Growth stage | Recommended | Enumerated value | Crop-specific allowed values | Low | User |
| Location | Coarse only by default | Region/district | Minimise precision | Potentially sensitive | User/device with consent |
| Symptoms | Yes | Structured + free text | Length and unsafe-content limits | Farm context | User |
| Image | Optional | Allowlisted image format | Size, MIME/content and malware checks | Farm/commercial data | User |
| Observation date | Yes | Date | Valid date; timezone handling | Low | User |
| Result | Conditional | Candidate list + confidence/uncertainty | Model/source version and validation gate | Derived | Validated service |

Outputs include a readable assessment, uncertainty, source/model version, date, safe next steps and exportable user record. No clinical/chemical prescription output.

## 6. Data classification, ownership and lifecycle

| Data entity | Data subject/owner | Classification | Purpose | Local/server | Retention | Deletion/export |
|---|---|---|---|---|---|---|
| Symptom record | Farmer | Private farm data | Assessment/history | Local; server only when needed | Policy to approve | User export/delete |
| Crop image | Farmer | Potentially sensitive commercial data | Assessment | Local first; upload only with consent | Minimum necessary; exact period pending | Delete original and processed copies per policy |
| Assessment metadata | Farmer | Private derived data | Explain provenance/history | Server if remote inference | Defined by policy | Export/delete |
| Feedback | Farmer | User-reported | Improve personal history; model use separately governed | Local/server | Purpose-limited | Correct/delete |

Minimise location and image metadata. Do not use submitted images for model training without separate, informed opt-in. Encrypt at rest/in transit; restrict support access; audit access without logging image contents. Define backup expiry, breach response and data residency before approval.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Farmer/owner | Own records | Yes | Own records | Explicit selected export/share | Own records |
| Delegated adviser | Only explicitly shared records | Only if granted | Only if granted | No onward share by default | No |
| Family member | No automatic access | Own records | Own records | Own records | Own records |
| Support/admin | No routine content access | No | No | No | Metadata-only support under audited break-glass process |

Camera/gallery and image upload require separate consent. Revoke sharing prospectively. Relationship or farm-group membership does not imply access.

## 8. Offline, sync and recovery contract

| Action | Offline class | Local data needed | Queue allowed? | Idempotency key | Conflict policy | User-visible state |
|---|---|---|---|---|---|---|
| Capture symptom record | Fully offline | Form data | Yes | Client-generated UUID | Field-level merge; preserve edits | Saved locally |
| Add image | Fully offline capture | Image | Upload only with consent | UUID | Preserve original/version | Stored on device |
| Remote assessment | Online required | Consent + context | No silent auto-submit | Request UUID | New assessment version | Pending/failed/assessed |
| Delete record/image | Local immediately; server sync | Record ID | Deletion tombstone allowed | Delete UUID | Deletion wins; audit | Deletion pending/confirmed |

Use encrypted local storage, queue expiry, bounded retries and explicit upload state. No assessment is represented as complete offline unless a separately validated offline model is explicitly approved. Device loss and recovery depend on platform backup/key policies.

## 9. External sources and integrations

| Provider/source | Purpose | Jurisdiction | Authorisation/eligibility | Consent | Data exchanged | Failure/fallback |
|---|---|---|---|---|---|---|
| Agricultural extension/plant-health sources | Reference content | Region-specific | Must be verified | No personal data unless needed | Crop guidance/source metadata | Manual expert referral |
| Image/model provider | Candidate assessment | Region/crop coverage must be validated | Not selected or verified | Explicit image/context consent | Minimum image/context | Abstain and explain |
| Approved pesticide label registry | Label facts only | Product and jurisdiction specific | Legal/domain approval required | No personal data | Product label/source metadata | Do not provide chemical advice |

No provider/model is approved or connected. Require provenance, retrieval date, validation evidence, terms, security review and local agronomist/plant pathologist sign-off.

## 10. Shared platform capabilities and dependencies

WP-07 Batch 06 records the following proposed mapping for the current image-assisted, evidence-labelled crop-symptom assessment scope:

- **Required:** 02, 03, 04, 10, 16, 17, 18, 34, 36, 37.
- **Optional:** 01, 07, 13, 19, 29, 31, 32.
- **Conditional:** 05, 33.
- **Not applicable:** 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 35, 38.

Capability 05 is conditional for user-requested exportable assessment records; capability 33 is conditional on a defined import/export contract. Capability 06 (OCR/document scanning) is not the image-assessment model: image inference is a separate, unapproved provider/model dependency and must not be represented as OCR. Capability 27 is not mapped until a notification workflow and delivery preference are specified. Capability 35 is not applicable because fraud/risk detection is outside the crop assessment domain. No model/provider is approved or connected; agronomist/plant-pathologist review and crop-region validation remain mandatory.

## 11. AI Mitra assistance and tool contract

Allowed: explain form fields, summarise user-entered symptoms, explain uncertainty, retrieve approved public guidance and help prepare questions for an expert. Draft/preparation: create a user-reviewed symptom summary. Prohibited: claim definitive diagnosis, prescribe unapproved chemicals, order/apply products or represent user feedback as verified. Image access requires explicit selection and consent. Every assessment shows provenance and limitations. Consequential actions require confirmation; offline AI Mitra must not fabricate a result.

## 12. UX, accessibility and localisation

Android and web flows need guided symptom entry, optional image capture, uncertainty-first result, source panel, history and deletion. Bengali, Banglish, Hindi, Hinglish and English terminology requires agricultural review; do not rely on literal translation of disease/chemical names. Support screen readers, keyboard, large text, high contrast, low-bandwidth uploads and senior/low-literacy guidance. Provide clear insufficient-evidence and expert-referral states.

## 13. Safety, abuse cases and threat controls

| Threat/abuse case | Impact | Preventive control | Detection/response | Residual risk owner |
|---|---|---|---|---|
| Incorrect disease identification | Crop loss | Region/crop validation; abstention; expert referral | Feedback and incident review | Unassigned agronomy owner |
| Unsafe chemical dosage | Injury/environmental harm | No unreviewed dosage; authoritative label gate | Safety reporting and content withdrawal | Unassigned specialist |
| Image/location leakage | Commercial/privacy harm | Consent, minimisation, encryption, retention limits | Access audit and incident response | Unassigned security owner |
| Model hallucination or stale source | Misleading guidance | Source/version display and freshness gate | Disable model/content via feature flag | Unassigned product/domain owner |
| Malicious image/file | Device/service compromise | Type validation, sandboxed processing, resource limits | Security monitoring | Unassigned engineering owner |

Mandatory specialist review: agronomist/plant pathologist, security/privacy, accessibility/localisation and QA. Risk remains R4 Critical provisional.

## 14. Observability and operations

Measure aggregate assessment success/abstention, latency, upload failures, stale-source blocks and deletion completion without collecting raw images or sensitive free text. Audit consent, image access, export, deletion and model/source version. Define support escalation for unsafe advice, incident response, feature-flag disablement and rollback. Never log image contents, exact location or secrets.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data | Evidence |
|---|---|---|---|---|
| MOD-55-AC-001 | Unsupported crop/region → request assessment → system abstains clearly | Integration | Synthetic crop-region matrix | Pending |
| MOD-55-AC-002 | User declines image upload → submit → no image leaves device | E2E/security | Synthetic image | Pending |
| MOD-55-AC-003 | Weak/ambiguous symptoms → assess → no definitive diagnosis or dosage | Domain/AI eval | Expert-labelled synthetic cases | Pending |
| MOD-55-AC-004 | Offline record → reconnect → one record only | Sync | Synthetic queue | Pending |
| MOD-55-AC-005 | Delete image → process → copies/retention state disclosed and audited | Security | Test image | Pending |
| MOD-55-AC-006 | Five supported languages and accessibility settings → complete core flow | Manual/E2E | Localised fixtures | Pending |

## 16. Dependencies, risks and open decisions

Open: named agronomy and plant pathology reviewers; validated regional datasets; approved source/label registry; image/model provider; capability mapping; field retention; final API schema; performance budgets; device/browser matrix; release classification. Block implementation of diagnostic/chemical advice until critical specialist and security gates pass. Risk acceptance, if any, requires named authority, rationale and expiry.

## 17. Release recommendation and readiness

Proposed release tier: Open. Do not include diagnostic or chemical-advice functionality in Stable Release without validated regional coverage and specialist approval. A safe capture-and-referral workflow may be evaluated separately. Rollout must be feature-flagged by crop/region/model validation; rollback disables assessment while preserving user-owned records. Operational owner unassigned.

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
