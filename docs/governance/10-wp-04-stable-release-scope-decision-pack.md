# WP-04 Stable Release Scope Decision Pack

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 — Stable Release scope decision preparation
- Version: 0.1
- Status: Draft decision pack; approval pending
- Decision authority / product owner: Unassigned
- Related evaluation: `docs/delivery/10-stable-release-candidate-evaluation-matrix.md`

## 1. Decision sought

Prepare an evidence-based Stable Release 1.0 scope decision without prematurely locking a module list. The decision must choose a coherent product slice that the team can build, secure, test, support and operate—not simply the largest feasible catalogue subset.

This pack does not itself approve any module, release date, provider integration, technology stack or launch commitment.

## 2. Current evidence baseline

| Evidence area | Current state | Consequence for scope |
|---|---|---|
| Planning catalogue | 102 module IDs/names preserved | Catalogue is not a release list. |
| Shared capabilities | 38 capability definitions | Only capabilities required by selected workflows need full Stable delivery; foundational controls remain mandatory. |
| Detailed module specifications | Eight pilot drafts | These drafts need domain and specialist review; other candidate modules still need equivalent specifications. |
| Pilot capability traceability | Eight pilot mappings reconciled provisionally | Required/optional/conditional labels remain subject to product and architecture review. |
| Platform ownership | Role matrix drafted; all role-holders unassigned | Operational accountability is not yet staffed. |
| API/event contracts | Governance standard proposed | Runtime contracts and implementation evidence do not yet exist. |
| External providers | Eligibility register created; providers unidentified/unapproved | Stable baseline should avoid dependence on unapproved external providers. |
| Technology stack | Candidate stack only | Proof of concept and architecture decision remain prerequisites. |
| Delivery automation | CI/CD strategy documented | Workflows, builds and test evidence must not be assumed implemented. |
| Release scope | Existing candidate list only | Explicit product decision remains open. |

## 3. Decision principles

1. Select an end-to-end coherent experience rather than a disconnected collection of demos.
2. Prefer bounded workflows with clear local value and low provider dependence for the first release.
3. Include identity, security, privacy, consent, audit, recovery, accessibility and support foundations regardless of module count.
4. Treat high-risk and sensitive workflows as conditional on specialist review and operational capability.
5. Keep external actions disabled until provider eligibility, legal basis, security, consent and reconciliation are evidenced.
6. Do not promise offline support beyond tested action-level behaviour.
7. Do not include AI Mitra execution until the relevant module tool contract and confirmation policy are tested.
8. Preserve the 102-module planning scope; moving a module out of Stable does not remove it from the product plan.
9. Set no calendar launch date before team capacity, estimates, provider access and quality evidence exist.
10. A Stable scope decision must include exclusions and deferred work, not just included IDs.

## 4. Candidate disposition summary

The detailed 20-row evaluation is maintained in the Stable Release Candidate Evaluation Matrix. Its preliminary groupings are:

| Preliminary group | Candidate modules | Interpretation |
|---|---|---|
| Early candidates for specification/prototype | mod_10, mod_39, mod_40, mod_41, mod_43, mod_54, mod_68, mod_69, mod_99 | Bounded local workflows that may provide early product value; still not release-approved. |
| Candidates needing foundation/dependency evidence | mod_37, mod_66, mod_97, mod_101 | Useful workflows with sharing, account, file or operational concerns that need additional design and testing. |
| Candidates needing specialist or enhanced review | mod_11, mod_12, mod_48, mod_50, mod_51, mod_52, mod_62 | Financial assumptions, tax accuracy, minors, translation quality, document privacy, speech permissions or emergency expectations need additional evidence. |

These are prioritisation labels for further work only. They are not formal risk tiers and do not replace the module risk rubric.

## 5. Stable platform foundation workstream

Before a public Stable release, the programme must demonstrate at least:

- Account registration/authentication, recovery, session management and account isolation.
- Permission and consent model, record-level grants, revocation and audit.
- Privacy notice, data inventory, retention, export/deletion and backup-expiry handling.
- Secure local storage and key protection, backup integrity and recovery drills.
- Versioned API contracts, error semantics, idempotency and safe operation states.
- Offline/sync classification, conflict handling and recovery for every included workflow.
- Navigation, search/service discovery, language selection and accessibility baseline.
- Local notifications and notification preference controls for included reminder workflows.
- Secure file processing if any file-based module is selected.
- AI Mitra safe navigation and help; execution tools only after module-specific testing.
- Support channel, incident response, monitoring, release rollback and operational ownership.
- Reproducible build, automated tests, artifact signing/provenance and release evidence.

The required capability-to-module subset must be derived after a shortlist is chosen. Do not claim that all 38 capabilities are fully implemented for Stable.

## 6. Gate sequence

| Gate | Required output | Exit evidence |
|---|---|---|
| G0 — Scope proposal | Candidate shortlist and user problem statement | Product review of value and boundaries |
| G1 — Feasibility | Module specification, estimates and dependency map | Engineering and platform review |
| G2 — Risk clearance | Data map, permission model and specialist reviews | Security/privacy/legal/domain decisions recorded |
| G3 — Prototype | End-to-end vertical slice | Usability, offline, accessibility and technical evidence |
| G4 — Implementation complete | Feature-complete candidate | Code review, migrations and automated tests |
| G5 — Release candidate | Integrated app and operational runbooks | Security, regression, performance and recovery evidence |
| G6 — Stable approval | Explicit release decision | Named approver, scope, known limitations and rollback plan |

A gate may return a module to an earlier stage. A passed module gate does not automatically pass the overall platform release gate.

## 7. Required decision record template

For each proposed module:

| Field | Decision record |
|---|---|
| Module ID and exact name | |
| Included workflow and exclusions | |
| Product/domain owner | |
| Engineering owner | |
| Risk tier and reviewers | |
| Required capability IDs | |
| Data classification and permissions | |
| Offline class and sync evidence | |
| External provider status/fallback | |
| Estimate and delivery dependency | |
| Acceptance/test evidence | |
| Operational support and recovery | |
| Decision: Include / Defer / Exclude | |
| Approver, date and rationale | |

For the overall release:
- Included module IDs and exact scope.
- Foundation capabilities and operational services.
- Explicit exclusions and deferred candidates.
- Supported platforms, locales and offline claims.
- Known limitations and provider dependencies.
- Security/privacy review status.
- Test and recovery evidence.
- Named release owner and approval authority.
- Rollback and incident communications plan.

## 8. Open decisions and actions

1. Assign product decision authority and accountable product owner.
2. Validate candidate priorities with representative users, including low-literacy, senior, rural and accessibility contexts.
3. Complete detailed specifications for the chosen shortlist.
4. Estimate foundation and module work with engineering capacity.
5. Validate technology candidates with a reproducible proof of concept.
6. Confirm operational support, privacy/legal review and incident response capacity.
7. Select a shortlist only after G0/G1 evidence; do not yet label it Stable-approved.
8. Record final module inclusion/exclusion in a versioned release decision after G6 requirements are satisfied.

## 9. Disposition

**WP-04 scope preparation is in progress.** A preliminary candidate evaluation matrix and this decision pack provide a review framework. No Stable Release module list has been approved. All 102 modules remain in approved planning scope, and release placement remains open.
