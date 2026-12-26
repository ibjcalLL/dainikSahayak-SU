# Health Record & Medical Report Vault — Detailed Module Specification

## Document control

| Field | Value |
|---|---|
| Module ID | mod_83 |
| Exact catalogue name | Health Record & Medical Report Vault |
| Specification version | 0.2 |
| Status | Draft — WP-07 structural migration; formal specialist review pending |
| Product/domain owner | Unassigned |
| Engineering owner | Unassigned |
| Reviewers | Pending: health-data privacy, security/cryptography, clinical-domain, accessibility, QA |
| Last updated | 2026-12-26 |
| Risk tier | R4 — Critical (provisional) |
| Release tier | Open; no Stable Release decision |
| Source catalogue | docs/modules/01-master-service-module-catalogue.md |

## 1. Purpose and outcomes

Provide secure, user-controlled storage and organisation of health records and medical reports, with explicit access grants, provenance, export and deletion controls. It is a document-management service, not a diagnostic or clinical decision system.

Primary users: adult record owners; explicitly delegated caregivers; guardians only under separately reviewed child-safeguard rules. Outcomes include reliable retrieval, controlled sharing and transparent access history.

## 2. Scope and exclusions

### In scope
- Import supported health documents and user-entered metadata.
- Organise by document type, date and provider as user-supplied or clearly verified metadata.
- Preview, search, export and delete records.
- Share selected records with named recipients for a defined purpose and expiry.
- Revoke future access and inspect access history.

### Explicitly out of scope
- Diagnosis, treatment recommendations, medication changes or clinical triage.
- Claiming OCR-extracted data is clinically verified.
- Unrestricted family-wide or caregiver access.
- Guaranteeing deletion of copies already downloaded by recipients.
- Assuming interoperability with a hospital, insurer or government health record system.

### Boundaries with adjacent modules
Appointment, vaccination and insurance modules may request explicitly selected documents through permissioned handoff. This vault remains canonical owner of stored document objects and sharing grants.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
|---|---|---|---|---|---|
| MOD-83-FR-001 | Owner | Import document | Authenticated owner; supported file | Validate file type, size and malware; preserve original | Must |
| MOD-83-FR-002 | Owner | Add metadata | Document exists | Store user-entered metadata with provenance | Must |
| MOD-83-FR-003 | Owner | Preview/download | Permission and re-auth policy satisfied | Deliver protected content without public URL exposure | Must |
| MOD-83-FR-004 | Owner | Share document | Recipient, purpose, expiry selected | Create item-specific grant and record consent | Must |
| MOD-83-FR-005 | Owner | Revoke access | Active grant exists | Block future access and record revocation | Must |
| MOD-83-FR-006 | Owner | Export/delete | Ownership verified | Execute documented lifecycle policy and show backup limits | Must |
| MOD-83-FR-007 | System | Record access | Any sensitive access | Audit actor, object, action and outcome without document content | Must |

## 4. User journeys and workflow state machine

Import journey: select file → disclose processing and storage → validate → encrypt/store → add metadata → preview. Sharing journey: select exact item → identify recipient → choose purpose/expiry → review disclosure → confirm → grant active → revoke or expire.

States: local draft, upload pending, stored, quarantined/rejected, shared active, shared expired, revoked, deletion pending, deleted (active store), backup expiry pending. A successful local upload is not proof of external provider record ingestion. Failed/quarantined files are not made available to other users.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
|---|---|---|---|---|---|
| Document file | Yes for import | Allowlisted PDF/image formats initially | MIME/content match, malware scan, size/page/resource limits | Highly sensitive health data | Owner |
| Document category | Optional | Controlled enum | Unknown allowed | Sensitive | User |
| Provider name | Optional | Text | Label user-entered unless verified | Sensitive | User |
| Document date | Optional | Date | Plausibility warning, not silent correction | Sensitive | User/document |
| Share recipient | Required for share | Verified account/contact | Resolve identity before grant | Sensitive | Owner |
| Purpose and expiry | Required for share | Controlled purpose + timestamp | Expiry bounded; no indefinite default | Sensitive | Owner |

Outputs: protected preview, metadata, access history, export package and deletion status. Preserve original files; any OCR text is derived and must be labelled as unverified extraction.

## 6. Data classification, ownership and lifecycle

