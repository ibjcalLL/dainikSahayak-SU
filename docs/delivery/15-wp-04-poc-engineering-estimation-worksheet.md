# WP-04 Batch 08 — POC Engineering Estimation and Ownership Worksheet

- Project: Dainik Sahayak Supreme Ultra
- Work package: WP-04 Batch 08
- Version: 0.1
- Status: Estimation template; no estimates, owners or schedule assigned
- Source backlog: docs/delivery/13-first-vertical-slice-issue-and-pr-breakdown.md

## 1. Purpose

Prepare an estimation and ownership structure for the core POC without inventing team capacity, delivery dates or person assignments. Estimates must be completed by the accountable engineering team after scope and technology experiment are authorised.

## 2. Estimation rules

- Estimate work only after acceptance criteria and dependencies are understood.
- Record effort separately from elapsed duration.
- Include implementation, review, tests, documentation, security work and integration.
- Use a range (best / likely / worst) with confidence and assumptions.
- Do not sum person-days into calendar dates without actual capacity and dependency planning.
- Add contingency for native-device, offline-sync and security unknowns.
- Split tasks that cannot be reviewed or tested independently.
- No estimate is a commitment until accepted by the assigned owner.

## 3. Work package worksheet

| Work package | Scope | Primary role | Dependencies | Estimate (low/likely/high) | Confidence | Owner | Status |
|---|---|---|---|---|---|---|---|
| WP-A POC repo/toolchain | Minimal monorepo, pinned versions, setup/reset | Engineering lead | Approved experiment | TBD | TBD | Unassigned | Not estimated |
| WP-B Contract and fixtures | OpenAPI, task/sync schemas, deterministic synthetic fixtures | API + QA | Scope and contract review | TBD | TBD | Unassigned | Not estimated |
| WP-C Test identity/isolation | Synthetic sessions, owner derivation, negative tests | Backend + security | WP-B | TBD | TBD | Unassigned | Not estimated |
| WP-D Server task service | Persistence, transitions, migrations, idempotency | Backend/data | WP-B, WP-C | TBD | TBD | Unassigned | Not estimated |
| WP-E Shared client shell | Web/Android shell, test banner, locale/navigation | Client engineering | WP-A | TBD | TBD | Unassigned | Not estimated |
| WP-F Task UI | List/detail/editor and online workflow | Client engineering | WP-B, WP-D, WP-E | TBD | TBD | Unassigned | Not estimated |
| WP-G Local persistence | SQLite/IndexedDB evaluation, account-scoped cache/outbox | Client + security | WP-B, WP-E, WP-F | TBD | TBD | Unassigned | Not estimated |
| WP-H Sync/conflict | Retry, dedupe, cursor, explicit resolution | Backend + client + QA | WP-D, WP-G | TBD | TBD | Unassigned | Not estimated |
| WP-I AI Mitra read-only | Context-safe help/read-only task summary, if approved | AI + security | WP-C, WP-D, WP-F | TBD | TBD | Unassigned | Not estimated |
| WP-J Quality/evidence | Security, accessibility, localisation, performance, CI, recovery dossier | QA + specialists | WP-A through WP-I | TBD | TBD | Unassigned | Not estimated |

Optional file/camera and microphone/speech spikes must be separately estimated and authorised; they are not included in this core worksheet.

## 4. Role coverage matrix

| Role | Required contribution | Named person |
|---|---|---|
| Product authority | Scope, user wording, lifecycle and conflict decisions | Unassigned |
| Architecture authority | Contract boundaries, technology decision and gates | Unassigned |
| POC lead | Coordination, evidence and time-box | Unassigned |
| Backend/API owner | Identity, task API, transactions, sync semantics | Unassigned |
| Data owner | Schema, migrations, retention, recovery | Unassigned |
| Web owner | Browser client and IndexedDB evaluation | Unassigned |
| Android owner | Android shell, SQLite and native lifecycle | Unassigned |
| QA lead | Test strategy, fixtures, automation and evidence | Unassigned |
| Security/privacy reviewer | Threat review, account isolation, data handling | Unassigned |
| Accessibility reviewer | Keyboard, screen reader, scaling | Unassigned |
| Language reviewers | Bengali, Banglish, Hindi, Hinglish, English | Unassigned |
| Operations/CI owner | Environments, pipelines, benchmark reproducibility | Unassigned |

Critical security review must be sufficiently independent from the author of the affected change.

## 5. Capacity and schedule template

| Field | Entry |
|---|---|
| Available contributors by role | TBD |
| Weekly capacity per role | TBD |
| Planned start window | TBD |
| Planned review checkpoints | TBD |
| Time-box | TBD |
| Dependencies outside project team | TBD |
| Leave/availability constraints | TBD |
| Contingency reserve | TBD |
| Decision review date | TBD |

## 6. Estimation review checklist

- [ ] POC scope and exclusions approved.
- [ ] Technology choices approved or comparative experiment explicitly authorised.
- [ ] Contract and acceptance criteria baselined.
- [ ] Work owners named.
- [ ] Security and specialist reviews included.
- [ ] Estimates include tests, documentation and evidence.
- [ ] Dependencies and critical path reviewed.
- [ ] Capacity and contingency recorded.
- [ ] Dates approved by accountable delivery owner.

## 7. Current status

No person is assigned, no estimate is supplied, no capacity or dates are assumed. This worksheet is ready for completion by the eventual delivery team after authorisation.
