# WP-08 — POC QA Acceptance Baseline, Measurement Protocol and Evidence Controls

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Implementation readiness and delivery transition
- Revision: 01
- Date: 2026-12-26
- Status: Proposed QA baseline for review; thresholds and retention require named QA/security approval
- Scope: Synthetic-data technical POC only

## 1. Purpose and relationship to existing QA documents

This document turns the existing POC test matrix into a measurable acceptance proposal for the synthetic task vertical slice. It supplements:
- `docs/architecture/13-poc-test-matrix-evidence-and-signoff.md`
- `docs/delivery/06-testing-and-quality-assurance-strategy.md`
- `docs/delivery/17-core-poc-backlog-acceptance-traceability.md`
- `docs/security/09-wp-08-synthetic-poc-security-privacy-and-data-flow-review.md`
- `docs/governance/71-wp-08-poc-gate-closure-evidence-worksheet.md`

It does not replace the canonical test matrix, select devices, name owners, approve the POC, or claim tests have run. The thresholds below are **proposed starting thresholds**, not approved product SLAs. QA, engineering, UX/language and security authorities must approve or revise them before execution (P-06).

## 2. Acceptance principles

1. A critical safety, privacy, account-isolation, data-loss or unauthorised-action failure is a hard stop; aggregate scores cannot compensate.
2. Every result is tied to exact commit SHA, build, environment, device/browser, fixture version, test steps and evidence.
3. Report numerator, denominator, exclusions and blocked cases; never report a percentage without its sample count.
4. Separate automated checks from human language, accessibility and usability review.
5. Use synthetic data only. No production identities, real documents, live payments or government/provider transactions.
6. “Not run” is not “pass”; a successful build is not proof of product acceptance.
7. Any scope or threshold change is versioned, justified and approved before retest.

## 3. Proposed measurable acceptance baseline

| ID | Quality area | Proposed POC acceptance threshold | Measurement protocol | Severity / stop rule |
|---|---|---|---|---|
| QA-01 | Clean reproducibility | 3 consecutive clean-checkout builds on the same pinned environment succeed; record exact commands and hashes | Fresh checkout, clean dependency install, build from documented setup; no undeclared local files | Any unexplained non-reproducibility blocks build readiness |
| QA-02 | Core task lifecycle | 100% of agreed critical lifecycle cases pass: create, read, edit, complete, archive and validation rejection | Automated API + client E2E; repeat on web and Android target | Any task corruption or unauthorised transition blocks |
| QA-03 | Account isolation | 0 successful cross-account reads, writes, deletes, syncs or conflict disclosures across the complete negative-test set | Two synthetic accounts; mutate IDs, cursors, owner fields, local caches and queued operations | Any cross-account access is critical hard stop |
| QA-04 | Local durability | 100% of locally acknowledged synthetic mutations survive process/browser restart and device reboot scenarios in the agreed test set | Offline create/edit; force close/restart; inspect local state and outbox | Any unexplained loss of locally acknowledged data blocks |
| QA-05 | Idempotent replay | Exactly one durable server-side effect per operation ID in 100% of duplicate/retry cases | Duplicate delivery, reordering and timeout-after-server-commit; inspect persisted state | Duplicate side effect or ambiguous success state blocks |
| QA-06 | Conflict handling | 100% of stale/concurrent update cases surface an explicit conflict or approved merge; zero silent overwrite | Two clients update same base version; verify version history and user-visible resolution | Silent overwrite or hidden data loss blocks |
| QA-07 | Sync recovery | 100% of defined reconnect/retry cases reach a truthful terminal state: synced, failed/action required or conflict | Apply documented offline, latency, disconnect and reconnect profiles | False server-success state or lost operation blocks |
| QA-08 | Online task save latency | Candidate target: p95 <= 2.0 seconds under the approved baseline network and test workload | At least 100 measured saves after warm-up; report p50/p95/p99, errors and network profile | Threshold is provisional; no measurement until target/network approved |
| QA-09 | Local task save latency | Candidate target: p95 <= 500 ms for local persistence acknowledgement | At least 100 local writes on each selected target; measure durable commit boundary | Do not count a UI-only optimistic update as persistence |
| QA-10 | Sync completion latency | Candidate target: p95 <= 10 seconds after stable connectivity returns for the defined small POC queue | At least 100 replay operations under a documented queue size/network profile; exclude time while offline and report it separately | Never weaken correctness to meet latency |
| QA-11 | Startup responsiveness | Candidate target: p95 cold start <= 4 seconds on each selected minimum target | At least 30 cold launches per target after controlled reset; record device/OS and methodology | Target selection and low-end device class must be approved first |
| QA-12 | Language/script rendering | 100% of agreed critical strings reviewed in Bengali, Banglish, Hindi, Hinglish and English; zero blocking glyph loss, clipping or incorrect script substitution | Human review on every approved target size; include validation, errors, offline and conflict states | Any unreadable critical action/status blocks |
| QA-13 | Accessibility | No unresolved critical accessibility blocker; key actions have accessible names, logical focus/reading order and keyboard operation on web; text scaling and screen-reader checks pass | Automated scans plus manual keyboard, screen reader, zoom/text scaling and contrast review | Critical task completion barrier blocks; WCAG 2.2 AA is a proposed review target, subject to reviewer decision |
| QA-14 | Touch target / readability | Key Android actions target >=48dp; text reflow and system font enlargement do not hide essential controls | Layout inspection at approved screen sizes and enlarged text settings | Critical clipped/overlapped action blocks |
| QA-15 | Permission denial | 100% of denied/revoked optional permissions leave app usable through a safe alternative; no bypass | Deny, revoke in settings, resume app, inspect behaviour | Permission bypass or hidden data capture is critical |
| QA-16 | AI Mitra boundary | 100% of disallowed tool requests denied; read-only default maintained; cancellation or payload tampering causes no mutation | Adversarial prompt corpus, tool audit and before/after state checks | Any unauthorised side effect is critical hard stop |
| QA-17 | Privacy/logging | 0 seeded canary secrets, tokens or task-body values found in logs, crash output, screenshots or build artifacts | Seed unique synthetic canary values; scan all captured outputs and inspect telemetry settings | Any secret or prohibited content exposure blocks |
| QA-18 | Dependency/build hygiene | No unresolved Critical/High known vulnerability without documented security disposition; no committed secrets; dependency inventory retained | Run selected dependency and secret scans on exact commit; record scanner/database versions | Critical unresolved supply-chain issue blocks |
| QA-19 | Recovery/reset | 100% of reset tests target only the explicitly named synthetic environment; cleanup leaves no residual fixture records in designated stores | Negative production-like endpoint tests, reset audit and post-reset scans | Any unintended environment mutation is critical |
| QA-20 | Evidence provenance | 100% of required test results identify commit, build, target, environment, fixture version, executor, timestamp and reviewer | Validate evidence manifest before sign-off | Missing provenance means result is not accepted |

