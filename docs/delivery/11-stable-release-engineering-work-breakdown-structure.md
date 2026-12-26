# Stable Release Engineering Work Breakdown Structure

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 03
- Version: 0.1
- Status: Draft planning baseline; engineering/product/security review pending
- Scope: Reusable engineering WBS for a yet-to-be-approved Stable Release slice
- Estimate baseline: Not established; team capacity and owners unassigned

## 1. Purpose and use

This WBS decomposes Stable Release preparation and delivery into estimable work packages, tasks, dependencies, deliverables and completion criteria. It is a planning structure, not a claim that implementation has begun.

The 20-module candidate shortlist remains provisional. Create module implementation tasks only for modules explicitly selected through product governance. Preserve the 102-module catalogue and 38-capability register.

### Estimation fields

For each leaf task, the delivery team must record:
- Work item ID and parent WBS ID.
- Description and bounded outcome.
- Responsible role and named assignee (unassigned until staffed).
- Estimate unit and value (person-hours or person-days; do not mix within a roll-up).
- Confidence (low / medium / high) and assumptions.
- Predecessor IDs and blocking/non-blocking relationship.
- Risk, complexity and external dependency.
- Acceptance criteria and evidence link.
- Status, target iteration and actual effort.
- Reviewer and completion date.

Do not fabricate estimates, velocity, calendar dates or team capacity. Estimate after scope, acceptance criteria and dependencies are reviewed.

## 2. WBS summary

| WBS | Work package | Main output | Key predecessor |
|---|---|---|---|
| 0.0 | Governance and product scope | Approved release scope, owners and decision records | WP-04 scope decision |
| 1.0 | Repository and engineering foundation | Reproducible project structure and developer workflow | Technology proof of concept |
| 2.0 | CI/CD and supply-chain controls | Verified automated checks and controlled artifacts | 1.0 |
| 3.0 | Identity, security and privacy foundation | Authentication, authorisation, consent, audit and data lifecycle | 1.0; security design review |
| 4.0 | Shared backend and contract foundation | API, data, event and module boundaries | 1.0, 3.0 |
| 5.0 | Shared client and experience foundation | Android/web shell, localisation and accessibility baseline | 1.0; UX/stack validation |
| 6.0 | Offline, sync and resilience | Durable local workflows, conflict handling and recovery | 3.0, 4.0, 5.0 |
| 7.0 | Shared capability implementation | Only selected release-required capabilities | 3.0–6.0 |
| 8.0 | Selected module vertical slices | Complete end-to-end candidate workflows | 0.0, 4.0–7.0 |
| 9.0 | AI Mitra integration | Safe navigation/help and approved module tools | 3.0–5.0, selected module contracts |
| 10.0 | Quality engineering and hardening | Security, functional, accessibility, language and performance evidence | 2.0–9.0 |
| 11.0 | Operations and support readiness | Monitoring, support, incident and recovery runbooks | 2.0–10.0 |
| 12.0 | Release candidate and launch decision | Approved, traceable release artifact and decision | 10.0, 11.0 |

## 3. Detailed work packages

### 0.0 Governance and product scope

| ID | Task | Dependency | Deliverable / completion criteria |
|---|---|---|---|
| 0.1 | Assign product decision authority and accountable product owner | None | Named authority and decision rights recorded |
| 0.2 | Validate candidate shortlist with representative users | 0.1 | Research findings, user needs and prioritised outcomes |
| 0.3 | Select Stable candidate modules and bounded workflows | 0.1, 0.2 | Explicit include/defer/exclude decisions with rationale |
| 0.4 | Approve platform targets, locale scope and minimum device/browser baseline | 0.1, 0.2 | Supported platform and language matrix |
| 0.5 | Assign module and platform owners | 0.3 | Accountable roles and named assignees recorded |
| 0.6 | Baseline dependencies, risks, estimates and release assumptions | 0.3–0.5 | Versioned release baseline and change-control record |

### 1.0 Repository and engineering foundation

| ID | Task | Dependency | Deliverable / completion criteria |
|---|---|---|---|
| 1.1 | Validate candidate technology stack with vertical-slice proof of concept | 0.4 | Recorded benchmark, compatibility results and architecture decision |
| 1.2 | Establish approved repository layout and package boundaries | 1.1 | Working project structure consistent with repository architecture |
| 1.3 | Add dependency lockfiles and reproducible local setup | 1.2 | Clean setup succeeds from documented instructions |
| 1.4 | Establish environment configuration and secret handling | 1.2 | Validated configuration; no secrets committed |
| 1.5 | Add developer onboarding and contribution workflow | 1.2–1.4 | A new developer can build/test from documentation |
| 1.6 | Establish coding, review and migration conventions | 1.2 | Reviewed standards enforced by checks where practical |

