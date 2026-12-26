# WP-04 Batch 03 — Engineering WBS Readiness and Estimation Register

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 03
- Version: 0.1
- Status: Draft; estimation and ownership pending
- Related WBS: `docs/delivery/11-stable-release-engineering-work-breakdown-structure.md`

## 1. Outcome

A hierarchical engineering WBS has been created for a future Stable Release. It covers governance, repository/technology validation, CI/CD, identity/security/privacy, backend contracts, client experience, offline/sync, selected capabilities, module vertical slices, AI Mitra, quality, operations and release approval.

This is a planning decomposition. No tasks are assigned, estimated, scheduled or implemented by this document.

## 2. WBS completeness check

| Review area | Included | Current status |
|---|---|---|
| Scope governance and decision authority | WBS 0.0 | Roles and decisions unassigned |
| Technology proof of concept and repository | WBS 1.0 | Stack remains candidate |
| CI/CD and supply chain | WBS 2.0 | Strategy documented; workflows not implemented |
| Identity, security and privacy | WBS 3.0 | Design baseline exists; implementation absent |
| Backend, data and API contracts | WBS 4.0 | Standards documented; runtime contracts absent |
| Android/web experience | WBS 5.0 | Architecture proposed; launch target open |
| Offline, sync and recovery | WBS 6.0 | Policy documented; implementation/tests absent |
| Shared capabilities | WBS 7.0 | Conditional on final module scope |
| Module vertical slices | WBS 8.0 | Instantiate only after module selection |
| AI Mitra | WBS 9.0 | Functional requirements exist; implementation absent |
| Quality and hardening | WBS 10.0 | QA strategy documented; evidence absent |
| Operations and support | WBS 11.0 | Owners and service objectives unassigned |
| Release approval | WBS 12.0 | No release approval or date |

## 3. Estimation prerequisites

Do not baseline effort until the following are available:

1. Approved candidate module list and explicit bounded scope for each selected module.
2. Named product/domain, engineering, security, QA and operations owners.
3. Technology proof-of-concept results and selected platform targets.
4. Module specifications with acceptance criteria and data classification.
5. Capability dependencies and API/event contract boundaries.
6. Offline behaviour per action and required client/server responsibilities.
7. Test strategy, supported devices/browsers and locale acceptance criteria.
8. Provider access/legal review status for any optional external feature.
9. Team composition, availability, review capacity and estimation unit.
10. Operational support coverage and target service objectives.

## 4. Estimation worksheet template

Copy one row per leaf WBS task into the delivery tracker.

| Field | Value |
|---|---|
| WBS ID | |
| Parent work package | |
| Task / outcome | |
| Responsible role | Unassigned |
| Named assignee | Unassigned |
| Estimate unit | Person-hours OR person-days (select one baseline) |
| Low estimate | |
| Most-likely estimate | |
| High estimate | |
| Confidence | Low / Medium / High |
| Assumptions | |
| Predecessor WBS IDs | |
| Blocking dependency | Yes / No |
| Risk / external dependency | |
| Acceptance criteria | |
| Evidence link | |
| Status | Proposed |
| Target iteration | Unscheduled |
| Actual effort | |
| Reviewer / completion date | |

Three-point estimates are recommended for uncertain discovery, provider, migration, security and integration tasks. Do not calculate a delivery date until resource availability and dependency sequencing are known.

## 5. Initial blockers and decisions

| ID | Open item | Why it blocks estimation or execution | Required decision/evidence |
|---|---|---|---|
| B01 | Stable module scope | Number and complexity of vertical slices unknown | Explicit product decision |
| B02 | Accountable owners | No decision or delivery accountability | Named role-holders |
| B03 | Technology stack | Platform and implementation effort depend on proof of concept | Reproducible POC and ADR |
| B04 | Android/web release target | Changes client, test and deployment scope | Platform target decision |
| B05 | Locale release coverage | Translation and QA effort cannot be sized | Locale-by-feature matrix |
| B06 | Offline guarantees | Storage, sync and conflict work depends on action-level promises | Approved offline manifest |
| B07 | Provider eligibility | External work may be unavailable or delayed | Provider evidence and authorisation |
| B08 | Operations objectives | Monitoring, backup and support design lack targets | Approved SLO/RPO/RTO and support model |
| B09 | Detailed specs for selected candidates | Domain rules and tests are not sufficiently bounded | Reviewed module specifications |
| B10 | Team capacity | No credible schedule or total duration can be calculated | Team roster and availability |

## 6. Readiness checklist before sprint planning

A leaf task is ready only when:
- Its outcome and acceptance criteria are clear.
- Its owner and reviewer are identified.
- Required predecessor contracts are stable.
- Data/security/privacy implications are reviewed.
- Test approach and evidence are known.
- External dependencies and access are available or explicitly mocked.
- Estimate assumptions and confidence are recorded.

A task is complete only when acceptance evidence is linked and reviewed. Code merged without tests, security review or required operational handoff does not satisfy completion.

## 7. Disposition

WP-04 Batch 03 documentation is complete. The WBS is ready for engineering review and later estimation, but it is not an approved schedule or commitment. No implementation, CI workflow, task assignment, estimate, target date or Stable release approval is implied.