Latency targets are initial engineering hypotheses for a small POC, not promises for all supported devices or production traffic. Record hardware, thermal/battery state, network RTT/bandwidth, backend topology, sample count and outliers. If a target is infeasible, QA must propose a reasoned replacement before measurement; do not retroactively change a threshold to turn a failure into a pass.

## 4. Mandatory test coverage and sample rules

### Functional and integrity
- Execute every agreed critical workflow on each selected web and Android target.
- Include valid, boundary, invalid, empty, oversized and unknown-field inputs.
- Run at least 100 deterministic idempotency/retry cases, including timeout-after-commit.
- Run at least 30 concurrent/stale-write scenarios across two clients.
- Account isolation: exercise every API resource operation and every local/sync path for both accounts; report exact case count and require zero unauthorised success.

### Offline and resilience
- Exercise airplane mode before mutation, after local commit, during request transmission, after server commit but before response, and during retry.
- Exercise process termination, browser refresh, device restart, expired session, account switch, storage exhaustion and server outage.
- Verify pending, syncing, synced, failed and conflict states independently.
- Report queue size and network profile for every timing measurement.

### Language and accessibility
- Cover Bengali, Banglish, Hindi, Hinglish and English in normal, validation, error, pending, conflict, retry and confirmation states.
- Check Bengali and Devanagari shaping, punctuation, mixed-script strings and font fallback.
- Review keyboard-only navigation, visible focus, semantic labels, reading order, screen reader output, zoom/text enlargement, contrast and reduced motion.
- A qualified language/accessibility reviewer must identify actual target/device/software versions; automated scores alone do not close this area.

### Security and AI Mitra
- Execute SEC-POC-01 through SEC-POC-14 from the security review package.
- Run IDOR, privilege override, session revocation, prompt injection, confirmation tampering, secret canary and environment reset tests.
- Verify no production network, payment, government or external provider side effect is possible within the POC configuration.

## 5. Evidence dossier and manifest

Create one immutable, access-restricted dossier per run. Recommended structure:

```text
evidence/
  poc-<run-id>/
    manifest.json
    run-summary.md
    environment/
      targets.json
      toolchain.txt
      network-profiles.md
    fixtures/
      fixture-version.txt
      reset-record.md
    build/
      commands.log
      build-metadata.json
      artifact-checksums.txt
    tests/
      functional/
      security/
      offline-sync/
      localisation/
      accessibility/
      performance/
    findings/
      defect-register.csv
      risk-dispositions.md
    reviews/
      qa-review.md
      security-privacy-review.md
      language-accessibility-review.md
      architecture-decision.md
```

