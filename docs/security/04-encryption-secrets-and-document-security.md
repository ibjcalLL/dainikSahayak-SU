# Encryption, Secrets and Secure Document Storage

- Status: Proposed control baseline; implementation and cryptographic review pending

## 1. Encryption principles

Use well-maintained, standard cryptographic libraries and protocols. Do not design custom cryptography. Require TLS for network transport and managed encryption at rest for databases, object storage, backups and logs containing protected data.

## 2. Key management

- Keep encryption keys separate from encrypted data.
- Use a managed key-management service or hardware-backed facility where appropriate.
- Restrict key access to dedicated service identities.
- Rotate keys according to risk and provider capability.
- Maintain versioned key metadata and tested recovery procedures.
- Never commit secrets, private keys, signing keys or production tokens to Git.
- Do not log secrets or expose them to AI tools.

## 3. Local data protection

Android should use OS-backed secure key storage and evaluate database encryption for sensitive offline records. Web storage has different threat limits: IndexedDB is not a secure vault against same-origin script compromise. Keep highly sensitive content out of browser persistence unless a reviewed design justifies it.

## 4. Document ingestion

1. Authenticate and authorise upload.
2. Enforce file size, count and allowed-type limits.
3. Validate actual file signature; do not trust extension or MIME header alone.
4. Quarantine until malware and content checks complete.
5. Store outside public web roots in private object storage.
6. Generate safe previews in an isolated processing environment.
7. Apply resource-level access checks on every view and download.
8. Record security-relevant access events.

## 5. Document access and sharing

Use short-lived, narrowly scoped download links only when justified. Avoid permanent public URLs. Revoke access promptly when a grant expires or is withdrawn. Watermarking may deter casual redistribution but is not a security boundary.

## 6. Signatures and eSign

Treat signing keys and signature workflows as a separate high-assurance integration. Use authorised providers and applicable legal processes. Never simulate a legally valid signature or claim signature completion without provider confirmation.

## 7. Backup and exports

Encrypt backups and exports, restrict access and define expiry. User exports must be authorised, auditable and delivered through a protected channel. Prevent accidental inclusion of secrets or other users' data.

## 8. Required verification

Test key rotation, access revocation, malicious file handling, private object storage configuration, token leakage, local data exposure, backup restoration and encryption failure behaviour.
