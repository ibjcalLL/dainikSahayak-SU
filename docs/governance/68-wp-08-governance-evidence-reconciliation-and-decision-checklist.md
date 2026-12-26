# WP-08 — Governance Evidence Reconciliation and Implementation Decision Checklist

- Project: Dainik Sahayak | Daily Helper — Supreme Ultra
- Work package: WP-08 — Implementation readiness and delivery transition
- Revision: 01
- Date: 2026-12-26
- Status: Reconciliation baseline prepared; decisions and evidence remain pending

## 1. Purpose

Convert the live WP-07 remediation register and WP-08 repository audit into an actionable, staged decision checklist. This document separates:
- documentation work that can proceed under the user's standing direction;
- technical choices that can be prepared and recommended by the engineering workstream;
- decisions and approvals that require an authorised product owner, domain specialist, security/privacy reviewer or other accountable human authority.

It does not close findings, approve the Stable Release scope, authorise the POC, approve a technology stack or claim implementation readiness.

## 2. Live baseline reconciled

The live consolidated register contains 81 distinct WP07-R001–R081 findings; all 81 are currently marked Open. The severity distribution in the register is 26 Critical, 44 High and 11 Medium. This is a finding inventory, not a count of 81 independent release blockers: applicability, evidence, accountable owner and closure criteria must be evaluated finding by finding.

The module tracker contains 54 provisional R3 — High entries. All 54 have first-pass semantic review evidence across Waves A–K. First-pass review does not equal independent specialist approval. WP07-R005 remains Open and concerns complete, evidenced acceptance of the 102 × 38 module/capability classifications.

The repository readiness audit (WP-08 Audit 01) found 102 module specification files, but no application source roots, Gradle wrapper/build files, Capacitor configuration or GitHub Actions workflow in the audited tree. No APK build evidence exists.

## 3. Evidence reconciliation checklist

| ID | Required reconciliation | Evidence required | Current disposition |
|---|---|---|---|
| E-01 | Preserve the 102-module specification inventory | Recursive tree inventory and canonical ID/name comparison | Structural inventory recorded; maintain as baseline |
| E-02 | Preserve 102 × 38 mapping integrity | 102 unique rows; exactly 38 unique IDs per row; no omissions/overlaps | Structural audit previously passed; rerun after any mapping edit |
| E-03 | Reconcile semantic review waves A–K | Each reviewed module linked to its report, spec and mapping row | First-pass R3 High coverage 54/54 |
| E-04 | Reconcile WP07-R001–R081 | Finding owner, affected module/capability, risk, acceptance evidence and disposition | 81 Open; closure evidence not supplied |
| E-05 | Reconcile WP07-R150–R153 | Confirm Wave K decisions in specs, mapping batches and matrix | Recorded Open; independent review pending |
| E-06 | Reconcile WP07-R005 | Complete rationale, ownership, data/API/event, consent, offline and test evidence for all rows | Open; no catalogue-wide approval |
| E-07 | Reconcile critical specialist gates | Named reviewer, scope, decision, evidence reference and date | Pending; no reviewer identities or sign-offs recorded |
| E-08 | Reconcile WP08-R001–R005 | Track each readiness blocker to a verifiable exit condition | Open; WP-08 Audit 01 is baseline evidence |

## 4. Staged decision gates

### Gate A — Documentation and audit continuation

May proceed under the existing delegated instruction:
- maintain module/capability IDs and canonical names;
- run structural checks after edits;
- maintain the remediation register and traceability evidence;
- prepare candidate Stable Release slices and implementation options;
- draft source scaffolding only after the approved/provisionally authorised vertical-slice boundary is clear.

No new product scope or external provider access is implied.

### Gate B — Stable Release product decision

**Mandatory accountable decision.** The candidate matrix and decision pack explicitly approve no module. Before a Stable Release implementation commitment, an authorised product decision must record:
- selected module IDs and excluded/deferred modules;
- user personas and supported languages for the first release;
- required platform capabilities and offline behaviour;
- external provider dependencies and fallback;
- known limitations, support/operations ownership and release acceptance criteria;
- named product decision authority and accountable owners.

