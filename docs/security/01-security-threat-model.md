# Platform Security Threat Model

- Status: Initial threat-model baseline; requires formal security review
- Scope: Android, web, backend, AI Mitra, integrations and all planned service modules

## 1. Security objectives

Protect confidentiality, integrity, availability, privacy and user control. Enforce least privilege, secure defaults, explicit consent, accountability and recoverability. Security controls must apply consistently across clients and server APIs.

## 2. Assets to protect

- Account credentials, sessions and recovery factors.
- Personal profiles, family relationships and sharing grants.
- Identity documents, private files and signatures.
- Financial records, payment references and transaction workflows.
- Health, legal, education, agriculture and employment records.
- Marketplace seller, buyer, listing, order and dispute data.
- AI conversations, tool calls and user-provided context.
- Provider credentials, encryption keys, signing keys and infrastructure secrets.
- Audit records, backups and operational systems.

## 3. Trust boundaries

1. User device and operating system.
2. Android app or browser runtime.
3. Public API edge.
4. Authenticated backend services.
5. Database, object storage, queues and backups.
6. AI model/provider boundary.
7. External government, payment, identity, messaging and logistics providers.
8. Staff, support and administrative access.

Treat data crossing every boundary as untrusted until authenticated, authorised and validated.

## 4. Threat catalogue

| Threat | Example | Required controls |
|---|---|---|
| Account takeover | Credential theft or session abuse | MFA options, secure recovery, session revocation, anomaly detection |
| Broken access control | User reads another family's document | Server-side object-level authorisation and negative tests |
| Data leakage | Sensitive content in logs or caches | Data minimisation, redaction, cache policy and access review |
| Malicious file | Uploaded document exploits parser | Type/size limits, isolated scanning and safe preview |
| Injection | Unsafe input reaches query or command | Parameterisation, schema validation and output encoding |
| Replay/duplicate action | Payment or submission retried | Idempotency, nonce/timestamp checks and reconciliation |
| Lost device | Local data exposed | OS-protected keys, encrypted storage and remote session revocation |
| Sync conflict | Stale offline update overwrites newer data | Version checks, conflict records and explicit resolution |
| AI prompt/tool abuse | Untrusted content triggers privileged tool | Tool allowlist, policy enforcement and per-action authorisation |
| Supply-chain compromise | Vulnerable dependency or build | Pinning, scanning, provenance and protected release pipeline |
| Insider misuse | Staff accesses private records | Least privilege, just-in-time access and immutable audit |
| Service disruption | Abuse or provider outage | Rate limits, backups, graceful degradation and incident response |

## 5. Abuse cases and security tests

- Change a resource ID to attempt cross-account access.
- Reuse revoked family sharing links.
- Replay a previously confirmed action.
- Submit malformed, oversized or polyglot files.
- Manipulate sync timestamps and duplicate operations.
- Attempt prompt injection through documents and marketplace listings.
- Attempt privilege escalation through client-controlled role fields.
- Access data after logout, account deletion or consent revocation.
- Poison logs, notification templates or webhook payloads.

Each case must have a reproducible automated test or documented manual test.

## 6. Security lifecycle

Threat modelling is required at design review, before external integration, before production release and after material changes. Track findings by severity, owner, remediation and verification evidence. Critical unresolved findings block release.

## 7. Scope and limitations

This document is an initial product threat model, not a penetration-test report, compliance certification or claim that controls are implemented. Each domain, integration and production deployment needs a more detailed threat assessment.