### 2.0 CI/CD and software supply chain

| ID | Task | Dependency | Deliverable / completion criteria |
|---|---|---|---|
| 2.1 | Implement pull-request lint, type and format checks | 1.2 | Required automated checks run on pull requests |
| 2.2 | Implement unit, component and contract test jobs | 2.1 | Test reports retained and failures block merge |
| 2.3 | Add dependency, secret and source security scanning | 2.1 | Findings triaged with severity and ownership |
| 2.4 | Add web/backend build and artifact verification | 2.1 | Reproducible build outputs and checksums |
| 2.5 | Add Android build/signing workflow when Android target confirmed | 0.4, 2.4 | Protected signing; signing keys never stored in repository |
| 2.6 | Protect main branch and define release approvals | 2.1–2.5 | Required reviewers/checks and deployment permissions configured |
| 2.7 | Generate artifact provenance and dependency inventory/SBOM | 2.4 | Traceable artifact metadata and retained evidence |

### 3.0 Identity, security and privacy foundation

| ID | Task | Dependency | Deliverable / completion criteria |
|---|---|---|---|
| 3.1 | Finalise identity, account recovery and session design | 0.6, 1.1 | Reviewed threat model and testable identity contracts |
| 3.2 | Implement authentication and session lifecycle | 3.1 | Registration/login/recovery/session tests pass |
| 3.3 | Implement role, resource and record-level authorisation | 3.1 | Deny-by-default access tests, including cross-account isolation |
| 3.4 | Implement consent, purpose and revocation records | 3.1 | Consent capture, withdrawal and audit evidence |
| 3.5 | Implement audit event framework and sensitive-action logging | 3.3, 3.4 | Tamper-resistant or protected audit design; no sensitive payload leakage |
| 3.6 | Implement encryption/key lifecycle for local and server data | 3.1 | Key provisioning, rotation/recovery and data-at-rest tests |
| 3.7 | Implement privacy inventory, retention, export and deletion workflows | 3.4–3.6 | Data-subject lifecycle tests including backup expiry/holds |
| 3.8 | Complete security threat review and abuse-case test plan | 3.1–3.7 | Reviewed threat register and tracked mitigations |

### 4.0 Shared backend and contract foundation

| ID | Task | Dependency | Deliverable / completion criteria |
|---|---|---|---|
| 4.1 | Establish API conventions, error envelope and version policy | 1.2, 3.1 | OpenAPI contract and compatibility rules |
| 4.2 | Establish domain ownership and module manifests | 0.6, 1.2 | Module registry with stable IDs and bounded contexts |
| 4.3 | Implement database migration and schema ownership process | 1.2, 3.6 | Repeatable migrations and rollback/forward-fix procedure |
| 4.4 | Implement API authentication/authorisation middleware | 3.2, 3.3, 4.1 | Protected endpoint and object-level access tests |
| 4.5 | Implement idempotency and operation-state conventions | 4.1 | Duplicate/retry and unknown-outcome tests |
| 4.6 | Implement event/async job contract only where required | 4.1, 4.2 | Versioned event schema, deduplication and failure handling |
| 4.7 | Implement health endpoints and privacy-safe telemetry hooks | 4.1, 3.5 | Redacted operational metrics and service health checks |

### 5.0 Shared client and experience foundation

| ID | Task | Dependency | Deliverable / completion criteria |
|---|---|---|---|
| 5.1 | Implement application shell and primary navigation | 0.4, 1.2 | Navigable app shell on approved platforms |
| 5.2 | Implement design tokens and accessible component primitives | UX approval, 1.2 | Reusable components with keyboard/focus/contrast tests |
| 5.3 | Implement locale selection, formatting and resource fallback | 0.4, 5.1 | Locale switching and script rendering tests |
| 5.4 | Add supported language resources for selected workflows | 0.4, 5.3, module specs | Human-reviewed strings and domain terminology |
| 5.5 | Implement service catalogue and permission-safe search | 4.2, 5.1 | Catalogue discovery; private data not exposed in public search |
| 5.6 | Implement dashboard shell and user-controlled widgets | 4.2, 5.1 | Opt-in widget configuration and source permission checks |
| 5.7 | Implement accessibility and senior-friendly interaction modes | 5.2–5.4 | Manual assistive-technology and text-scaling review |

### 6.0 Offline, sync and resilience

