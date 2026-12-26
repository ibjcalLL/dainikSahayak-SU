# Farmer Cooperative & Group Manager — Detailed Module Specification

- Module ID: mod_91
- Exact catalogue name: Farmer Cooperative & Group Manager
- Specification version: 0.2
- Status: Draft — first-pass WP-07 R3 High semantic review complete; independent cooperative-governance/security/privacy review pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R3 — High (provisional)
- Release tier: Open
- Shared capability mapping: WP-07 proposed R/O/C/N mapping and first-pass semantic review complete; independent approval pending
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and intended users
Support farmer groups, cooperatives and producer collectives with member registers, meeting records, shared activity plans and transparent contribution or distribution ledgers. Intended users are authorised group administrators, elected office-bearers, members and approved support workers.

## 2. Scope and exclusions
In scope: group creation; invitation and consent; member roles; meeting agendas/minutes; task and activity tracking; member-submitted production or contribution records; transparent statements and exports; dispute/correction workflow.
Out of scope: legal incorporation, statutory audit, credit underwriting, guaranteed procurement, official cooperative filings, autonomous money collection or distribution, and unverified member identity claims.

## 3. Functional requirements
- FR-001 Create a group with name, locality, purpose, governance contact and data-retention notice.
- FR-002 Invite members through a consent-based flow; pending invitations confer no access.
- FR-003 Assign least-privilege roles and record role changes.
- FR-004 Record meetings, attendance, resolutions and action owners with correction history.
- FR-005 Record member-submitted quantities, contributions, costs or distributions with units, period, author and evidence status.
- FR-006 Produce clearly labelled draft statements; distinguish entered, reviewed, disputed and externally verified values.
- FR-007 Support member exit, access revocation, export and retention handling without silently deleting legally required records.

## 4. User journey and states
Create group → configure governance and roles → invite → member accepts → record activities → review/correct → publish internal statement → resolve disputes → archive/export. Membership states: invited, active, suspended, exited. Ledger states: draft, submitted, reviewed, disputed, corrected, closed. A closed period is reopened only by an authorised role with an audit reason.

## 5. Inputs, validation and outputs
Inputs include member contact details, role, meeting data, dates, quantities, units and optional evidence. Validate duplicates, date ranges, unit consistency, required consent and role authority. Outputs include member directory, minutes, task list, period statement and export; every output carries a generated-at timestamp and draft/internal status.

## 6. Data classification and lifecycle
Personal contact details and group financial/contribution records are restricted. Minimise collected identity data; encrypt in transit/at rest; audit reads, exports, role changes and corrections. Define retention by record type and applicable law before approval. Never expose one member's private details to other members by default.

## 7. Roles, permissions and consent
Group owner/admin manages membership; secretary records meetings; treasurer maintains ledgers; members view permitted group records and their own submissions; auditors receive time-limited read-only access only with authority. Sensitive exports require explicit confirmation. No administrator may impersonate a member or silently alter submitted records.

## 8. Offline, sync and recovery
Allow offline draft minutes and activity entries. Queue writes with stable IDs, actor, device and timestamps. Concurrent edits to membership, resolutions or financial records require explicit conflict review; never last-write-wins silently. Show pending sync and stale data.

## 9. Integrations and shared capabilities
Potential dependencies: identity/access, consent, audit, family/group sharing, notifications, export, backup, offline sync and fraud/risk controls. Payment or government integrations are excluded from baseline and require separate provider, legal, security and consent approval.

## 10. Shared platform capability dependencies — WP-07 first-pass review

**Proposed Required (R):** 02, 03, 10, 12, 13, 16, 17, 18, 34, 36, 37

**Proposed Optional (O):** 01, 04, 07, 19, 20, 31, 32

**Proposed Conditional (C):** 08, 09, 27, 33

**Proposed Not applicable (N):** 05, 06, 11, 14, 15, 21, 22, 23, 24, 25, 26, 28, 29, 30, 35, 38

Rationale: group membership, role-scoped sharing, records, search and locality context support the stated cooperative workflow. Local reminders and structured exchange remain conditional on explicit member-approved use. Capability 11 is N because autonomous money collection/distribution and payment processing are expressly excluded. Capability 35 is N because anomaly/audit monitoring does not establish a module-level advanced fraud-detection workflow. Payment and statutory filing adapters remain excluded from baseline. All classifications remain proposals pending cooperative-governance, security and privacy approval.
## 11. UX, accessibility and localisation
Provide Bengali, Banglish, Hindi, Hinglish and English labels; plain-language role explanations; accessible tables and printable summaries; low-bandwidth workflows; clear distinction between personal and group context.

## 12. Risks and controls
Risks: unauthorised access, coercive membership, false accounting, disputes, leader misuse and stale offline records. Controls: consent, least privilege, immutable audit events, correction trail, dispute flags, member export/access rights and independent review of sensitive changes.

## 13. Acceptance criteria
- A member cannot access a group before accepting an invitation.
- Role permissions are enforced server-side and offline.
- Every ledger correction preserves prior value, actor, time and reason.
- Reports distinguish submitted, reviewed, disputed and verified data.
- Conflicts affecting membership or financial records require explicit resolution.
- Exited members lose future access while retention obligations are preserved.

## 14. Open decisions and readiness
Confirm jurisdictional cooperative rules, governance models, member data retention, financial-ledger semantics and whether multiple cooperatives per account are supported. Domain, privacy and security review required. Owner unassigned; proposed capability mapping reviewed at first pass; independent cooperative-governance, security and privacy approval remains pending. Specification draft only; no implementation, testing or release approval.

## 15. Observability, operations and support

### Operational metrics
Track invitation acceptance, membership/role changes, ledger submissions, disputed entries, corrections, export events, sync failures and access denials using privacy-minimised metadata. Do not expose member contribution details in analytics. Audit administrator actions and alert on unusual bulk exports or repeated privilege changes.

### Support and incident handling
Provide a member-reported dispute path, administrator abuse escalation and a documented process to suspend compromised accounts or groups. Preserve evidence and prior ledger versions during investigations; communicate whether a statement is internal, disputed or externally audited.

## 16. Dependencies, risks and open decisions

- Confirm cooperative/producer-group jurisdictional rules, governance templates and member rights.
- Define canonical ownership for member identity, group membership, meeting records and contribution ledgers.
- Map required shared capabilities and API/event contracts; payment, procurement and statutory filing adapters remain separately gated.
- Assign domain, privacy, security and operational owners before implementation.
- Risks include coercion, leader capture, collusion, false entries and offline divergence; retain independent dispute and correction controls.

## 17. Release recommendation and readiness

Proposed release tier: Open; no Stable Release commitment. A limited internal group register and meeting/minutes workflow may be evaluated only after consent, role enforcement, audit, offline conflict handling and privacy review pass. Financial distribution, payments, statutory filings and procurement are excluded until separately authorised and reviewed. Rollout must be feature-flagged with export, suspension and recovery procedures.

Specification completion is not implementation, test passage, specialist approval or release authorisation.
