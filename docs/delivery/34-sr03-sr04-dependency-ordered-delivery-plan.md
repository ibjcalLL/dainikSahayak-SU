# SR-03 / SR-04 Implementation and Dependency Stabilisation Roadmap

- Programme: Dainik Sahayak Supreme Ultra
- Baseline main commit: `0a6d452356b4212ce132c5e65e17c1447a57d162`
- Delivery owner: Dr. Patitpaban Pal (as assigned)
- Status: evidence-backed planning baseline; implementation and acceptance remain open
- Machine-readable ledger: [`33-sr03-sr04-implementation-dependency-roadmap.json`](33-sr03-sr04-implementation-dependency-roadmap.json)

## Outcome targets

| Track | Required | Accepted at baseline | Remaining |
|---|---:|---:|---:|
| SR-03 shared capabilities | 38 | 0 | 38 |
| SR-04 service modules | 102 | 0 | 102 |
| Total | 140 | 0 | 140 |

A source path, test path, test file, dashboard, PR or mapping row is evidence to investigate—not proof of implementation, integration, execution or acceptance.

## Evidence baseline

- SR-03: 38 mapping rows exist; 14 currently have both candidate source and test paths; 24 have no mapped source or test paths. These are path-presence counts only; execution and runtime integration remain unverified.
- SR-04: 102 specifications are present; current inventory identifies 31 module API source paths, 31 dedicated API test paths and 16 UI component paths. These are partial evidence only. No module is formally accepted.
- Dependency audit: 27 candidate cross-module references across 13 modules; 0 verified prerequisite edges and 0 owner-validated edges. The earlier audit inspected sections 10 and 16 only. It does not establish dependency direction.
- The module-to-capability batches cover all 102 × 38 classifications as proposals (R/O/C/N), not approved dependencies.

## 1. Specification → source → test mapping

The JSON ledger contains one row for each of the 38 capabilities and 102 modules, including:
- canonical specification/register path;
- current source and test paths that exist in the baseline tree;
- stale/missing paths separately;
- module-to-capability batch reference;
- candidate dependency references and explicit unverified status;
- owner, implementation, integration and formal-acceptance states.

For SR-03, the canonical register is `docs/platform/01-shared-platform-capability-register.md`; detailed capability-specific contracts and measurable criteria must still be authored/approved. Existing candidate source/test paths come from `docs/delivery/stable-release-capability-evidence-matrix.json`.

For SR-04, each module points to its `docs/modules/specifications/mod_XX-*.md` specification and the applicable `docs/platform/07–17-module-to-capability-traceability-batch-*.md` proposal. Source/test paths are drawn from `docs/delivery/stable-release-module-acceptance-matrix.json` and retained only when present in the baseline tree.

## 2. Dependency stabilisation gates

1. **D0 — Canonical contract:** approve purpose, in/out of scope, user journeys, positive/negative/boundary/failure/recovery criteria, data classification, risk tier, accountable owner and required specialist reviewers for all 140 items.
2. **D1 — Shared platform foundations:** versioned identity/authentication/authorisation, consent, audit, API/error conventions, encrypted storage, privacy lifecycle, offline queue/idempotency, observability and backup/recovery contracts. Require contract, security, recovery and isolation tests.
3. **D2 — Edge validation:** inspect all relevant sections of all 102 module specifications, not just sections 10 and 16. Review each of the 27 candidates in context; classify it as hard prerequisite, optional handoff, shared-data contract or not a dependency. Approve direction and owner. Publish a DAG only after cycle detection and explicit cycle resolution. The current 27 references are not edges.
4. **D3 — Capability contracts:** approve each SR-03 API/event schema, ownership boundary, permissions, persistence, offline class, failure semantics, provider gate, consumer contract and measurable test set.
5. **D4 — Module implementation:** implement each SR-04 workflow against approved contracts. Verify actual caller/provider wiring, data ownership, persistence, retries/idempotency and offline/online behaviour. Prohibit cross-module database writes.
6. **D5 — Formal acceptance:** independent review against exact commit SHA with unit, negative, boundary, regression, contract, integration, E2E, security/privacy, accessibility/localisation, performance, operational and domain evidence as applicable.

