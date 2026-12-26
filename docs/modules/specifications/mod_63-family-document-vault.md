# Family Document Vault — Detailed Module Specification

- Module ID: `mod_63`
- Exact catalogue name: Family Document Vault
- Specification version: 0.1
- Status: Draft — pilot specification; formal review not started
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R4 — Critical (provisional)
- Release tier: Open; no Stable Release decision
- Last updated: 2026-12-26
- Canonical catalogue: `docs/modules/01-master-service-module-catalogue.md`
- Governance: `docs/governance/08-module-specification-governance-and-risk-rubric.md`

## 1. Purpose and outcomes

**Domain:** Sensitive family document storage and sharing.

Provide controlled storage, organisation and retrieval of family documents with strong privacy boundaries, explicit sharing grants, secure recovery and user rights.

**Intended users:** Individual owner; adult family members as independent data subjects; guardians/caregivers only within lawful, explicit scope.

**Target outcomes:** users can complete the supported local workflow, understand data provenance and limitations, correct their records, and know when an external or professional process remains outstanding. Product metrics should measure task completion, error recovery and user comprehension—not sensitive content or unnecessary personal profiling.

Assumptions: account identity, consent, permissions, audit, localisation, storage and offline contracts are supplied by shared platform services. No external provider is assumed available merely because a candidate integration is named.

## 2. Scope and exclusions

### In scope
- Upload/capture and organise documents with metadata and expiry reminders.
- Encrypted storage, access logs, export and deletion lifecycle.
- Per-document/per-folder grants with expiry and revocation.
- Optional OCR metadata extraction after user review.

### Explicitly out of scope
- Automatic family-wide access, public links by default or using documents for unrelated AI training.
- Claiming official authenticity solely because a file is stored or OCR-readable.
- Password manager functionality or unsupported digital-signature validation.

### Boundaries with adjacent modules
mod_83 Health Record & Medical Report Vault is a separate health-specific domain and must not automatically inherit family-vault grants. mod_43 expiry reminders may consume selected expiry metadata through an explicit contract. mod_98 editor must work on a copy and not mutate the vault original.

Canonical data ownership stays with this module for its domain entities. Cross-module links are references or explicit exports, not permission to read or mutate another module's records.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
| --- | --- | --- | --- | --- | --- |
| FR-001 | Owner | Add document | Authenticated owner and supported file type | Validate size/type, scan safely, classify and store encrypted object; retain original. | Must |
| FR-002 | Owner | Set classification and metadata | Document saved | Allow category, issuer/date/expiry and sensitivity labels; distinguish user-entered from extracted. | Must |
| FR-003 | Owner | Share document | Recipient identified and consent/authority established | Grant least-privilege view/download scope with expiry; require recipient acceptance where supported. | Must |
| FR-004 | Owner | Revoke share | Active grant exists | Revoke server access and invalidate future downloads/cached access as technically possible; disclose offline copy limitation. | Must |
| FR-005 | Owner | Export/delete document | Re-authentication for sensitive action | Show all copies/backup expiry implications; audit action without retaining document content. | Must |
| FR-006 | User | Extract metadata with OCR | Explicit user request | Present extracted fields as unverified suggestions; user confirms before saving. | Should |

Priority meanings: Must = required for a minimum coherent module; Should = valuable but can follow core; Could = optional and independently gated. Priorities do not imply release inclusion.

## 4. User journeys and workflow state machine

1. User opens the module from Services, dashboard shortcut or a permission-checked AI Mitra handoff.
2. First-use explanation states purpose, exclusions, data use and whether the current action works offline.
3. User enters or selects only necessary data; validation and provenance are visible.
4. User reviews a preview/summary before saving, exporting, sharing or requesting an external action.
5. The module records the local result and displays its true sync/provider state.
6. User can correct, export or delete according to permissions and retention obligations.

**State model:** `New → Editing → Review required → Saved locally → Waiting to sync → Synced`. Where applicable, external actions add `Awaiting user confirmation → Provider pending → Provider confirmed / Provider failed / Unknown`. Cancellation and correction create explicit events or revisions; no local save implies provider success.