The existing 20 candidates are evaluation candidates only. Do not infer a release list from their ranking.

### Gate C — Technical POC authorisation and stack disposition

**Mandatory multi-role authorisation.** ADR-008 remains Proposed; ADR-013 and ADR-014 remain Proposed. Before executing the bounded POC:
- complete the execution authorisation record;
- name product, engineering, QA, security/privacy and architecture authorities;
- select target Android device/OS and at least two browser engines with exact versions;
- freeze synthetic fixture, evidence storage/access/retention and numerical performance thresholds;
- confirm stop conditions and the POC scope exclusions;
- record the approved experiment set and sign-off references.

After execution, record evidence and an authorised ADR-008 disposition. A passing POC is not production security certification or Stable Release approval.

### Gate D — Android vertical-slice foundation

After Gate B and the applicable Gate C decision, engineering can establish a small, buildable vertical slice:
- source layout and dependency lockfiles;
- Android package namespace/application ID and SDK/JDK/Gradle compatibility;
- Capacitor/native packaging decision and configuration;
- minimal app entry point, manifest, resources and debug build command;
- environment/secrets policy;
- one synthetic, non-production workflow;
- local build evidence and reproducible artifact metadata.

Keep all real provider, payment, government, health and production identity integrations excluded unless separately authorised.

### Gate E — GitHub Actions APK workflow

Create the workflow only after Gate D produces a reproducible build. Required workflow evidence:
- pinned/recorded toolchain versions and deterministic dependency resolution;
- clean checkout and Android build command;
- test/lint steps appropriate to the vertical slice;
- artifact upload with version, commit SHA and build variant;
- no signing secrets in source or logs;
- debug artifact clearly distinguished from a signed release APK;
- workflow run URL, logs, artifact existence and checksum verified.

An Actions YAML file alone is not a successful build and does not make an APK release-ready.

## 5. Decision ownership matrix

| Decision or activity | Can be prepared by engineering/documentation workstream? | Required authority |
|---|---|---|
| Structural audits, mapping reconciliation and report updates | Yes | Independent reviewer for acceptance |
| Proposed technical options and comparison | Yes | Architecture authority for approval |
| Stable Release module selection | Prepare evidence only | Product owner / authorised product authority |
| Legal, tax, medical, banking, agriculture and other specialist acceptance | Prepare evidence only | Qualified domain specialist |
| Security/privacy threat model and risk acceptance | Prepare evidence only | Security/privacy authority |
| POC execution | Prepare environment and authorisation template | Product, engineering, QA, security/privacy and architecture sign-off |
| Android source implementation within approved slice | Yes, after scope and technical gates | Engineering owner |
| Debug APK CI workflow | Yes, after reproducible Android build exists | Engineering/CI authority |
| Production signing, provider credentials, payments or public release | No unilateral action | Explicit owner and applicable provider/legal/security approvals |

## 6. Current mandatory open decisions

1. Stable Release scope and named product authority.
2. Named engineering, QA, architecture, security/privacy and domain reviewers.
3. POC execution authorisation and target matrix.
4. Technology stack disposition based on POC evidence.
5. WP07-R005 catalogue-wide mapping acceptance and specialist evidence.
6. Explicit disposition of critical findings before any affected module enters a release.

No response or silence is treated as approval. Until the relevant authority records a decision, the status remains Pending/Open.

## 7. Exit criteria for this checklist

- [ ] All 81 WP07 findings have an assigned owner or documented owner-needed state, evidence requirement and applicability.
- [ ] WP07-R005 has a complete acceptance package and independent disposition.
- [ ] Stable Release scope has an explicit authorised decision.
- [ ] POC authorisation is completed before POC implementation/execution.
- [ ] ADR-008/013/014 have evidence-backed authorised dispositions.
- [ ] Android vertical slice has a reproducible local debug build.
- [ ] GitHub Actions build workflow has a successful run and verified artifact.

**Disposition:** WP-08 governance reconciliation baseline prepared. All Open/Pending states remain unchanged. The next engineering task is to turn the decision gates into a scoped vertical-slice readiness package without inventing product approvals or bypassing required sign-offs.
