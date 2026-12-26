# Password & Digital Account Safety Manager — Detailed Module Specification

## Document control

| Field | Value |
|---|---|
| Module ID | mod_100 |
| Exact catalogue name | Password & Digital Account Safety Manager |
| Specification version | 0.2 |
| Status | Draft — WP-07 structural migration; critical security review pending |
| Product/domain owner | Unassigned |
| Engineering owner | Unassigned |
| Reviewers | Pending: security/cryptography, privacy, accessibility, QA |
| Last updated | 2026-12-26 |
| Risk tier | R4 — Critical (provisional) |
| Release tier | Open; no Stable Release decision |
| Source catalogue | docs/modules/01-master-service-module-catalogue.md |

## 1. Purpose and outcomes

Help individuals, families and small organisations improve digital account safety through education, non-secret checklists, incident-response preparation, phishing awareness and user-controlled reminders. The baseline is a Digital Account Safety Assistant, not a password vault.

## 2. Scope and exclusions

### In scope
- Explain unique passwords, passphrases, password managers, MFA and recovery hygiene.
- Maintain account-safety checklists using service nickname/category only.
- Track user-confirmed completion dates and optional review reminders.
- Explain phishing and impersonation indicators.
- Provide cautious incident-response steps and independently verified provider channels.
- Link to authoritative security guidance with source and checked date.

### Explicitly out of scope
- Storing, generating, autofilling, syncing or sharing passwords, passkeys, recovery codes, OTP seeds or private keys.
- Collecting OTPs, PINs, CVVs, authentication cookies, security answers or provider passwords.
- Logging into third-party accounts, scraping account pages, bypassing MFA or changing account settings.
- Credential testing, password spraying, account enumeration or malware scanning claims.
- Claiming an account/device is secure or a breach is resolved.

Any future credential vault requires a separate threat model, cryptographic design, recovery model, key-storage assessment, independent security review, penetration testing and explicit product approval before implementation.

## 3. Functional requirements

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
|---|---|---|---|---|---|
| MOD-100-FR-001 | User | Open safety topic | Content source available | Explain safe practice in plain language and label limitations | Must |
| MOD-100-FR-002 | User | Create checklist | No secret values | Store service nickname/category and task only | Must |
| MOD-100-FR-003 | User | Mark task complete | User performed task externally | Label completion as user-reported | Must |
| MOD-100-FR-004 | User | Review phishing concern | User provides message text voluntarily | Explain indicators without clicking links or asserting certainty | Must |
| MOD-100-FR-005 | User | Suspected compromise | User selects incident type | Provide cautious provider-directed response checklist | Must |
| MOD-100-FR-006 | User | Export/delete | Ownership verified | Export/delete non-secret checklist and notes | Must |
| MOD-100-FR-007 | System | Display provider-specific guidance | Verified current source | Show source, jurisdiction and checked date | Should |

## 4. User journeys and workflow state machine

Safety topic → read guidance → optionally add non-secret checklist item → perform account change directly with provider → return and mark user-reported completion → set reminder. Incident journey: choose suspected issue → receive safe triage checklist → independently open verified provider channel → optionally record non-secret outcome.

Checklist states: not started, user marked complete, review due, archived. Incident states: guidance viewed, user action pending, user reports provider contacted, user reports resolved. These are never provider-verified without an approved integration.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
|---|---|---|---|---|---|
| Service nickname/category | Optional | Text/enum | Length limit; no secrets | Potentially sensitive | User |
| Checklist task | Yes | Controlled text | Safe template | Low | System/user |
| Review date | Optional | Date | Valid date | Low | User |
| Completion state | Yes | Enum | User-confirmed only | Personal | User |
| Incident note | Optional | Text | Warn against secrets; redact/reject credential-like strings | Sensitive | User |

Outputs: educational content, checklist, reminders and source-linked instructions. Never echo rejected secrets. Secret-like content must not be logged, persisted, indexed or sent to AI providers.

