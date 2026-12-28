# SR-03 / SR-04 Formal Acceptance Preparation Protocol

- Programme: Dainik Sahayak Supreme Ultra
- Scope: 38 SR-03 shared platform capabilities and 102 SR-04 service modules
- Baseline commit: 71fdc9cb7dba5d2b03e8d4b29842ad88278398e1
- Status: preparation active; no item is accepted by this document

## Purpose
Prepare formal acceptance in parallel with implementation. The 140-item inventory is not a completion claim. Implementation, test execution, integration, specialist review and formal acceptance must be recorded as separate states.

## Required evidence for every item
1. **Identity and scope:** stable ID, exact catalogue name, approved specification revision and in/out-of-scope behaviour.
2. **Acceptance criteria:** observable positive, negative, boundary, failure and recovery outcomes traceable to the specification.
3. **Implementation:** exact source paths and commit/PR references; no inference from filenames, catalogue entries or UI presence.
4. **Tests:** dedicated unit/API/contract/UI/integration tests as applicable, exact command, environment, run URL/artifact, commit SHA, result and timestamp. A test file is not a passing test.
5. **Integration:** verified caller/provider wiring, auth and ownership boundaries, persistence, offline/online behaviour, retries/idempotency and dependency direction where applicable.
6. **Security and privacy:** data classification, consent, least privilege, validation, secret/PII minimisation, retention/deletion/export and abuse-case evidence.
7. **Accessibility and localisation:** keyboard/screen-reader behaviour, responsive/device coverage, supported language/script rendering and low-bandwidth behaviour where applicable.
8. **Domain review:** named accountable reviewer and evidence for legal, financial, health, education, agriculture, government or other specialist constraints where relevant.
9. **Release evidence:** migration/rollback, observability, operational support, release boundary and known limitations.
10. **Decision:** reviewer, decision date, evidence links, unresolved defects and explicit accepted/rejected/blocked status.

## Status vocabulary
- `not_started`: no item-specific acceptance preparation recorded.
- `criteria_drafted`: measurable criteria drafted, approval pending.
- `evidence_incomplete`: some evidence linked; mandatory areas remain missing.
- `ready_for_acceptance`: required evidence assembled; independent review can begin.
- `accepted`: all mandatory criteria pass and required reviewers sign off.
- `rejected`: acceptance run found a blocking failure.
- `blocked`: a named decision, provider, dependency or reviewer prevents evaluation.

Do not infer acceptance from implementation status, merged PRs, source/test pairs, narrow unit tests or inventory counts.

## Item-level ledger requirements
Maintain one row per stable ID (SR-03-01 through SR-03-38 and mod_01 through mod_102) in the machine-readable master matrix. Each row must include criteria reference, implementation status, test status, integration status, security/privacy status, domain-review status, evidence references, blocker, reviewer and formal decision. Unknown values remain pending.

## Parallel operating cadence
At every engineering batch:
- continue five SR-03 and five SR-04 engineering steps;
- refresh evidence only for items affected by the batch;
- identify the next highest-risk acceptance gaps;
- run relevant checks against the exact PR head SHA;
- preserve an auditable evidence trail and do not accept an item until all mandatory criteria pass.

## Initial baseline
The existing consolidated 140-item matrix predates the current main commit. Reconcile all rows against current main, the capability register, module catalogue/specifications, source tree, test tree and actual workflow results. Existing counts are provisional until this reconciliation is completed.

## Acceptance sign-off rule
Formal completion is achieved only at 38/38 accepted SR-03 capabilities and 102/102 accepted SR-04 modules. Report implementation progress and accepted counts separately, and retain rejected/blocked items visibly until resolved.