| Data entity | Data subject/owner | Classification | Purpose | Local/server | Retention | Deletion/export |
|---|---|---|---|---|---|---|
| Original health document | Patient/data subject; account owner controls storage | Highly sensitive health data | User-directed record keeping | Encrypted local/server object store | User-selected policy subject to law | Export original; delete active copies and track backup expiry |
| Metadata | Owner/data subject | Sensitive health data | Search/organisation | Local/server | Same lifecycle policy | Export/delete |
| Sharing grant | Owner and recipient | Sensitive access metadata | Controlled sharing | Server authoritative | Audit schedule to approve | Revoke; retain minimal audit |
| Access audit | Relevant users | Sensitive security metadata | Accountability | Server | Defined security retention | Restricted export/deletion policy |

Apply purpose limitation, minimisation, encryption at rest/in transit, managed keys, strict tenant isolation, backup expiry, legal retention review, breach response and deletion propagation. Do not use document contents for model training. Never place report content, identifiers or secrets in telemetry.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Record owner | Own vault | Yes | Own metadata | Explicit per-document grant/export | Own records |
| Named recipient | Only active granted items | No | No | No onward sharing by default | No |
| Caregiver/delegate | Only items explicitly granted | As separately granted | As separately granted | No onward share by default | No |
| Guardian | Only under approved child/guardian policy | As authorised | As authorised | Restricted, auditable | Subject to policy |
| Support/admin | No routine content access | No | No | No | Metadata-only; audited break-glass |

Deny by default. Re-authenticate for high-risk exports/shares. Consent is granular and revocable for future access. Adult family relationships do not confer authority. Child data requires specialist legal/privacy review.

## 8. Offline, sync and recovery contract

| Action | Offline class | Local data needed | Queue allowed? | Idempotency key | Conflict policy | User-visible state |
|---|---|---|---|---|---|---|
| View cached metadata | Limited offline | Encrypted cache | N/A | N/A | Server version wins for grants | Cached / stale |
| View cached document | Conditional offline | Encrypted protected file + device key | No queue | N/A | Revalidate grant before online access | Offline copy; last verified time |
| Import document | Offline capture; sync later | Encrypted staging | Upload only after consent | Import UUID | Preserve original; duplicate detection advisory | Local / upload pending |
| Share/revoke | Online required for authoritative grant | Grant state | No offline activation | Grant/revoke UUID | Server authoritative; revoke blocks future access | Pending / active / revoked |
| Delete | Local hide immediately; server sync | Tombstone | Yes | Delete UUID | Deletion tombstone wins | Pending / server-confirmed / backup expiry |

Offline caching requires a separate device/key threat review. Define secure device binding, lost-device revocation, key recovery that does not weaken encryption, retry limits and conflict behaviour. Never silently restore revoked grants.

## 9. External sources and integrations

| Provider/source | Purpose | Jurisdiction | Authorisation/eligibility | Consent | Data exchanged | Failure/fallback |
|---|---|---|---|---|---|---|
| Object storage | Encrypted document storage | Residency/legal review pending | Provider not selected | User storage consent | Encrypted objects | Local protected staging; disclose sync unavailable |
| Key management service | Encryption key lifecycle | Provider not selected | Security architecture approval | Covered by service terms | Key operations only | Fail closed; no plaintext fallback |
| OCR adapter | Optional text extraction | Source/provider not selected | Security/privacy and accuracy review | Explicit per-use disclosure | Selected document content | Preserve original; user transcription |
| Hospital/health records | Future interoperability only | Jurisdiction-specific | No eligibility verified | Explicit consent | Minimum selected records | Manual import/export |

No provider is approved or connected. Any integration requires legal basis, provider terms, sandbox, security review, consent, data minimisation and source provenance.

## 10. Shared platform capabilities and dependencies

WP-07 Batch 09 records the following proposed mapping for the health-record and medical-report vault:

- **Required:** 02, 03, 08, 10, 13, 16, 17, 18, 34, 36, 37.
- **Optional:** 01, 04, 07, 19, 31, 32.
- **Conditional:** 05, 06, 27, 33.
- **Not applicable:** 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 35, 38.

Capability 06 is conditional on explicit per-document OCR selection and user review; 05/33 apply only to user-requested export or a separately defined import/export contract; 27 requires approved, discreet notification delivery and user preferences. Capabilities 22 and 25 are not applicable because the current scope does not specify authenticity-verification or DigiLocker retrieval workflows. OCR output is not clinically verified. Health records remain the canonical objects of this module; adjacent modules receive only selected, permissioned references. Independent cryptographic, key-management, recovery and penetration reviews remain mandatory.

## 11. AI Mitra assistance and tool contract

AI Mitra may explain vault operations and summarise metadata or a document only after the owner explicitly selects the item and authorises the purpose. It must not diagnose, recommend treatment or infer verified facts from OCR. No background indexing or model training on contents. Share, export and delete are consequential actions requiring explicit confirmation. AI Mitra cannot bypass item-level grants. If content processing is unavailable or unsafe, offer manual access instead.