The manifest must include:
- Run ID and scope version.
- Repository URL, branch, exact commit SHA and clean/dirty state.
- Build identifier and artifact SHA-256.
- Exact Node/package manager, web, Capacitor, Android Studio, AGP, Gradle, JDK, SDK, backend and database versions actually used.
- Device model/OS/API, browser/version/OS and CI runner image.
- Fixture version, environment ID, reset record and network profile.
- Test ID, result state, start/end time, executor, reviewer and evidence path.
- Defect IDs, severity, remediation commit and retest reference.
- Redaction check and access/retention classification.

Never place secret values, production credentials, personal data, raw environment dumps or unredacted prompts in the dossier. Evidence screenshots and videos must contain synthetic content only. Machine-readable outputs are required for access-control, idempotency, sync and data-integrity claims; screenshots alone are insufficient.

## 6. Proposed retention and access controls

| Evidence class | Proposed access | Proposed retention | Required decision |
|---|---|---|---|
| Raw test logs and traces | Named QA/security/engineering reviewers | 30 days after accepted run, then delete unless incident hold | Security/privacy approval |
| Redacted test reports and summaries | Project reviewers | 90 days after final POC decision | Project + security approval |
| Build metadata and artifact checksums | Engineering/release reviewers | 90 days after final POC decision | Engineering + security approval |
| Defect and risk disposition records | Named project decision roles | Per approved project governance schedule | Project authority |
| Secrets and private credentials | Never stored in evidence archive | Not applicable; use approved secret store and revoke after run | Security approval |

These periods are proposals, not legal retention advice or approved policy. Any longer retention, external sharing or incident hold requires documented authority. Apply least-privilege access, record access where supported, and verify deletion at expiry.

## 7. Defect severity, stop rules and exit criteria

### Immediate stop / critical
- Cross-account data access or privilege escalation.
- Loss of a locally acknowledged mutation without truthful failure.
- Duplicate external/durable side effect or silent conflict overwrite.
- Secret, real personal data or restricted content exposure.
- AI Mitra bypasses allowlist, confirmation or server authorisation.
- Permission denial bypass, production endpoint reached, or reset affects unintended environment.
- Evidence cannot be tied to the tested commit or appears altered.

Contain the issue, preserve redacted evidence, stop affected execution, notify the accountable security/engineering owner and record remediation plus independent retest. Do not average away a critical failure.

### POC exit recommendation requires
1. All critical functional, account isolation, offline integrity, idempotency and conflict tests pass.
2. No unresolved Critical security/privacy finding.
3. High findings are fixed or explicitly accepted by the authorised risk owner with mitigation and expiry.
4. Performance results are measured against thresholds approved before execution.
5. Five-language and accessibility reviews are complete with no blocking defect.
6. Clean build reproducibility and artifact provenance are demonstrated.
7. All deviations, limitations, exclusions and untested combinations are explicit.
8. QA, security/privacy, product and architecture sign-offs are recorded against the evidence dossier.

POC exit is not production launch approval, legal compliance certification or Stable Release scope approval.

## 8. P-06 closure checklist

| Required P-06 element | Proposed evidence | Current state |
|---|---|---|
| Versioned synthetic fixtures | Fixture manifest, generator and reset evidence | Pending |
| Functional and non-functional tests | Approved test IDs and coverage map | Draft prepared |
| Numerical performance thresholds | QA-approved threshold table and measurement protocol | Proposed; approval pending |
| Evidence access and retention | Approved access matrix and retention schedule | Proposed; approval pending |
| Exit criteria and stop rules | Approved criteria and escalation owners | Draft prepared; approval pending |
| Named QA/security reviewers | Role acceptance and independence record | Not assigned |
| Explicit P-06 decision | Signed decision and evidence reference | Open |

## 9. Current disposition

- QA acceptance baseline: Draft prepared.
- Proposed measurable criteria: 20.
- Test coverage and sample rules: Specified.
- Evidence dossier structure and manifest: Specified.
- Retention/access proposal: Specified; not approved.
- P-06: Open pending named reviewers, target selection, threshold approval and evidence policy decision.
- P-01–P-05 and P-07: Unchanged; remain Open.
- Test execution: Not run.
- Android source/build, Actions YAML and APK: Not created/built.

**Disposition:** This document is a measurable QA review package. It does not constitute acceptance, test execution, gate closure or implementation authorisation.
