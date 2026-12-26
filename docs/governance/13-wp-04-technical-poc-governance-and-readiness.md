# WP-04 Batch 04 — Technical POC Governance and Execution Readiness

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 04
- Version: 0.1
- Status: Draft; approval and execution ownership pending
- Primary plan: `docs/architecture/11-stable-release-technical-proof-of-concept-plan.md`

## 1. Purpose

This governance note establishes how the proposed technical stack will be tested before ADR-008 is approved. It defines scope boundaries, evidence expectations, decision authority requirements and the handoff from architecture planning to an executable engineering experiment.

## 2. Candidate baseline — not a commitment

| Layer | Candidate | Decision status |
|---|---|---|
| Web | React + TypeScript + Vite | Proposed |
| Android | Capacitor plus native adapters | Proposed |
| Backend | Python + FastAPI | Proposed |
| Server data | PostgreSQL | Proposed |
| Android local data | SQLite | Proposed |
| Web local data | IndexedDB | Proposed |
| API | OpenAPI / REST JSON | Proposed |
| CI | GitHub Actions | Proposed |
| Tests | Vitest, Playwright, Pytest and Android tests | Proposed |

The POC may recommend alternatives. Do not treat prior documentation, familiarity or the apparent popularity of a technology as proof of suitability.

## 3. Required governance before execution

| Requirement | Owner role (unassigned) | Evidence |
|---|---|---|
| Approve POC scope and exclusions | Product decision authority | Signed scope record |
| Approve target devices, OS and browsers | Engineering lead + product | Test matrix |
| Approve synthetic data and threat boundaries | Security/privacy lead | POC data and threat plan |
| Approve accessibility and language review method | UX/accessibility + language reviewers | Review checklist |
| Approve benchmark thresholds | Engineering + operations | Baseline measurement protocol |
| Assign implementation and test owners | Engineering lead | Named responsibility matrix |
| Approve decision scoring and critical gates | Architecture authority | Review record |

No individual or team is assigned in this planning document.

## 4. POC sequencing

1. **Design and baseline:** confirm scope, test environments, thresholds, roles and evidence storage.
2. **Build reproducibility:** repository setup, package/build checks and API contract skeleton.
3. **Cross-client shell:** web and Android shell, locale selection and service discovery.
4. **Identity and data isolation:** synthetic identity adapter and negative access tests.
5. **Local workflow:** task create/edit with SQLite and IndexedDB persistence.
6. **Offline synchronisation:** durable queue, idempotency, conflict detection and explicit resolution.
7. **Safety spikes:** permission handling, file/camera path and constrained AI Mitra tool.
8. **Quality and operations:** accessibility, language, security, performance, CI and recovery checks.
9. **Evidence review:** score results, record exceptions and update ADR-008.

Parallel work is acceptable only after shared contracts and ownership are agreed. The sync protocol, identity boundaries and test data must not diverge between client prototypes.

## 5. Non-negotiable stop conditions

Stop the relevant experiment and record a blocker if:
- Cross-account data access is demonstrated.
- Acknowledged local data is silently lost.
- Concurrent changes are silently overwritten.
- Sensitive test data or secrets leak into source control, logs or public artifacts.
- AI Mitra can invoke an unapproved tool or execute a denied/cancelled action.
- Permission denial is bypassed.
- A provider call is represented as successful without confirmed provider outcome.

These are not scoreable trade-offs. Remediate and retest before proceeding to a technology decision.

## 6. Evidence and review discipline

- Store raw reports, run logs, environment details and commit references.
- Distinguish not tested, blocked, failed, passed and passed with accepted limitation.
- Do not replace missing evidence with subjective confidence.
- Every exception needs an owner, mitigation, due/review date and approving authority.
- Use synthetic fixtures only; destroy or reset POC data after the experiment under a documented procedure.
- Record independent reviewer comments and unresolved disagreements.

## 7. ADR-008 decision outcomes

After Gate E, the architecture authority should record one of:
- **Approved:** evidence supports the candidate stack for the defined scope.
- **Approved with conditions:** named limitations, mitigations and follow-up gates are mandatory.
- **Rejected:** evidence shows unacceptable fit; evaluate alternatives.
- **Superseded:** a replacement decision is recorded with rationale.

The ADR must link the evidence dossier, scores, test environment and decision authority. A POC pass is not production security approval, legal approval, launch approval or proof of production-scale performance.

## 8. Current blockers

- No named POC owner or reviewers.
- No confirmed target Android devices, OS versions or browser support matrix.
- No approved numerical performance budgets.
- No approved language reviewer roster.
- No team capacity or execution window.
- Candidate stack remains unvalidated.
- No POC code, CI workflow or benchmark evidence exists.

## 9. Completion status

WP-04 Batch 04 documentation is complete. The POC plan and governance controls are prepared for review. Execution is pending assignment and approval. ADR-008 must remain Proposed until evidence is reviewed and the decision register is updated by an authorised decision-maker.
