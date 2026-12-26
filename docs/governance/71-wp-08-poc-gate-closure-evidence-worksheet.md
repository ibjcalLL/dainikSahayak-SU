# WP-08 — POC Gate Closure Evidence Worksheet

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Revision: 01
- Date: 2026-12-26
- Status: Updated with App Owner direction/authorisation; independent gate approvals and evidence remain outstanding
- Governing handoff: `docs/governance/70-wp-08-implementation-entry-gate-disposition-and-bootstrap-handoff.md`
- Authorisation record: `docs/governance/17-poc-execution-authorisation-template.md`

## 1. How to use this worksheet

Use this as the single evidence index when authorised decision-makers close P-01–P-07. Complete only from an actual decision or test record. Enter a document/issue URL, immutable commit or evidence identifier for each claim. A name typed into a field is not approval; record the approver's explicit decision and approval reference.

Allowed gate states: **Open**, **Ready for review**, **Approved**, **Approved with conditions**, **Rejected**, **Deferred**. Only Approved, or Approved with conditions whose conditions are already satisfied, can clear a gate for affected work.

## 2. Gate closure register

| Gate | Minimum evidence required | Evidence reference | Decision authority | Decision/date | State |
|---|---|---|---|---|---|
| P-01 Scope | Versioned scope; synthetic-only data boundary; included/excluded experiments; stop conditions | Owner direction record: docs/governance/74-wp-08-owner-authorization-android12-lightweight-prototype-bootstrap.md; exact representative workflow and stop conditions pending | Product + architecture | Owner direction recorded 2026-12-26; formal scope decision pending | Open |
| P-02 Owners | Named accountable lead, engineering lead, QA lead, security/privacy approver, product approver, architecture authority; role acceptance | TBD | Project authority | TBD | Open |
| P-03 Targets | Exact Android manufacturer/model/OS/API; browser engine/name/version/OS; test runner; network profiles | Redmi 13C 5G; Android 12/API 31+ floor; Chrome, Safari, Firefox, Edge selected; exact builds/versions pending | Engineering + QA | Owner selections recorded 2026-12-26 | Open |
| P-04 Stack | Official compatibility evidence; selected versions; ADR-008/013/014 disposition; reproducible dependency plan | TBD | Architecture + engineering | TBD | Open |
| P-05 Threat review | Data-flow/threat model; test identity isolation; local data/key assumptions; log redaction; secret policy; reset/cleanup; reviewer findings | TBD | Security/privacy | TBD | Open |
| P-06 QA/evidence | Versioned synthetic fixtures; test cases; numeric performance thresholds and protocol; evidence access/retention/deletion; exit criteria | TBD | QA + security/privacy | TBD | Open |
| P-07 Authorisation | Completed authorisation record; all required approver decisions; start/time-box; scope version and starting commit | docs/governance/74-wp-08-owner-authorization-android12-lightweight-prototype-bootstrap.md (owner permission only; multi-role record incomplete) | Required multi-role approvers | Owner authorisation recorded 2026-12-26; full P-07 pending | Open |

## 3. P-01 — scope decision

- Scope document/version: TBD
- Core synthetic task workflow: TBD
- Local demo navigation fixture: TBD
- AI Mitra read-only help: TBD
- AI Mitra reversible write: Excluded unless separately reviewed and approved
- File/camera spike: Excluded by default
- Microphone/speech spike: Excluded by default
- Production identity/data, live providers, payments, government transactions and public release: Excluded
- Approved stop conditions and escalation path: TBD
- Product decision reference/date: TBD
- Architecture decision reference/date: TBD

## 4. P-02 — role assignments

| Required role | Named person/team | Acceptance reference | Date |
|---|---|---|---|
| POC accountable lead | TBD | TBD | TBD |
| Engineering lead | TBD | TBD | TBD |
| QA lead | TBD | TBD |
| Independent security/privacy approver | TBD | TBD | TBD |
| Product approver | TBD | TBD | TBD |
| Architecture decision authority | TBD | TBD | TBD |

A person must not approve their own security-sensitive work as the sole independent reviewer.

## 5. P-03 — exact target inventory