| ID | Task | Dependency | Deliverable / completion criteria |
|---|---|---|---|
| 6.1 | Define action-level offline manifest for selected workflows | 0.3, module specs | Each action labelled offline/assisted/online-only |
| 6.2 | Implement local persistence and schema migration | 3.6, 4.3, 5.1 | Encrypted/local account isolation and upgrade tests |
| 6.3 | Implement durable sync queue and idempotent retry | 4.5, 6.2 | Duplicate, interrupted and delayed sync tests |
| 6.4 | Implement conflict policy and user-visible resolution | 6.1–6.3 | No silent overwrite; deterministic conflict tests |
| 6.5 | Implement stale-data and pending/unknown state UX | 4.5, 5.1, 6.3 | User can distinguish saved, queued, confirmed and failed states |
| 6.6 | Implement backup and restore workflow | 3.6, 3.7, 6.2 | Successful restore drill and integrity checks |
| 6.7 | Test low-bandwidth, interruption and device-storage exhaustion | 6.2–6.6 | Degraded-mode tests without data loss |

### 7.0 Shared capability implementation

Only capabilities required by the approved Stable scope should be implemented in this work package. Each capability gets its own child tasks and acceptance tests.

| ID | Candidate capability work | Dependency | Completion evidence |
|---|---|---|---|
| 7.1 | Reminder scheduling and local notification controls (09) | 5.1, 6.1–6.3 | Timezone, recurrence, permission and duplicate-fire tests |
| 7.2 | Document generation/export (05), if selected | 4.1, 5.3, 3.6 | Template versioning, preview and output integrity tests |
| 7.3 | OCR/document scanning (06), if selected | 3.6, file security review | Confidence, user correction, retention and deletion tests |
| 7.4 | Speech adapters (01/07), if selected | 0.4, consent/privacy, provider review | Locale accuracy, permission and retention tests |
| 7.5 | Family sharing (08), if selected | 3.3–3.5 | Invitation, scope, expiry, revocation and audit tests |
| 7.6 | Data import/export (33), if selected | 3.7, file security | Preview, schema validation, provenance and deletion tests |
| 7.7 | Feedback and support intake (31/32) | 3.3, 5.1 | Redaction, case access and response lifecycle tests |
| 7.8 | Dashboard summaries (19), if selected | 4.2, 5.6 | Permission-safe summary and cache invalidation tests |

### 8.0 Selected module vertical slices

For each approved module, create a child WBS under 8.x using this standard sequence. Do not instantiate these tasks for unselected candidates.

| Child task pattern | Activity | Completion criteria |
|---|---|---|
| x.1 | Confirm detailed specification, domain owner and risk review | Reviewed spec, data map and acceptance criteria |
| x.2 | Define domain model and API/event contracts | Versioned contract and ownership |
| x.3 | Implement domain rules and validation | Unit/boundary tests pass |
| x.4 | Implement persistence and migration | Data isolation and migration tests pass |
| x.5 | Implement client screens and accessible states | Approved UX and accessibility checks pass |
| x.6 | Implement offline/sync behaviour | Action-level offline and conflict tests pass |
| x.7 | Integrate required shared capabilities | Contract/integration tests pass |
| x.8 | Add AI Mitra guidance/tools only if approved | Tool permissions, preview and confirmation tests pass |
| x.9 | Complete end-to-end acceptance and documentation | User journey, negative and failure tests pass |
| x.10 | Complete operational handoff | Runbook, telemetry and support notes accepted |

### 9.0 AI Mitra integration

| ID | Task | Dependency | Deliverable / completion criteria |
|---|---|---|---|
| 9.1 | Implement assistant entry point and navigation/help intents | 5.1, 5.3 | Multilingual navigation/help tests |
| 9.2 | Implement typed module tool registry for selected modules | 4.1, 4.2, module contracts | Only allowlisted tools discoverable and callable |
| 9.3 | Enforce per-tool permission and consent checks | 3.3, 3.4, 9.2 | Denied/expired/revoked access tests |
| 9.4 | Implement action preview, confirmation and cancellation | 4.5, 9.2 | Exact-payload confirmation and cancellation tests |
| 9.5 | Implement source, uncertainty and external-state explanations | 4.5, 5.3 | No unsupported claims of transaction/submission success |
| 9.6 | Run prompt injection and tool abuse test suite | 3.8, 9.2–9.5 | Findings remediated or formally risk-accepted |

### 10.0 Quality engineering and hardening

