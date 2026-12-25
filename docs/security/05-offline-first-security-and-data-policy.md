# Offline-First Security and Data Policy

- Status: Proposed cross-client policy

## 1. Offline availability tiers

| Tier | Behaviour | Example |
|---|---|---|
| Offline-ready | Core action and data work locally | Draft notes, saved checklists |
| Offline-assisted | Local preparation; server required to verify or complete | Form preparation, document capture |
| Online-required | Provider or authoritative server response required | Payment, government status check, external submission |

Each module must declare its tier and clearly explain what is and is not possible offline.

## 2. Local data minimisation

Store only data needed for an explicitly supported offline workflow. Classify local records, set expiry and logout behaviour, protect sensitive records with platform capabilities and avoid caching secrets or unnecessary documents.

## 3. Offline command queue

A queued operation should include stable operation ID, authenticated account scope, entity ID, schema version, creation metadata, idempotency key and expected server version where relevant. Do not store passwords, OTPs, payment PINs or reusable provider credentials in the queue.

## 4. User-visible states

Clearly distinguish:
- Saved on this device.
- Waiting to sync.
- Syncing.
- Synced and server acknowledged.
- Failed; action needed.
- Conflict; review required.
- Online verification required.

Never show a server-confirmed success state based only on a local write.

## 5. Offline device risks

Plan for shared devices, lost/stolen devices, rooted or compromised devices, browser profile exposure, OS backups and local database extraction. Use session expiry, local lock controls where appropriate, secure key handling and server-side session revocation.

## 6. Sensitive actions

Do not complete payments, legally binding signatures, government submissions or other high-impact external actions offline. Permit draft preparation only where safe, then require online review, current authorisation and explicit confirmation.

## 7. Logout and account switching

Define what happens to pending operations, cached personal data and local encryption keys. Prevent one account from seeing another account's local records. Do not silently submit another user's queued actions after account switching.

## 8. Validation

Test airplane mode, interrupted uploads, device restart, expired session, account switching, storage exhaustion, duplicate queue delivery, corrupted local database and delayed sync after policy or permission changes.
