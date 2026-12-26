# WP-08 — Implementation Entry-Gate Disposition and Bootstrap Handoff

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Implementation readiness and delivery transition
- Revision: 01
- Date: 2026-12-26
- Status: Handoff prepared; implementation entry remains blocked by mandatory decisions/evidence
- Scope: Synthetic-data technical POC only; separate from Stable Release product-scope approval

## 1. Executive disposition

The documentation needed to describe the bounded technical POC, target compatibility method, Android bootstrap and debug-build acceptance is prepared. The repository evidence and approval records do not demonstrate that the POC execution gates have been satisfied.

**Decision: NOT CLEARED TO START SOURCE IMPLEMENTATION OR POC EXECUTION.**

This is a control decision based on absent approval/evidence, not a rejection of the proposed architecture or a request to repeat already completed documentation. The delegated engineering workstream may continue non-executing preparation. No Stable Release module is selected by this handoff.

## 2. Reconciled entry-gate status

| Gate | Required closure evidence | Current evidence in repository | Disposition |
|---|---|---|---|
| P-01 POC scope | Authorised acceptance of synthetic task demo, boundaries, exclusions and stop conditions | Scope documented in POC package and ADR-014; no completed approval record | Open — approval required |
| P-02 Accountable owners | Named engineering, QA, security/privacy and architecture owners | Role requirements documented; no named accountable owners/sign-offs | Open — assignment required |
| P-03 Test targets | Exact Android device/OS/API and browser/OS/version matrix | Target classes and capture fields documented; actual selections absent | Open — selection required |
| P-04 Stack disposition | Evidence-backed decision for client, Android packaging, backend, database and local stores | ADR-008/013/014 remain Proposed; no executed compatibility evidence | Open — technical decision required |
| P-05 Threat review | Approved POC threat model, synthetic identity isolation, local data/logging/cleanup controls | Requirements described; no completed reviewed threat assessment attached | Open — security/privacy review required |
| P-06 Test evidence plan | Synthetic fixtures, numerical thresholds, test plan, evidence access/retention and cleanup | Test IDs and matrix prepared; thresholds and approved evidence handling absent | Open — QA/security approval required |
| P-07 Execution authorisation | Completed multi-role execution authorisation record | Template exists; no completed authorisation record | Open — multi-role sign-off required |

No gate is inferred as passed from the existence of a draft, checklist, proposed ADR or architecture description.

## 3. What can proceed without additional approval

The delegated documentation/engineering preparation work may:
- maintain the architecture, issue breakdown, test specifications and traceability;
- prepare candidate device/toolchain combinations with official compatibility references;
- prepare synthetic fixtures and test scripts as drafts, without executing against real accounts/data;
- prepare a proposed threat model and privacy/data-flow review for authorised reviewers;
- prepare a draft app ID/namespace proposal for decision, without registering or publishing it;
- prepare exact clean-build and CI commands only after the selected toolchain and generated project establish them.

It may not:
- create or execute the POC source project under the current explicit entry-gate rule;
- claim that ADR-008 is approved or that Capacitor/Gradle versions are validated;
- use real personal data, production credentials or live external providers;
- sign, publish or distribute a production/release APK;
- create a workflow that implies an unbuilt project is buildable.

## 4. Decision-ready closure sequence

1. **Product/architecture:** approve or amend the synthetic task POC scope and explicit exclusions (P-01).
2. **Project authority:** assign accountable named owners and reviewers (P-02).
3. **Engineering/QA:** record actual Android devices and browser/OS/version targets (P-03).
4. **Architecture/engineering:** select and validate a compatible candidate toolchain; update ADR-008/013/014 with evidence and disposition (P-04).
5. **Security/privacy:** review data flows, synthetic identity isolation, local persistence, logs, secrets, threat model and cleanup (P-05).
6. **QA/security:** approve deterministic fixtures, test methods, numeric thresholds, evidence access/retention and exit criteria (P-06).
7. **All required approvers:** complete the execution authorisation record (P-07).

The POC source implementation may start only after all seven gates are recorded as satisfied. If a gate is conditional, its conditions must be explicit, owned and met before the affected work starts.

## 5. Bootstrap handoff once cleared

| Order | Implementation increment | Deliverable | Required check |
|---:|---|---|---|
| 1 | Repository/workspace foundation | Minimal workspace, package manager and lockfiles | Clean-checkout install |
| 2 | Web shell | Minimal accessible POC screen and test banner | Web production build |
| 3 | Capacitor host | Generated Android project, app ID, manifest and resources | Native sync and manifest review |
| 4 | Gradle baseline | Wrapper, checksum policy and compatible build files | Clean local debug APK |
| 5 | API/contracts | Synthetic-only health and task contracts | Schema and API tests |
| 6 | Device smoke | Install, launch, resume and inspect | AND-01/AND-02 evidence |
| 7 | CI workflow | GitHub Actions debug build and test workflow | Verified run, artifact and checksum |

The implementation team must keep this order dependency-aware. Do not create a YAML workflow before the local Android debug build succeeds from a clean checkout.

## 6. YAML creation gate

The first GitHub Actions YAML may be authored when all of the following are true:
- P-01–P-07 are closed for the work being automated;
- the actual Android project and Gradle wrapper exist in the repository;
- exact toolchain versions and lockfiles are committed;
- a documented clean-checkout local debug build succeeds;
- artifact path, application ID, version metadata and checksum procedure are verified;
- workflow permissions, action pinning, artifact retention and secret policy are reviewed.

YAML authored is not equivalent to a successful Actions run. A successful Actions run is not equivalent to a verified downloadable APK. A debug POC APK is not a Stable Release.

## 7. Evidence links

- Technical POC implementation package: `docs/delivery/17-wp-08-technical-poc-vertical-slice-implementation-package.md`
- Device/toolchain compatibility matrix: `docs/delivery/18-wp-08-poc-target-device-and-toolchain-compatibility-matrix.md`
- Android bootstrap/debug checklist: `docs/delivery/19-wp-08-android-project-bootstrap-and-debug-build-checklist.md`
- Governance decision checklist: `docs/governance/68-wp-08-governance-evidence-reconciliation-and-decision-checklist.md`
- POC execution authorisation template: `docs/governance/17-poc-execution-authorisation-template.md`
- Architecture decision register: `docs/architecture/02-architecture-decision-register.md`

## 8. Final status

- Documentation handoff: Prepared.
- POC source implementation: Not started; entry blocked.
- Android project/Gradle wrapper: Not present.
- GitHub Actions YAML: Not present.
- Actions run: None.
- APK: None built or verified.
- Stable Release scope: No module selected by this document.

**Disposition:** This handoff makes the remaining decisions explicit and provides the implementation sequence. It does not substitute for the authorised human decisions or execution sign-offs listed above.