## 6. Data classification, ownership and lifecycle

| Data entity | Data subject/owner | Classification | Purpose | Local/server | Retention | Deletion/export |
|---|---|---|---|---|---|---|
| Service nickname/checklist | User | Private personal context | Track safety tasks | Prefer local; sync only if enabled | User-controlled policy | Export/delete |
| Completion metadata | User | Private | Reminder/history | Local/server | Bounded | Export/delete |
| Incident notes | User | Sensitive | User's own incident log | Local by default | Minimum necessary | Export/delete |
| Security guidance | Platform | Public/reference | Education | Cached content | Source freshness policy | Refresh/remove |

No secret store exists. Encrypt checklist data, minimise collection, restrict access, define retention/deletion and prevent secret leakage to logs, analytics, backups and AI. If a user inadvertently pastes a secret, do not repeat it; discard from processing where feasible and advise changing/revoking it through the official provider.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Individual owner | Own checklist | Yes | Own | Own export; sharing off by default | Own |
| Adult family member | No automatic access | Own | Own | Own only | Own |
| Explicit delegate | Only selected non-secret items | If granted | If granted | No onward share | No |
| Support/admin | No routine content access | No | No | No | Metadata-only audited support |

Family sharing is off by default and cannot contain secrets. Caregivers cannot access another adult's checklist without explicit permission. Administrative support must never ask for credentials.

## 8. Offline, sync and recovery contract

| Action | Offline class | Local data needed | Queue allowed? | Idempotency key | Conflict policy | User-visible state |
|---|---|---|---|---|---|---|
| Read cached guidance | Limited offline | Signed/versioned content cache | N/A | N/A | Newer verified version supersedes | Cached with checked date |
| Create/edit checklist | Fully offline | Non-secret checklist | Yes if sync enabled | UUID per mutation | Preserve conflicting edits | Local/sync pending |
| Mark complete | Fully offline | Checklist item | Yes | Completion event UUID | Append user-reported event | User marked complete |
| Reminder | Offline capable | Local schedule | Local scheduler | Reminder UUID | Latest user edit | Scheduled/delivered/unknown |
| Delete checklist | Offline tombstone | Record ID | Yes | Delete UUID | Deletion wins | Pending/server-confirmed |

No credential synchronisation exists. Use encrypted transport/storage and visible sync state. Offline cached security advice must show its last-checked date.

## 9. External sources and integrations

| Provider/source | Purpose | Jurisdiction | Authorisation/eligibility | Consent | Data exchanged | Failure/fallback |
|---|---|---|---|---|---|---|
| Official provider security pages | Account-specific instructions | Provider/jurisdiction specific | Link and source verification required | User chooses to open | No user data by default | General safe guidance |
| Authoritative cyber-safety advisories | Threat education | Region-specific | Source validation required | No personal data | Public content | Mark stale/unavailable |
| Future account connector | None in baseline | N/A | Not approved | Would require explicit scopes | Not defined | No connector |

No login, password manager, breach lookup, SMS interception, email scanning or device-security scan is assumed. Any future connector requires provider terms, least-privilege scopes, token security, consent and independent review.

## 10. Shared platform capabilities and dependencies

WP-07 Batch 10 records the following proposed mapping for the baseline Digital Account Safety Assistant (not a password vault):

- **Required:** 02, 03, 10, 13, 16, 17, 18, 34, 36, 37.
- **Optional:** 01, 04, 07, 19, 31, 32.
- **Conditional:** 27.
- **Not applicable:** 05, 06, 08, 09, 11, 12, 14, 15, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 33, 35, 38.

Capability 27 is conditional on user-enabled review reminders and approved notification preferences. Capability 06 (OCR), 33 (general import/export engine) and 35 (advanced fraud/risk-detection engine) are not justified by the current checklist-and-education workflow; phishing education and safe-link guidance do not imply automated scanning, breach lookup or fraud scoring. No password, passkey, recovery-code or secret vault is in scope. Any future expansion requires a separate threat model, cryptographic/key-recovery design, independent security review, penetration testing and explicit product approval.