**Screen states:** first-use/empty, loading, validation error, permission denied, offline, pending sync, conflict, partial data, provider unavailable, success with evidence, and recoverable failure. The module must not display an unsupported completed state.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
| --- | --- | --- | --- | --- | --- |
| file | Yes | Binary supported formats | Allowlist, size limit, malware scan, safe parser | Highly sensitive | User |
| document_type | Yes | Controlled/custom label | User confirms category | Sensitive | User |
| issuer/date/expiry | No | Text/date | Validate format; provenance tag | Sensitive | User/OCR suggestion |
| access_grant | No | Recipient/scope/expiry | Explicit consent, least privilege | Highly sensitive | Owner/recipient |
| integrity_hash | Yes | Cryptographic digest | Server computed | Security metadata | System |

**Outputs:** on-screen result/record and user-requested export where listed in requirements. Exports include generation time, scope, provenance, relevant assumptions and a clear distinction between user-created and provider-confirmed data.

**Accessibility:** labels must remain visible, errors tied to fields, focus order predictable, large text supported and primary actions keyboard/screen-reader accessible. Avoid colour-only state indicators.

## 6. Data classification, ownership and lifecycle

| Data entity | Subject/owner | Classification | Purpose | Storage | Retention | Rights |
| --- | --- | --- | --- | --- | --- | --- |
| VaultDocument | Document subject/owner | Highly sensitive | Store/retrieve document | Encrypted object storage; encrypted metadata | Per documented retention schedule | Export/delete with backup lifecycle |
| DocumentMetadata | Owner | Sensitive | Search and reminders | Encrypted DB/index with access checks | With document | Correct/export/delete |
| ShareGrant | Grantor/grantee | Highly sensitive | Delegated access | Server-authoritative ACL | Until expiry/revocation | Revoke/audit |
| AccessAudit | Affected account | Sensitive metadata | Security accountability | Protected audit store | Policy-defined | Restricted access |

Apply purpose limitation, data minimisation, user access/correction/export/deletion, retention schedule, backup expiry, processor controls and privacy-safe audit. Sensitive records must not appear in analytics, crash reports, notification previews or AI context by default. Legal retention exceptions require a documented basis and user-facing explanation. Cross-border processing is disabled until separately reviewed.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Owner / data subject | Own records | Own records | Own records | Explicitly selected scope | Own records subject to retention |
| Delegated user | Only granted records | Only if granted | Only if granted | No onward share by default | No |
| Family/organisation member | No access by relationship alone | No | No | No | No |
| Support/admin | No routine content access | No | No | No | Restricted operational metadata; break-glass access only if approved and audited |

Consent must be purpose-specific and revocable. Re-check permission at read and write time, not only when a screen opens. Re-authenticate for high-impact export, deletion, sharing or external actions. For child data, implement separately approved guardian/age safeguards and the child's applicable rights; do not assume a family account is sufficient authority.

## 8. Offline, sync and recovery contract

| Action | Offline class | Local data needed | Queue allowed? | Idempotency | Conflict/retry | User-visible state |
| --- | --- | --- | --- | --- | --- | --- |
| View previously downloaded permitted file | Offline-assisted | Explicitly downloaded encrypted local copy and device unlock | No | Download grant/version | Local cache expiry and revocation limitation disclosed | Available offline until expiry where feasible |
| Upload new file | Offline-assisted | Encrypted staging and upload queue | Yes, upload only; not share/publish | Upload UUID + content hash | Deduplicate exact retry; conflict creates separate version | Waiting to upload |
| Share/revoke | Online-required | Current grant and server session | No | Grant operation UUID | Server authoritative | Online verification required |
| Delete | Online-required for global deletion | Local key and server acknowledgement | No | Deletion request UUID | Server lifecycle authoritative; local tombstone | Deletion requested / confirmed / pending backup expiry |

Local sensitive data is encrypted using platform-appropriate key protection. Pending operations are account-scoped and must not cross account switching. Retry only idempotent local data sync; never automatically retry or submit an external consequential action. Expired sessions, revoked grants, schema changes, storage exhaustion and corrupted local state must produce actionable recovery rather than silent data loss.

