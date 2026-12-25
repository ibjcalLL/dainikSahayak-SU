# Database Architecture and Entity Model

- Status: Proposed logical architecture; physical schema requires review and proof of concept
- Scope: shared platform for Android and web, supporting 102 planned modules

## 1. Design principles

- PostgreSQL is the proposed authoritative server database.
- SQLite is the proposed Android local database; IndexedDB is the proposed web local store.
- Each domain owns its data and publishes stable service contracts.
- Separate identity, tenant/family membership, consent, audit and security metadata from module business data.
- Use explicit data classification, retention and deletion rules.
- Do not store payment credentials, raw authentication secrets or unnecessary sensitive data.
- Local and server records need stable identifiers and sync metadata.

## 2. Logical domain model

| Domain | Core entities (illustrative) | Notes |
|---|---|---|
| Identity | User, Account, Session, Authenticator | Authentication provider details must be protected |
| Profile | UserProfile, Preference, Locale | Language and accessibility preferences |
| Family | FamilyGroup, Membership, Invitation, SharingGrant | Explicit, revocable, resource-scoped access |
| Consent | ConsentRecord, PermissionGrant | Purpose, scope, time, policy version and revocation |
| Service catalogue | ServiceModule, ModuleAvailability, UserServicePin | Catalogue metadata is distinct from module records |
| Documents | Document, DocumentVersion, Folder, AccessGrant | Classification, encryption, retention and audit |
| Tasks | Task, Reminder, Recurrence, NotificationDelivery | Delivery status is not the same as task completion |
| Workflow | WorkflowInstance, WorkflowStep, ActionConfirmation | Idempotent action and state transitions |
| Offline sync | SyncOperation, SyncCursor, ConflictRecord | Durable queue, retries and conflict resolution |
| AI | AssistantSession, ConversationPreference, ToolInvocationAudit | Minimise retained prompts and sensitive content |
| Commerce | Seller, Listing, Order, PaymentReference, Shipment, Dispute | Separate payment provider references from card/bank secrets |
| Audit | AuditEvent, SecurityEvent, AccessLog | Append-oriented and access restricted |
| Support | SupportTicket, Feedback, AttachmentReference | Sensitive attachments need scoped access |

This is a conceptual model, not a final table design. Individual module domains will add their own entities after specification.

## 3. Ownership and boundaries

- Identity service owns account identifiers and authentication state.
- Family service owns groups, memberships and sharing grants.
- Document service owns document metadata, versions and access policy.
- Notification service owns delivery attempts and preferences, not the business event itself.
- Each module owns its domain records and lifecycle.
- Payment adapter stores provider references, status and reconciliation records; it must not store payment PINs or OTPs.
- AI service stores only the minimum conversation/task state needed for the declared feature and retention policy.

## 4. Data classification

Adopt a reviewed classification scheme, for example:
- Public: intentionally public catalogue or listing fields.
- Internal: operational metadata not intended for public display.
- Personal: profile and user activity records.
- Sensitive: identity, financial, health, legal, family and private documents.
- Secret: credentials, signing keys, tokens and cryptographic material; keep in a dedicated secret-management system, not ordinary application tables.

Classification must drive encryption, access, logging, export, retention and support access.

## 5. Multi-user and family access

- Use opaque IDs and explicit ownership references.
- Family membership does not imply access to all family data.
- Model sharing as resource-specific grants with role, scope, expiry where relevant and revocation.
- Enforce authorisation server-side for every request.
- Do not trust client-provided user, family or owner IDs without checking the authenticated principal.
- Keep private vault documents private unless the owner grants access.

## 6. Offline data and synchronisation metadata

Local records that can sync should include:
- Stable client-generated UUID.
- Owner/account scope.
- Created and updated timestamps.
- Schema version.
- Sync state and last acknowledged server version.
- Idempotency key for queued commands where applicable.
- Tombstone/deletion marker where required for sync propagation.

Never use device wall-clock time alone to determine authoritative ordering. Server versions or logical sequence values are required for conflict-sensitive data.

## 7. Consistency, migrations and deletion

- Use database transactions for invariants within one service boundary.
- Use outbox/inbox patterns for reliable cross-service events where needed.
- Migrations must be versioned, tested, reversible where practical and compatible with rolling deployments.
- Deletion must account for local replicas, backups, legal retention and downstream processors.
- Export should be machine-readable where practical and include metadata needed to interpret records.
- Define backup retention and restore tests before production.

## 8. Indexing and performance

Use indexes based on measured access patterns. Consider tenant/account scoping, time-ordered history, search requirements and retention. Avoid indexing sensitive fields unnecessarily. Full-text and semantic search must respect the same access policy as source records.

## 9. Decisions still open

- PostgreSQL hosting and data residency.
- Whether selected domains need separate databases or schemas.
- Exact relational schema, constraints and partitioning.
- Encryption/key-management design.
- Search engine and document object storage.
- Retention periods and deletion exceptions.
- Local database encryption and device backup policy.
- Conflict policy for each module data type.

## 10. Required validation

Produce a reviewed ER diagram, data dictionary, threat model, migration prototype, offline sync prototype and restore test before committing to the physical schema.