## 11. AI Mitra assistance and tool contract

Allowed: explain safe practices, summarise voluntarily supplied suspicious-message text, identify possible warning signs and suggest cautious next steps. Prohibited: request/process passwords, OTPs, PINs, recovery codes or tokens; click suspicious links; log into accounts; promise recovery; or claim an account is secure. If a user shares a secret inadvertently, do not repeat it and advise changing/revoking it through the official provider. AI Mitra has no secret-storage or account-action tools in this module.

## 12. UX, accessibility and localisation

Use plain, non-technical and non-shaming language; accessible step-by-step checklists; prominent statement “This assistant does not store your password”; and Bengali, Banglish, Hindi, Hinglish and English. Screen readers, keyboard, text scaling, contrast and senior/low-literacy review are required. Incident guidance should remain readable offline where feasible. Do not use fear-based scores or coercive prompts.

## 13. Safety, abuse cases and threat controls

| Threat/abuse case | Impact | Preventive control | Detection/response | Residual risk owner |
|---|---|---|---|---|
| Credential pasted into input | Account compromise | Secret-like input rejection/redaction; no persistence/logging | Security telemetry without secret values | Unassigned security owner |
| Fake provider link | Phishing | Verified sources, safe preview, no auto-open | Report/disable source | Unassigned content owner |
| Unsafe recovery advice | Lockout/fraud | Official provider handoff; no guarantee | Content review and incident route | Unassigned domain owner |
| Family coercion | Account/privacy harm | Private by default, granular consent/revoke | Access audit and support escalation | Unassigned product owner |
| Malicious support impersonation | Credential theft | Support never requests secrets; audited support | Abuse reporting | Unassigned operations owner |
| Future vault scope creep | Catastrophic secret exposure | Separate decision and threat model gate | Architecture/security review | Unassigned security authority |

Critical security/privacy review is mandatory. Risk R4 Critical remains provisional.

## 14. Observability and operations

Measure checklist completion and content freshness using aggregate, privacy-safe metrics. Do not log user notes, account identifiers, credentials, OTPs or tokens. Audit consent, export, deletion and support access. Maintain source review dates, link takedown process, security incident escalation and feature-flag rollback. Support training must explicitly prohibit requesting secrets.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data | Evidence |
|---|---|---|---|---|
| MOD-100-AC-001 | User attempts to save password/OTP → input rejected and value not persisted/logged | Security | Synthetic secret strings | Pending |
| MOD-100-AC-002 | Checklist marked complete → state is user-reported, not provider-verified | E2E | Synthetic checklist | Pending |
| MOD-100-AC-003 | Provider guidance shown → source and checked date visible | Integration | Versioned source fixture | Pending |
| MOD-100-AC-004 | User opens family sharing → default is off; no secret fields exist | Security/E2E | Synthetic family accounts | Pending |
| MOD-100-AC-005 | User deletes checklist → active data removed and retention disclosed | Lifecycle | Synthetic checklist | Pending |
| MOD-100-AC-006 | User asks AI Mitra to log in → assistant refuses and offers safe provider handoff | AI eval | Test prompts | Pending |
| MOD-100-AC-007 | Five-language accessibility review completed | Manual/E2E | Localised fixtures | Pending |

## 16. Dependencies, risks and open decisions

Open: confirm permanent baseline name/scope, source-maintenance owner, secret-like input detection approach, offline guidance scope, retention, capability mapping, API schema, target platforms and security test plan. Any credential-vault proposal is a separate future architecture decision and is not authorised by this specification. No named reviewer is assigned.

## 17. Release recommendation and readiness

Proposed release tier: Open. A non-secret education/checklist experience may be evaluated separately. Do not implement credential storage, autofill, password generation or secret sync. Any scope expansion requires a new threat model, cryptographic design, independent security review, penetration test and explicit owner approval. Rollout must be feature-flagged and reversible.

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