## 9. External sources and integrations

Object storage, malware scanning and key management are internal infrastructure dependencies to select and independently assess. No third-party cloud provider is approved by this specification. OCR provider is optional and Proposed / Not verified; no file content is sent to AI/OCR without explicit per-purpose disclosure and consent.

Any future provider must have a named owner, permitted-use and contract review, consent, security assessment, sandbox evidence, rate-limit/cost model, monitoring, incident contact, source freshness and tested fallback. Until then the provider status is **Proposed / Not verified**.

## 10. Shared platform capabilities and dependencies

| Capability ID | Exact capability name | Use / contract |
| --- | --- | --- |
| 10 | Secure local database and backup | Encrypted metadata/cache and recovery. |
| 17 | Data export, deletion and privacy controls | Vault rights and lifecycle. |
| 06 | OCR and document scanning | Optional user-confirmed metadata extraction. |
| 08 | Family profiles and controlled sharing | Explicit grants, not family-wide access. |
| 18 | Modular architecture for future expansion | Vault service and APIs reusable by authorized modules. |
| 36 | Automated Backup & Disaster Recovery | Encrypted backup and tested restoration. |
| 04 | AI-powered question-answering assistant | Only metadata/selected document after explicit consent; off by default. |

Capability names are copied from the approved 38-capability planning register; the exact service/API contract and mapping remain subject to WP-03. Other module dependencies: mod_83 Health Record & Medical Report Vault is a separate health-specific domain and must not automatically inherit family-vault grants. mod_43 expiry reminders may consume selected expiry metadata through an explicit contract. mod_98 editor must work on a copy and not mutate the vault original.

## 11. AI Mitra assistance and tool contract

Default: AI Mitra cannot read vault content. Allowed: explain vault controls and search user-visible metadata within granted scope. Per-document summarisation/OCR requires explicit user selection, clear disclosure of processing destination/retention and confirmation. Prohibited: bulk ingestion, training use, cross-member discovery or sharing. No AI output is an authenticity certification.

Every AI tool call must execute through the module's normal authenticated service/API and permission checks. AI Mitra must not access hidden records, invent a provider result or bypass user review. Log action metadata, not private content. User confirmation must bind to the exact action payload/version and expire if the payload changes.

## 12. UX, accessibility and localisation

- **Android:** one-column workflow, clear save/review actions, back-navigation preserving safe drafts, platform permission prompts only at point of need.
- **Web:** responsive form/detail layout, keyboard-operable controls and explicit account context; no hover-only actions.
- **Bengali:** natural Bengali labels and domain terminology reviewed by a native-language reviewer.
- **Banglish:** conversational guidance may use Banglish; legal/financial/health data fields retain unambiguous structured values and provide a formal-language view.
- **Hindi:** complete interface and help strings with domain terminology review.
- **Hinglish:** conversational guidance supported without altering canonical values or legal/medical terms.
- **English:** complete reference language for requirements and support.
- **Accessibility:** screen reader, keyboard, high contrast, text scaling, voice input/output and low-literacy step-by-step guidance.
- All languages require task-based testing; translated labels alone do not establish functional equivalence.

## 13. Safety, abuse cases and threat controls

| Threat | Impact | Control | Detection/response | Owner |
| --- | --- | --- | --- | --- |
| Account takeover | Disclosure of family documents | Strong auth, session controls, re-auth for share/export, anomaly monitoring | Penetration test and access audit | Security |
| Key loss or compromise | Irrecoverable exposure/loss | Threat-modelled envelope encryption, key rotation/recovery design, independent review | Key lifecycle tests and independent assessment | Security architect |
| Revoked share leaves cached copy | Persistent disclosure | Short-lived access tokens, cache expiry, download warnings and revoke semantics | Revocation tests on multiple devices | Security/privacy |
| Malicious uploaded file | Device/server compromise | File allowlist, sandbox scanning and safe preview | Malware test corpus | Security |

Threat ownership is provisional until named owners are assigned. Complete a module-specific threat model and relevant specialist review before approval or implementation.

