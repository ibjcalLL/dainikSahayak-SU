# WP-04 Batch 07 — POC Architecture Decision Checklist

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 07
- Version: 0.1
- Status: Draft decision checklist; all decisions pending authorised review
- Review input: Technical POC Architecture Review and Cross-Batch Reconciliation

## 1. How to use

The decision authority records each item as **Approve**, **Approve with condition**, **Defer** or **Reject**, with rationale, owner and evidence. Blank items remain undecided. This checklist is not itself an execution authorisation.

## 2. Scope decisions

| ID | Decision required | Recommended option for review | Decision | Owner / evidence |
|---|---|---|---|---|
| D-01 | Core POC scope | One synthetic task workflow across web/Android, backend, offline sync and conflict handling | Pending | Product authority |
| D-02 | Service catalogue scope | Local demo navigation fixture only; no production catalogue API proof claim | Pending | Product/architecture |
| D-03 | File/camera capability spike | Separate optional spike with synthetic files and independent gate | Pending | Android/security |
| D-04 | Microphone/speech spike | Separate optional spike; opt-in only, no always-on listening | Pending | Android/privacy/UX |
| D-05 | AI Mitra tool scope | Read-only by default; one reversible write tool only after security gate | Pending | AI/security |
| D-06 | Production scope | Explicitly excluded from POC | Pending | Product authority |

## 3. Domain and contract decisions

| ID | Decision required | Recommended option for review | Decision | Owner / evidence |
|---|---|---|---|---|
| D-07 | Task lifecycle | Open, completed, archived; archive is reversible status, no hard delete in core POC | Pending | Product/domain |
| D-08 | Tombstone and retention | No hard delete; define retention and test reset separately before implementation | Pending | Data/security |
| D-09 | Conflict policy | Explicit choose-local or choose-server at record level; no automatic field merge | Pending | Architecture/product |
| D-10 | Stale resolution | Require current server version; stale choice returns conflict and requires fresh review | Pending | Backend/QA |
| D-11 | Account switch/logout | Strict account-scoped stores; lock/purge policy and test-session revocation specified before client implementation | Pending | Security/client |
| D-12 | API contract | Versioned OpenAPI schemas approved before client/server parallel work | Pending | API owner |
| D-13 | Idempotency | Stable operation IDs, owner-scoped deduplication and documented retention/replay semantics | Pending | Backend/data |
| D-14 | Sync cursor | Define owner/device scope, ordering, pagination and acknowledgement semantics | Pending | Backend/client |

## 4. Security, experience and operational decisions

| ID | Decision required | Recommended option for review | Decision | Owner / evidence |
|---|---|---|---|---|
| D-15 | Identity model | Synthetic test identity adapter only; server-derived owner | Pending | Security/backend |
| D-16 | Local data protection | Document threat assumptions, storage protection and backup exclusions; no unsupported encryption claims | Pending | Security/platform |
| D-17 | Language review | Human reviewer for Bengali, Banglish, Hindi, Hinglish and English test strings | Pending | UX/language |
| D-18 | Accessibility | Agree target screen reader, keyboard and text-scaling method | Pending | Accessibility |
| D-19 | Device/browser matrix | Name exact representative Android devices/OS and browser engines/versions | Pending | Engineering/QA |
| D-20 | Performance budgets | Approve workload, sample size, environment and numeric thresholds before measurement | Pending | Engineering/operations |
| D-21 | Evidence storage | Restricted evidence location, access list and retention/deletion policy | Pending | POC lead/security |
| D-22 | CI baseline | Clean build, required checks and seeded-failure proof | Pending | Engineering/QA |
| D-23 | Stop conditions | Cross-account access, silent data loss/overwrite, secret/data leak, permission bypass or AI tool bypass are hard stops | Pending | Security/architecture |

## 5. Technology evaluation decisions

| ID | Decision required | Required evidence | Decision |
|---|---|---|---|
| D-24 | Web client technology | Build, maintainability, accessibility, localisation and performance evidence plus alternatives | Pending |
| D-25 | Android packaging/native bridge | Target-device capability, permission, storage and lifecycle evidence | Pending |
| D-26 | Backend framework | Contract, authorisation, observability, testability and operational evidence | Pending |
| D-27 | Server database | Transaction, migration, isolation, recovery and performance evidence | Pending |
| D-28 | Android local store | Offline durability, migration, protection and recovery evidence | Pending |
| D-29 | Web local store | Offline durability, browser lifecycle, quota and privacy evidence | Pending |
| D-30 | API and CI toolchain | Contract interoperability, reproducibility and failure behaviour | Pending |

No candidate receives approval from this checklist alone. ADR-008 remains Proposed until the POC evidence dossier is reviewed.

## 6. Roles and authorisation

Before execution, record:
- Product decision authority:
- POC accountable lead:
- Engineering lead:
- API/backend owner:
- Android/client owner:
- Web/client owner:
- QA lead:
- Security/privacy reviewer:
- UX/accessibility reviewer:
- Language reviewers:
- Architecture decision authority:
- Evidence custodian:

A person may cover more than one role only if the decision authority permits it and review independence is preserved for critical security decisions.

## 7. Required sign-off record

For each decision:
- Decision ID:
- Decision outcome:
- Rationale and alternatives:
- Conditions and exclusions:
- Accountable owner:
- Evidence reviewed:
- Reviewer name/role:
- Date:
- Revisit trigger/date:

## 8. Gate to execution

Execution authorisation may be considered only when:
- D-01 through D-23 have recorded decisions or explicit deferrals that do not undermine safety.
- Named owners and reviewers are assigned.
- Target matrix and performance methodology are approved.
- Synthetic data, environment isolation, reset and evidence controls are approved.
- API/sync semantics needed for implementation are frozen.
- Time-box, scope, stop conditions and rollback are recorded.

Technology decisions D-24 through D-30 may remain open only if the authority explicitly authorises a bounded comparative experiment and records which alternatives are being tested. Such an experiment must not be misrepresented as stack approval.

## 9. Current status

All D-01 through D-30 are Pending. No named approvers, execution authorisation, technology approval or POC pass is recorded.