| Target ID | Manufacturer/model or browser/runner | OS/version/build/API | Hardware/browser engine/version | Owner | Evidence |
|---|---|---|---|---|---|
| AND-01 | Redmi 13C 5G | Android 12/API 31+ support floor; installed build pending | RAM/storage variant and chipset/ABI pending | Owner selected; engineering/QA capture pending | TBD |
| AND-02 | TBD | TBD | TBD | TBD | TBD |
| WEB-01 | Google Chrome | Exact host OS/build pending | Chromium; exact browser version pending | Owner selected; engineering/QA capture pending | TBD |
| WEB-02 | Mozilla Firefox | Exact host OS/build pending | Gecko; exact browser version pending | Owner selected; engineering/QA capture pending | TBD |
| WEB-03 | Microsoft Edge | Exact host OS/build pending | Chromium; exact browser version pending | Owner selected; engineering/QA capture pending | TBD |
| WEB-04 | Safari | macOS/iOS target and OS build pending | WebKit; exact Safari version pending | Owner selected; engineering/QA capture pending | TBD |\n| CI-01 | GitHub Actions runner candidate | Runner image/OS pending | Toolchain pending | CI owner pending | TBD |

Do not substitute a generic label such as “latest Android” or “Chrome current” for an exact recorded version.

## 6. P-04 — toolchain decision evidence

| Layer | Candidate(s) compared | Selected version(s) | Official compatibility evidence | Decision reference |
|---|---|---|---|---|
| Web runtime/package manager | TBD | TBD | TBD | TBD |
| Web framework/build | TBD | TBD | TBD | TBD |
| Android packaging/Capacitor | TBD | TBD | TBD | TBD |
| Android Gradle Plugin/Gradle/JDK | TBD | TBD | TBD | TBD |
| Android SDK/build-tools | TBD | TBD | TBD | TBD |
| Backend/runtime | TBD | TBD | TBD | TBD |
| Database/migrations | TBD | TBD | TBD | TBD |
| Android local persistence | TBD | TBD | TBD | TBD |
| Web local persistence | TBD | TBD | TBD | TBD |
| API contract/test tooling | TBD | TBD | TBD | TBD |

No version should be filled from guesswork. Record tested combinations and known exclusions.

## 7. P-05 — security/privacy review

- Data-flow and trust-boundary diagram: TBD
- Synthetic account creation and isolation design: TBD
- Server-side ownership enforcement: TBD
- Local cache/outbox account scoping and logout/switch behaviour: TBD
- Local storage protection assumptions and limitations: TBD
- Secrets and environment configuration: TBD
- Log/diagnostic redaction: TBD
- Test environment isolation and reset guard: TBD
- Evidence access restrictions and retention: TBD
- Threat review findings, severity and disposition: TBD
- Independent reviewer decision/reference/date: TBD

## 8. P-06 — QA and evidence plan

| Evidence area | Method/fixture | Numerical threshold or pass rule | Storage/retention | Approver |
|---|---|---|---|---|
| Functional task lifecycle | TBD | TBD | TBD | TBD |
| Two-account isolation | TBD | Zero cross-account access | TBD | TBD |
| Offline durability | TBD | No loss of locally acknowledged mutation | TBD | TBD |
| Idempotent retry | TBD | One effect per operation ID | TBD | TBD |
| Conflict handling | TBD | No silent overwrite; explicit resolution | TBD | TBD |
| Performance | TBD | Set before measurement | TBD | TBD |
| Language/script rendering | TBD | Human review of five modes | TBD | TBD |
| Accessibility | TBD | Critical blockers resolved | TBD | TBD |
| Build reproducibility | TBD | Clean checkout build succeeds | TBD | TBD |
| Evidence provenance | TBD | Commit, environment and fixture traceable | TBD | TBD |

## 9. P-07 — final authorisation

- POC run ID: TBD
- Approved scope version: TBD
- Repository/branch: `https://github.com/ibjcalLL/dainikSahayak-SU`
- Starting commit SHA: TBD
- Start date/time UTC: TBD
- Time-box/review date: TBD
- Approved experiment list: TBD
- Conditions and expiry: TBD
- Completed authorisation record URL: TBD

| Approver role | Name | Explicit decision | Approval reference/signature | Date |
|---|---|---|---|---|
| Product authority | TBD | Pending | TBD | TBD |
| Engineering authority | TBD | Pending | TBD | TBD |
| Security/privacy authority | TBD | Pending | TBD | TBD |
| Architecture authority | TBD | Pending | TBD | TBD |

## 10. Release of implementation hold

Implementation hold may be released only when:
1. P-01–P-06 are approved and their required conditions are met.
2. P-07 is explicitly authorised by all required approvers.
3. The approved scope version, starting commit and exact targets are recorded.
4. The first implementation issue is created only after the above evidence is linked.

**Current disposition:** The App Owner's permission to proceed with bounded prototype bootstrap is recorded in document 74. P-01 remains open pending exact representative workflow and exclusions; P-02, P-04, P-05 and P-06 remain open; P-03 has selected target families and Android 12/API 31+ floor but exact environment capture is pending; P-07 remains open pending required multi-role decisions, scope version, starting commit and time-box. Do not represent all P-01–P-07 as approved based on owner permission alone.