| ID | Task | Dependency | Deliverable / completion criteria |
|---|---|---|---|
| 10.1 | Build synthetic test fixtures and isolated environments | 2.2, 3.7 | No real personal records in routine CI |
| 10.2 | Complete unit, component and contract coverage for selected scope | 7.0–9.0 | Required tests pass; critical paths trace to requirements |
| 10.3 | Complete end-to-end and cross-client regression | 5.0–9.0 | Approved journeys pass on target devices/browsers |
| 10.4 | Complete security and privacy verification | 3.8, 7.0–9.0 | No unresolved critical findings; high risks have owner and disposition |
| 10.5 | Complete localisation and accessibility review | 5.3–5.7, 8.0 | Language/script and assistive-technology evidence |
| 10.6 | Complete performance, battery, storage and low-end device tests | 6.7, 8.0 | Meets approved budgets or documented limitations |
| 10.7 | Complete migration, backup/restore and failure-recovery drills | 4.3, 6.6 | Evidence and recovery runbooks approved |
| 10.8 | Conduct beta feedback and defect triage | 10.1–10.7 | Release-blocking defects resolved; residual risks recorded |

### 11.0 Operations and support readiness

| ID | Task | Dependency | Deliverable / completion criteria |
|---|---|---|---|
| 11.1 | Assign service and incident owners | 0.5 | On-call/escalation responsibility documented |
| 11.2 | Set measurable SLO, RPO and RTO targets | 0.6, architecture evidence | Approved achievable objectives |
| 11.3 | Implement dashboards, alerts and incident runbooks | 4.7, 11.1–11.2 | Alert test and incident exercise completed |
| 11.4 | Establish support intake, privacy-safe diagnostics and escalation | 7.7, 11.1 | Support workflow tested without routine private-data access |
| 11.5 | Establish backup operations and restore schedule | 6.6, 11.2 | Scheduled restore exercise and ownership |
| 11.6 | Establish user communication and service status process | 11.1–11.4 | Incident communication templates and approval path |

### 12.0 Release candidate and launch decision

| ID | Task | Dependency | Deliverable / completion criteria |
|---|---|---|---|
| 12.1 | Assemble release evidence dossier | 10.0, 11.0 | Traceability from scope to tests, risks and operations |
| 12.2 | Produce signed/versioned release candidate | 2.4–2.7 | Artifact provenance, checksum and release notes |
| 12.3 | Complete production deployment and rollback rehearsal | 11.0, 12.2 | Rehearsal evidence and verified rollback/forward-fix |
| 12.4 | Conduct final security, product and operations review | 12.1–12.3 | All release blockers resolved or formally rejected |
| 12.5 | Record explicit Stable release approval | 12.4 | Named approver, exact scope, known limitations and date |
| 12.6 | Execute staged rollout and post-release monitoring | 12.5 | Rollout gates, user support and incident monitoring active |

## 4. Critical-path guidance

The likely dependency chain is:

1. Scope and platform decisions (0.0) plus technology proof of concept (1.1).
2. Repository/CI foundation (1.2–2.7) and security/identity design (3.1).
3. Identity/privacy implementation (3.2–3.8) and API/domain contracts (4.1–4.6).
4. Client shell (5.1–5.4) and offline/sync (6.1–6.5).
5. Only the shared capabilities required by the selected modules (7.0).
6. Selected vertical slices (8.0) and safe AI Mitra integration where included (9.0).
7. Quality hardening (10.0), operations (11.0), then release approval (12.0).

This is a dependency hypothesis. The team may parallelise tasks where contracts are stable and review capacity exists. Do not parallelise by creating conflicting ownership of shared contracts, schemas or security controls.

## 5. Estimation and prioritisation rules

- Use one estimation unit per planning baseline; record uncertainty and assumptions.
- Estimate discovery, design, implementation, code review, test automation, manual testing, documentation and operational handoff separately.
- Include platform work once; do not multiply shared foundation effort by module count.
- Include integration and regression effort for every consuming module.
- Use three-point estimates where uncertainty is high; retain low/most-likely/high values and document assumptions.
- Keep external provider access, legal review and sandbox approval as explicit dependencies, not hidden engineering subtasks.
- Re-estimate after scope changes, proof-of-concept findings or material risk discoveries.
- No target date or total duration should be published until the team, capacity and critical-path estimates are known.

## 6. Work item status model

Use: Proposed → Ready for estimation → Estimated → Ready → In progress → In review → Testing → Done. Use Blocked with a named blocker and next action where necessary. “Done” requires linked acceptance evidence; merged code alone is not sufficient.

## 7. Change control

Any change to a selected module, capability, platform target, locale, offline promise or provider dependency must update:
- Release scope and decision record.
- Module/capability dependency matrix.
- WBS predecessors and estimates.
- Test plan, security/privacy review and operational runbooks.
- User-facing limitations and release notes.

## 8. Current disposition

This WBS is a reusable planning baseline only. No tasks have been estimated, assigned, scheduled or implemented by this document. Stable Release module selection, accountable owners, technology decisions, team capacity and release date remain open.
