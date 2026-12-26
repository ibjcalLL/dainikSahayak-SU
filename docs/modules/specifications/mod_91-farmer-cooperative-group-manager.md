# Farmer Cooperative & Group Manager — Detailed Module Specification

- Module ID: mod_91
- Exact catalogue name: Farmer Cooperative & Group Manager
- Specification version: 0.1
- Status: Draft — WP-05 Batch 12; formal review not started
- Product/domain owner: Unassigned; Engineering owner: Unassigned; Reviewers: Pending
- Risk tier: R3 — High (provisional); Release tier: Open
- Shared capability mapping: Pending module-specific WP-03 reconciliation
- Last updated: 2026-12-26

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

## 10. AI Mitra boundaries
AI Mitra may explain features, help draft meeting agendas/minutes from user-approved notes and summarise permitted records. It must not decide membership, alter ledgers, cast votes, certify accounts or send invitations/notifications without user review and confirmation.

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
Confirm jurisdictional cooperative rules, governance models, member data retention, financial-ledger semantics and whether multiple cooperatives per account are supported. Domain, privacy and security review required. Owner unassigned; capability mapping pending; specification draft only; no implementation, testing or release approval.