## 12. UX, accessibility and localisation

Android/web screens: vault list, import progress, quarantine/error, document preview, metadata editor, share consent, access history, revoke, export and deletion. Use privacy-preserving notifications and mask sensitive metadata in previews/notifications. Bengali, Banglish, Hindi, Hinglish and English require health-document terminology review. Support screen readers, keyboard, text scaling, contrast, low-bandwidth upload recovery and accessible consent summaries.

## 13. Safety, abuse cases and threat controls

| Threat/abuse case | Impact | Preventive control | Detection/response | Residual risk owner |
|---|---|---|---|---|
| Cross-account access | Severe health privacy breach | Tenant isolation, object-level auth, negative tests | Alert and incident response | Unassigned security owner |
| Stolen device/cache | Document exposure | Encryption, device binding, remote revoke, minimal cache | Lost-device workflow | Unassigned security owner |
| Coercive family sharing | Privacy/autonomy harm | Deny-by-default, item-level consent, revocation | Access audit and support escalation | Unassigned product owner |
| Malicious upload/parser exploit | System compromise | Allowlist, sandbox, resource limits, patching | Quarantine and security monitoring | Unassigned engineering owner |
| Backup/recipient copy persistence | False deletion expectation | Disclose lifecycle, expiry and recipient-copy limits | Deletion audit | Unassigned privacy owner |
| AI leakage or unsafe inference | Sensitive disclosure/clinical harm | Explicit selection, no training, no diagnosis | AI audit and disable switch | Unassigned AI safety owner |

Independent threat modelling, cryptographic design review and penetration testing are mandatory before implementation of sensitive storage/sharing. R4 Critical remains provisional.

## 14. Observability and operations

Record metadata-only security events: import result, access, share, revoke, export, deletion, key errors and suspicious access. Never log file content, OCR text, health identifiers or keys. Define availability, recovery objectives, key rotation, backup restore drills, incident escalation, support break-glass approval and feature-flag rollback. Operational and data-protection owners remain unassigned.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data | Evidence |
|---|---|---|---|---|
| MOD-83-AC-001 | User A requests User B object → access denied and audited | Security/integration | Synthetic accounts | Pending |
| MOD-83-AC-002 | Owner shares one file → recipient cannot access other vault files | Security/E2E | Synthetic documents | Pending |
| MOD-83-AC-003 | Grant expires/revoked → future server access denied | Integration | Synthetic grant | Pending |
| MOD-83-AC-004 | Malformed/oversized file uploaded → quarantined/rejected safely | Security | Test fixtures | Pending |
| MOD-83-AC-005 | Delete requested → active object inaccessible and backup expiry disclosed | Lifecycle | Synthetic object | Pending |
| MOD-83-AC-006 | AI Mitra not authorised → document content remains inaccessible | Security/AI eval | Synthetic record | Pending |
| MOD-83-AC-007 | Export/share flow → accessible consent and five-language review evidence | Manual/E2E | Localised fixtures | Pending |

## 16. Dependencies, risks and open decisions

Critical open decisions: cryptographic architecture, key custody/recovery, storage provider/residency, retention and backup expiry, deletion semantics, guardian rules, recipient authentication, break-glass support, malware/OCR provider, capability mapping, API schema, performance and recovery objectives. Named security/privacy and clinical-domain reviewers are mandatory. No implementation until critical security review and threat model are accepted.

## 17. Release recommendation and readiness

Proposed release tier: Open; no Stable Release decision. Do not include vault storage/sharing in a release until encryption, key recovery, access isolation, deletion, backup and independent security gates pass. Any rollout must be feature-flagged with tested restore/rollback. Operational owner unassigned.

### Definition of Ready check
- [ ] Purpose, users, scope and exclusions agreed.
- [ ] Product/domain owner assigned.
- [ ] Data, permissions, consent and risk tier assessed.
- [ ] External dependencies and unverified assumptions identified.
- [ ] Shared capability and adjacent-module boundaries mapped.
- [ ] Offline action expectations recorded.
- [ ] UX and language requirements identified.
- [ ] Acceptance criteria are testable.

### Definition of Done for the specification
- [ ] All applicable sections completed or marked N/A with rationale.
- [ ] Product/domain, engineering, security/privacy and relevant specialist reviews recorded.
- [ ] Requirements trace to UX, data/API contracts and tests.
- [ ] Risks, decisions, dependencies and owners recorded.
- [ ] Open issues have owners and target resolution gates.
- [ ] Specification version and approval evidence recorded.

Specification completion is not code completion, test passage or release approval.
