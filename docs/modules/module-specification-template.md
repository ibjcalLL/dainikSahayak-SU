# Module Specification Template

Use this template to create one detailed specification per module. Copy the document to `docs/modules/specifications/<module-id>-<short-name>.md`; preserve the exact module ID and catalogue name.

## Document control

| Field | Value |
|---|---|
| Module ID | `mod_XX` |
| Exact catalogue name | `<copy exact name>` |
| Specification version | 0.1 |
| Status | Draft |
| Product/domain owner | Unassigned |
| Engineering owner | Unassigned |
| Reviewers | Pending |
| Last updated | YYYY-MM-DD |
| Risk tier | To assess |
| Release tier | Open |
| Source catalogue | `docs/modules/01-master-service-module-catalogue.md` |

## 1. Purpose and outcomes

- User problem:
- Intended users/personas:
- Measurable user outcomes:
- Primary user journeys:
- Preconditions and assumptions:

## 2. Scope and exclusions

### In scope
- 

### Explicitly out of scope
- 

### Boundaries with adjacent modules
- Overlap:
- Handoff:
- Canonical owner of shared data:

## 3. Functional requirements

For each requirement provide a stable requirement ID, actor, trigger, preconditions, main flow, alternate/error flows and expected result.

| Requirement ID | Actor | Trigger | Preconditions | Expected behaviour | Priority |
|---|---|---|---|---|---|
| MOD-XX-FR-001 | | | | | |

## 4. User journeys and workflow state machine

- Entry points:
- User-visible steps:
- State transition diagram:
- Cancellation, correction and recovery:
- Empty, loading, offline, pending, success, partial success and failure states:

Clearly distinguish local draft, user-confirmed request, provider-pending and provider-confirmed outcomes. Never infer external success from a local action.

## 5. Inputs, validation and outputs

| Field | Required? | Type/format | Validation | Sensitivity | Source |
|---|---|---|---|---|---|
| | | | | | |

- Output formats:
- Accessibility and readability:
- Export and print:
- Data provenance and generated-content labelling:

## 6. Data classification, ownership and lifecycle

| Data entity | Data subject/owner | Classification | Purpose | Local/server | Retention | Deletion/export |
|---|---|---|---|---|---|---|
| | | | | | | |

Specify minimisation, lawful/purpose basis, consent, correction, sharing, retention, deletion, backup expiry, data residency if relevant, audit events and breach response dependencies.

## 7. Roles, permissions and consent

| Role | Read | Create | Update | Share/export | Delete/admin |
|---|---|---|---|---|---|
| Owner | | | | | |
| Delegated user | | | | | |
| Family/organisation member | | | | | |
| Support/admin | | | | | |

Include negative permission tests, consent withdrawal, delegated access expiry and adult/child safeguards where relevant. Relationship or organisation membership must not imply blanket access.

## 8. Offline, sync and recovery contract

Classify each action individually:

| Action | Offline class | Local data needed | Queue allowed? | Idempotency key | Conflict policy | User-visible state |
|---|---|---|---|---|---|---|
| | | | | | | |

Define encryption at rest, device loss, key recovery, queue expiry, retries, duplicate prevention, conflict resolution, manual reconciliation and actions that must never auto-submit on reconnection.

## 9. External sources and integrations

| Provider/source | Purpose | Jurisdiction | Authorisation/eligibility | Consent | Data exchanged | Failure/fallback |
|---|---|---|---|---|---|---|
| | | | | | | |

Include terms/contract review, API version, sandbox evidence, rate limits, costs, credentials ownership, source freshness and support contacts. If not verified, mark integration **Proposed / Not verified** and define a manual fallback.

## 10. Shared platform capabilities and dependencies

| Capability ID | Exact capability name | How consumed | Contract/dependency | Required by release? |
|---|---|---|---|---|
| | | | | |

Also list module-to-module dependencies, canonical data owners, event/API contracts and circular-dependency checks.

## 11. AI Mitra assistance and tool contract

- Allowed guidance and read operations:
- Allowed draft/preparation operations:
- Prohibited actions:
- Data the assistant may access:
- Source/provenance and uncertainty display:
- Confirmation level for each side effect:
- Audit events and failure semantics:
- Offline assistant behaviour:

AI Mitra cannot bypass module permissions. Consequential, financial, sensitive or externally visible actions require explicit user confirmation and provider-authorised execution.

## 12. UX, accessibility and localisation

- Android flow:
- Web flow:
- Responsive states:
- Bengali:
- Banglish:
- Hindi:
- Hinglish:
- English:
- Screen-reader/keyboard/voice accessibility:
- Low-literacy and senior-citizen considerations:
- Error and help content:

Test task completion and meaning in each language; translated labels alone are insufficient.

## 13. Safety, abuse cases and threat controls

| Threat/abuse case | Impact | Preventive control | Detection/response | Residual risk owner |
|---|---|---|---|---|
| | | | | |

Include misuse, coercion, impersonation, fraud, prompt/tool abuse, data leakage, stale content, accessibility failure and third-party compromise as applicable. Record specialist reviews.

## 14. Observability and operations

- Privacy-safe metrics:
- Audit events:
- Availability/latency targets:
- Support and escalation:
- Incident handling:
- Retention of logs:
- Feature flags and rollback:

Do not log secrets, full identity numbers, health content or private document contents.

## 15. Acceptance criteria and test traceability

| Acceptance ID | Given / When / Then | Test level | Test data | Evidence |
|---|---|---|---|---|
| MOD-XX-AC-001 | | Unit / Integration / E2E / Manual | | |

Include positive, negative, permission, offline, sync, failure, recovery, accessibility, localisation, security and source-freshness tests as applicable.

## 16. Dependencies, risks and open decisions

- Shared capabilities:
- Other modules:
- Providers/sources:
- Legal/domain reviewers:
- Open decisions:
- Blockers:
- Risk acceptances:

## 17. Release recommendation and readiness

- Proposed release tier:
- Rationale:
- Required dependencies:
- Rollout/feature flag:
- Migration/backward compatibility:
- Rollback:
- Operational owner:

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
