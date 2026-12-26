# POC Test Matrix, Evidence Dossier and Execution Sign-off

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 06
- Version: 0.1
- Status: Draft governance template; reviewers and thresholds unassigned
- Related documents: Technical POC Plan, Vertical-Slice Blueprint, Test Environment and Synthetic Test-Data Readiness Plan

## 1. Purpose

Provide a controlled test matrix and evidence dossier structure for the first technical POC. This document defines what must be recorded and who must approve it; it contains no test results and does not declare the candidate stack successful.

## 2. Target matrix — to be completed before execution

| Dimension | Required record | Current status |
|---|---|---|
| Android | Device model, Android version, screen size, memory class | Not selected |
| Browser | Browser name/version and operating system | Not selected |
| Desktop | OS/version and supported browser | Not selected |
| Web mobile | Browser/device combination | Not selected |
| Network | Stable, offline, latency/loss, reconnect profiles | Profiles defined conceptually; exact settings open |
| Locale | Bengali, Banglish, Hindi, Hinglish, English test cases | Required; reviewers unassigned |
| Accessibility | Screen reader, keyboard, text scaling, contrast checks | Method and target tools pending |
| Performance | Startup, task save, sync, memory and bundle budgets | Numerical budgets unapproved |
| Backend | Runtime/database versions and deployment topology | Candidate stack only |

Do not invent device coverage or claim support for untested combinations. Record excluded combinations and reasons.

## 3. Test execution matrix

| ID | Area | Core scenario | Evidence required | Criticality |
|---|---|---|---|---|
| T-01 | Reproducibility | Clean checkout setup/build | Commands, versions, logs, commit | High |
| T-02 | Identity | Two test accounts use own tasks | Positive and cross-account denial report | Critical |
| T-03 | API contract | Valid and invalid request/response | OpenAPI validation and contract tests | High |
| T-04 | Persistence | Create/edit survives restart | Before/after state and test output | Critical |
| T-05 | Offline | Offline mutation remains locally durable | Reproduction steps and redacted evidence | Critical |
| T-06 | Idempotency | Duplicate operation/retry | Exactly-once effect evidence | Critical |
| T-07 | Conflict | Concurrent updates and explicit resolution | Version history and convergence report | Critical |
| T-08 | Localisation | Five language modes and script rendering | Screenshots and human review | High |
| T-09 | Accessibility | Keyboard, screen reader, text scaling | Checklist and defects | High |
| T-10 | Permissions | Deny/revoke microphone and file access | Platform test results | High |
| T-11 | AI Mitra | Allowlist, preview, confirm, cancel, denial | Tool audit metadata and negative tests | Critical |
| T-12 | Privacy | Inspect logs, analytics and artifacts | Redaction review | Critical |
| T-13 | Security | IDOR, input validation, secret/dependency scan | Scan outputs and issue disposition | Critical |
| T-14 | Performance | Agreed workloads and constrained network | Reproducible measurements | High |
| T-15 | CI | Required checks pass and seeded defect fails | CI run links and failure proof | High |
| T-16 | Recovery | Reset, restore and account switch | Runbook execution evidence | High |

## 4. Result vocabulary

Use only these result states:
- **Not run:** no execution evidence.
- **Blocked:** could not execute due to a recorded dependency or environment issue.
- **Pass:** all stated acceptance criteria passed with attached evidence.
- **Fail:** one or more criteria failed.
- **Pass with limitation:** criteria passed only within an explicitly bounded limitation approved by the decision authority.
- **Not applicable:** reason and approving reviewer recorded.

A test is not Pass because it was code-reviewed, manually inspected without recorded steps, or expected to work.

## 5. Evidence dossier structure

Create one versioned evidence folder or release artifact per POC run, with:
1. Run summary: run ID, date/time UTC, operator and reviewers.
2. Scope and exact exclusions.
3. Repository URL, branch, commit SHA and working-tree state.
4. Environment inventory and target matrix.
5. Toolchain, dependency lock and build versions.
6. Fixture version and reset record.
7. Test matrix with result, steps, owner and evidence link.
8. Raw test reports and redacted logs.
9. Screenshots/video where useful, containing synthetic data only.
10. Security/privacy findings and severity.
11. Performance measurements and methodology.
12. Language/accessibility review notes.
13. Failures, deviations, limitations and retest links.
14. Risk acceptance records and named approvers.
15. Final scorecard and ADR recommendation.

Do not put secrets, personal data, unredacted prompts or task content in evidence artifacts. Evidence must be attributable to a specific commit and environment.

## 6. Stop conditions and escalation

Immediately stop the affected test and notify the security/engineering owner if:
- One account can access another account's data.
- A locally acknowledged mutation is lost without an explicit failure.
- A concurrent update is silently overwritten.
- A secret or real personal data is exposed.
- AI Mitra bypasses the tool allowlist, confirmation or permission check.
- A denied device permission is bypassed.
- A reset/cleanup action reaches an unintended environment.
- Test evidence is altered or cannot be tied to the tested commit.

Record severity, affected build, reproduction, containment, owner, remediation and retest. Critical failures cannot be averaged away by a high aggregate score.

## 7. Execution sign-off sequence

| Gate | Required approver role | Sign-off evidence | Status |
|---|---|---|---|
| G0 Scope and exclusions | Product authority | Approved POC scope | Pending |
| G1 Environment/data isolation | Security/privacy + engineering | Environment inventory and synthetic-data review | Pending |
| G2 Target and acceptance baseline | Engineering + QA + UX/language | Completed target matrix and thresholds | Pending |
| G3 Build readiness | Engineering lead | Reproducible build and CI baseline | Pending |
| G4 Functional and resilience | QA + engineering | Completed functional/offline test matrix | Pending |
| G5 Security and trust | Security/privacy authority | Critical test results and finding disposition | Pending |
| G6 Experience | UX/accessibility and language reviewers | Review reports and defects | Pending |
| G7 Architecture decision | Architecture decision authority | Evidence dossier and ADR update | Pending |

Sign-offs must identify the person, role, date, evidence reviewed, decision and conditions. A single person may hold multiple roles only if governance permits and conflicts are disclosed.

## 8. Final decision record

At the end of execution, record:
- Overall recommendation: approve candidate / approve with conditions / reject / extend POC.
- Evidence dossier reference and commit.
- Critical-gate results.
- Weighted score and rationale, if used.
- Unresolved risks and explicit owners.
- Conditions, mitigations and retest gates.
- Alternatives considered.
- ADR-008 outcome and approver.

A technical POC decision is limited to the tested architecture scope. It is not production security certification, legal compliance approval, Stable Release scope approval or launch authorisation.

## 9. Current status

All test cases are **Not run**. Target devices/browsers, performance thresholds, owners, reviewers and evidence retention policy remain unassigned. No POC execution, test pass, environment approval or stack decision is claimed.