## 3. Dependency-ordered delivery backlog

### SR-03 capability waves

| Wave | Capability IDs | Delivery focus |
|---|---|---|
| 0 | 02, 03, 10, 16, 17, 18, 34, 36, 37 | Trust, identity/access controls, locale/accessibility, offline/data lifecycle, modular contracts, backup and observability |
| 1 | 05, 06, 07, 08, 09, 12, 13, 15, 19, 31, 32, 33 | Reusable local document, speech, sharing, reminders, discovery, search, plugin, dashboard, support and data-transfer services |
| 2 | 01, 04, 14, 20, 21, 29, 30 | Voice/AI, workflow orchestration, automation, autofill and recommendations; only through scoped, validated tools and confirmation |
| 3 | 11, 22, 23, 24, 25, 26, 27, 28, 35, 38 | Payments, authenticity, eSign, government/DigiLocker, remote delivery, emergency, fraud and admin; gated by provider/legal/security approval |

The JSON ledger has all 38 named capability rows and current candidate source/test paths. The wave sequence is a proposed engineering order, not an acceptance assertion.

### SR-04 module waves

The 102 modules are assigned to 12 provisional delivery groups following the existing architecture grouping: mod_01–09, 10–17, 18–26, 27–36, 37–45, 46–54, 55–61, 62–69, 70–76, 77–86, 87–96 and 97–102. Each group has an entry gate in the JSON ledger.

These are delivery cohorts, **not a proven topological order**. Before freezing the exact module sequence, D2 must validate all candidate edges and identify shared capability prerequisites. High-risk financial, identity, legal, health, government, payment and marketplace workflows remain blocked until their domain/provider/security approvals pass.

## 4. Per-item completion definition

A capability or module moves to accepted only when all applicable conditions pass:

- approved specification and measurable acceptance criteria;
- implementation paths and exact commit SHA;
- tests executed (not merely present), with command, environment, run URL and results;
- integration tests proving actual callers, providers, permissions and data ownership;
- negative, boundary, failure/retry, idempotency and regression coverage;
- security, privacy, consent, retention/deletion/export and abuse-case review;
- accessibility, localisation, low-bandwidth and device coverage;
- domain/specialist sign-off where relevant;
- operational readiness, observability, migration/rollback and support evidence;
- independent acceptance decision with reviewer, timestamp, evidence and unresolved defects.

## 5. Cadence and controls

- Continue implementation in batches of five SR-03 and five SR-04 items.
- Refresh only affected ledger rows after each batch, but keep acceptance preparation running in parallel.
- Prioritise D0/D1 and D2 blockers before dependent feature work.
- Keep implementation, integration, test execution, dependency readiness and formal acceptance as separate states.
- Never count a PR, merge, dashboard, mapping or test artifact as product completion.
- Keep external provider integrations disabled until eligibility, contract, authorisation, consent, sandbox and security gates are evidenced.

## 6. Immediate next execution sequence

1. Reconcile exact specs and criteria for SR-03-01–38 and SR-04 mod_01–mod_102.
2. Validate and classify the 27 candidate dependency references; inspect unreviewed specification sections.
3. Approve the foundation contracts in SR-03 Wave 0 and establish cross-cutting test fixtures.
4. Implement SR-03 Wave 0 capabilities with contract and integration tests.
5. Start SR-04 cohorts only when their shared contracts and owner-reviewed dependency gates are ready.
6. Run independent acceptance continuously; report accepted counts separately from implementation counts.

**Baseline decision:** 0/38 SR-03 and 0/102 SR-04 formally accepted. This roadmap creates a traceable path; it does not claim that the 140 deliverables are already implemented.