## 14. Observability and operations

Collect only privacy-safe operational measures: workflow start/completion counts, validation/error categories, sync success/failure, latency, crash rates and consented feedback. Do not log raw user inputs, full identifiers, health/legal/financial content, document contents, secrets or provider credentials.

Audit access, permission changes, exports, sharing, deletion and consequential actions. Define support escalation, incident response, retention, feature flags and rollback before production. Availability and latency SLOs remain open until architecture and provider dependencies are validated.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data |
| --- | --- | --- | --- |
| AC-001 | Given an unsupported or oversized file, then upload is rejected before processing with a safe explanation. | Security/E2E | Malformed/oversized files |
| AC-002 | Given two adult family accounts, then neither can read the other's documents without an explicit active grant. | Security | Two-owner fixture |
| AC-003 | Given a grant is revoked, then future server reads/downloads are denied and cached-copy limitations are communicated. | Security/E2E | Multi-device grant fixture |
| AC-004 | Given AI Mitra without per-document consent, then document content is not included in assistant context or provider requests. | Privacy integration | Network/request inspection |
| AC-005 | Given deletion request, then primary object, metadata, indexes and backup expiry status are tracked. | Integration | Deletion lifecycle fixture |
| AC-006 | Given restore from backup, then access controls, key availability and audit integrity are verified before access is enabled. | Recovery test | Encrypted backup fixture |

Acceptance criteria are proposed and must be refined by assigned domain, engineering, security/privacy and accessibility reviewers. Add test IDs and CI evidence when implementation exists; no tests are claimed as run by this specification.

## 16. Dependencies, risks and open decisions

- **Shared platform:** listed in section 10; exact mapping and service contracts pending WP-03.
- **Adjacent modules:** mod_83 Health Record & Medical Report Vault is a separate health-specific domain and must not automatically inherit family-vault grants. mod_43 expiry reminders may consume selected expiry metadata through an explicit contract. mod_98 editor must work on a copy and not mutate the vault original.
- **External providers:** none approved by this specification unless explicitly described as a future proposed integration.
- **Reviewers required:** product/domain owner, engineering owner, security/privacy; specialist reviewer appropriate to the domain and R3/R4 tier.
- **Open decisions:** owners; final risk score; retention/legal basis; exact API/data contracts; operational SLOs; release tier; final acceptance-test fixtures.
- **Blockers:** WP-03 capability mapping and assignment of accountable owners; specialist reviews as applicable.
- **Risk acceptance:** none recorded.

## 17. Release recommendation and readiness

**Release recommendation:** Open. This pilot specification does not select Stable Release, Advanced or Supreme Ultra placement. It is not implementation approval.

**Required before specification approval:** assign owners; validate domain assumptions and jurisdiction/provider boundaries; complete privacy/security review; map exact capabilities and data contracts; review UX/localisation; approve testable acceptance criteria; record all decisions and residual risks.

**Rollout/rollback:** use a feature flag and versioned schema/API contract. Roll back module exposure without deleting user records; migrations must be reversible or have a tested forward-recovery path. Operational owner is unassigned.

### Definition of Ready

- [ ] Purpose, users, scope and exclusions reviewed.
- [ ] Product/domain owner assigned.
- [ ] Data, permissions, consent and risk tier assessed.
- [ ] External dependencies and unverified assumptions identified.
- [ ] Capability and adjacent-module boundaries mapped.
- [ ] Offline action expectations reviewed.
- [ ] UX and language requirements reviewed.
- [ ] Acceptance criteria accepted by reviewers.

### Definition of Done for this draft

- [x] Pilot specification drafted using the canonical template structure.
- [x] Module-specific scope, requirements, data, permissions and offline behaviour recorded.
- [x] Initial AI Mitra boundaries and risks recorded.
- [ ] Product/domain and engineering owners assigned.
- [ ] Security/privacy and specialist reviews recorded.
- [ ] WP-03 capability mapping and API/data contracts completed.
- [ ] Acceptance criteria approved and implementation tests linked.

**Current disposition:** Draft for review; not approved, implemented, tested or released.
