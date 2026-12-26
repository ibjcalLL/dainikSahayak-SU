# Password & Digital Account Safety Manager — Detailed Module Specification

- Module ID: mod_100
- Exact catalogue name: Password & Digital Account Safety Manager
- Specification version: 0.1
- Status: Draft — WP-05 Batch 13; formal review not started
- Product/domain owner: Unassigned; Engineering owner: Unassigned; Reviewers: Pending
- Risk tier: R4 — Critical (provisional)
- Release tier: Open; no Stable Release decision
- Shared capability mapping: Pending module-specific WP-03 reconciliation
- Last updated: 2026-12-26

## 1. Purpose and intended users
Help users improve digital account safety through practical guidance, account-security checklists, incident-response preparation, phishing awareness and user-controlled reminders. This specification deliberately does not assume a full password vault. The initial baseline is a Digital Account Safety Assistant; any credential-vault capability requires a separate architecture and security decision.

Intended users are individuals, families and small organisations seeking safer account practices. A user remains responsible for account credentials and recovery decisions.

## 2. Scope and exclusions
### In scope
- Explain strong unique passwords, passphrases, password managers, multifactor authentication and recovery hygiene in plain language.
- Provide per-account security checklists and user-entered review dates without storing secrets.
- Help users recognise common phishing, impersonation and account-takeover warning signs.
- Provide safe incident-response steps, including contacting the official service through independently verified channels.
- Maintain a local checklist of accounts/services by nickname and security tasks, without credential values.
- Link to authoritative provider security guidance with source and checked date where available.

### Explicitly out of scope for baseline
- Storing, generating, autofilling, synchronising or sharing passwords, passkeys, recovery codes, OTP seeds or private keys.
- Collecting OTPs, PINs, CVVs, authentication cookies, security answers or provider passwords.
- Logging into third-party accounts, scraping account pages, bypassing MFA or remotely changing account settings.
- Claiming that a device/account is malware-free or that a breach has been conclusively resolved.
- Automated credential testing, password spraying or account enumeration.

A future credential vault would require a separate threat model, cryptographic design, independent security review, recovery model, platform key-storage assessment, penetration testing and explicit product approval before implementation.

## 3. Functional requirements
- FR-001 Provide contextual security education in supported languages using plain, non-alarmist wording.
- FR-002 Let users create an account-safety checklist using a service nickname/category only; secret fields are prohibited.
- FR-003 Track user-confirmed completion dates for tasks such as enabling MFA or reviewing recovery options.
- FR-004 Explain phishing indicators and provide a safe checklist for independently navigating to the provider's official website/app.
- FR-005 Provide incident-response guidance for suspected compromise, lost device, SIM-swap suspicion and exposed credentials, with urgent escalation to the relevant provider or local authority where appropriate.
- FR-006 Provide reminders that do not imply the assistant has inspected or secured the external account.
- FR-007 Allow users to export/delete checklist data and clear local history.
- FR-008 Display source provenance and last-checked date for provider-specific instructions; mark unsourced guidance as general education.

## 4. User journey and states
Choose safety topic → read concise guidance → optionally create a non-secret checklist item → complete action directly with provider → return and mark user-confirmed completion → schedule optional review reminder. Incident journey: select suspected issue → receive cautious triage checklist → independently open verified provider channel → record only non-secret outcome notes.

Checklist states: not started, user marked complete, review due, archived. Incident states: guidance viewed, user action pending, user reports contacted provider, user reports resolved. These are user-reported states, never provider-verified unless a verified integration is separately approved.

## 5. Inputs, validation and outputs
Permitted inputs: service nickname, account category, optional user-entered review date, checklist completion and non-secret notes. Reject or warn against credential-like values, OTPs, recovery codes, payment secrets and authentication tokens; do not echo rejected secrets into logs or telemetry. Outputs: educational guidance, checklist, reminders and source-linked provider instructions.

## 6. Data classification and lifecycle
Even account nicknames and incident notes may reveal sensitive personal context. Minimise collection, encrypt stored records, keep secrets out of analytics/logs, restrict access, and provide clear export/deletion and retention controls. Default to local-only checklist storage where practical. Do not retain pasted credentials; the product must actively discourage their entry.

## 7. Roles, permissions and consent
The individual account owner controls their checklist. Family sharing is off by default and requires explicit item-level consent; no passwords or recovery material may be shared through this module. Caregivers cannot access another adult's account checklist without explicit permission. Administrative support must never request credentials.

## 8. Offline, sync and recovery
Educational content and non-secret checklists may be available offline. Provider guidance displays its source and freshness and may require online refresh. Sync only non-secret checklist data, use authenticated encrypted transport and conflict-preserving updates. No credential synchronisation exists in baseline. Lost-device recovery must not expose account secrets because none are stored.

## 9. External sources and integrations
Use official provider security/help pages and authoritative cyber-safety advisories. Store source URL, jurisdiction where relevant, retrieval/verification date and content owner. Do not imply affiliation with providers. No account login, credential vault, breach lookup, SMS interception, email scanning or device-security scan is assumed. Any future connector requires provider terms, least-privilege scopes, token security, consent and independent review.

## 10. AI Mitra boundaries
AI Mitra may explain safe practices, identify suspicious wording in user-provided messages and suggest cautious next steps. It must not ask for or process passwords, OTPs, PINs, recovery codes or authentication tokens; click suspicious links; log into accounts; promise recovery; or claim that an account is secure. If a user shares a secret inadvertently, avoid repeating it and advise changing/revoking it through the official provider channel.

## 11. UX, accessibility and localisation
Use clear non-technical language, supportive non-shaming explanations, accessible step-by-step checklists, screen-reader labels and Bengali, Banglish, Hindi, Hinglish and English. Make “we do not store your password” prominent. Emergency/compromise guidance must remain readable offline where feasible.

## 12. Risks and controls
Critical risks include credential exposure, unsafe recovery advice, phishing links, family coercion, false assurance and malicious support impersonation. Controls: no-secret baseline, input redaction/rejection, verified source links, no automated login, explicit limitations, least privilege, audit of administrative access and specialist security review. Avoid fear-based security scores or guarantees.

## 13. Acceptance criteria
- Baseline has no password, OTP, PIN, recovery-code or token storage fields or APIs.
- Secret-like input is not persisted, logged, echoed or sent to AI services.
- Provider instructions show source and checked date or are labelled general guidance.
- Checklist completion is explicitly user-reported.
- No account login, credential autofill or security guarantee is represented.
- Family sharing cannot expose another adult's data without explicit consent.
- Export and deletion behaviour is documented and tested before release.

## 14. Open decisions and readiness
Decide whether the product remains a Digital Account Safety Assistant or whether a separate future vault proposal is warranted. Confirm source-maintenance ownership, offline guidance scope, secret-input handling and security test requirements. Critical security/privacy review is mandatory. Owner unassigned; capability mapping pending; draft only; no implementation, testing or release approval.