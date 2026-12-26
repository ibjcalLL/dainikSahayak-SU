# QR Code & Barcode Utility — Detailed Module Specification

- Module ID: mod_99
- Exact catalogue name: QR Code & Barcode Utility
- Specification version: 0.2
- Status: Draft — WP-07 Batch 03 canonical migration; formal review pending
- Product/domain owner: Unassigned
- Engineering owner: Unassigned
- Reviewers: Pending assignment
- Risk tier: R2 — Elevated (provisional)
- Release tier: Open
- Shared capability mapping: Pending module-specific WP-03 reconciliation
- Last updated: 2026-12-26
- Source catalogue: `docs/modules/01-master-service-module-catalogue.md`

## 1. Purpose and users
Generate and scan common QR codes and supported barcodes for benign personal, business and inventory workflows. Intended users include consumers, shopkeepers, educators and small organisations.

## 2. Scope and exclusions
In scope: encode user-provided text, contact cards, Wi-Fi configuration, website links and inventory identifiers; scan and preview decoded content; export printable codes.
Out of scope: payment execution, credential harvesting, covert tracking, deceptive impersonation, malware distribution or asserting that a code/linked destination is safe solely because it decoded successfully.

## 3. Functional requirements
- FR-001 Select a supported code format and enter payload data.
- FR-002 Validate payload length, encoding and format constraints.
- FR-003 Preview generated code with error-correction/size options and a human-readable label.
- FR-004 Scan through explicit camera permission; provide manual image import where supported.
- FR-005 Display decoded text and destination before opening; never auto-open links.
- FR-006 Warn about unknown URLs, payment requests and credential prompts; do not claim complete malware/phishing detection.
- FR-007 Export image/PDF and allow deletion of scan history.

## 4. Workflow and states
Choose format → enter payload → validate → preview → export. Scan path: grant camera permission → capture → decode → inspect payload → user chooses copy/open. States: draft, valid, invalid, exported; scan states: captured, decoded, warning, user-approved action.

## 5. Inputs, validation and outputs
Inputs include text, URL, contact fields, Wi-Fi parameters and inventory identifiers. Validate URI schemes, lengths, character sets and required fields. Outputs include QR/barcode image, decoded payload and optional print layout. Never silently rewrite the encoded content.

## 6. Data classification and lifecycle
Payloads may contain personal contact details, Wi-Fi secrets or business identifiers. Process locally by default; do not store scan history unless opted in. If Wi-Fi secrets are encoded, warn that anyone with the code can read/use them. No payload content in telemetry.

## 7. Permissions and consent
Camera access is requested only when scanning begins and can be revoked. Photo/library access is file-picker based. Opening links or copying sensitive payloads requires user action. No background camera use.

## 8. Offline and sync
Generation and local decoding should work offline for supported formats. External URL checks, if ever added, are online and opt-in; absence of a check must not be labelled safe. No cloud sync by default.

## 9. Integrations
Camera, local file picker and export adapters only. Payment QR handling is display/decode-only in baseline; no payment initiation, verification or receipt confirmation. Any provider integration requires separate review.

## 10. AI Mitra boundaries
AI Mitra may explain decoded content and help prepare a code. It must not auto-open destinations, execute payment, enter credentials or guarantee safety of a URL.

## 11. UX and accessibility
Large scan target, torch control where supported, manual input alternative, high-contrast output, quiet permission prompts, Bengali/Hindi/English labels and printable captions. Show decoded destination in readable text.

## 12. Risks and controls
Risks: malicious links, exposed Wi-Fi secrets, camera over-permission and mistaken payment assumptions. Controls: preview-before-open, minimal permissions, local processing, explicit warnings and no payment action.

## 13. Acceptance criteria
- No decoded URL opens automatically.
- Camera is inactive outside an explicit scan session.
- Generated payload matches user input exactly after defined encoding normalization.
- Wi-Fi secret exposure warning is shown when relevant.
- Utility never represents decode as payment or destination verification.
- Offline generation works for the supported baseline formats.

## 14. Open decisions and readiness
Confirm supported barcode symbologies, platform camera APIs, file limits and URL-warning approach. Security, privacy and usability review required. Draft only; no implementation, testing or release approval.

## 15. Observability, operations and support

### Operational metrics
Track supported-format decode/generation success, invalid payloads, camera permission denials, export failures and crash rates without retaining decoded content or scanned URLs. Monitor security reports involving deceptive codes and ensure analytics cannot reconstruct private payloads.

### Support and incident handling
Provide a report path for suspicious destinations and camera/privacy issues. Explain how to clear optional scan history and revoke camera permission. Security notices must avoid claiming that a decoded or externally checked URL is guaranteed safe.

## 16. Dependencies, risks and open decisions

- Confirm supported barcode symbologies, encoding libraries, platform camera permissions and file-import limits.
- Define local processing, optional scan-history retention, payload redaction in diagnostics and URL-scheme allowlists.
- Map camera/file picker, local generation/decoding, export, localisation and privacy controls.
- Payment execution, merchant verification and comprehensive malware/phishing detection are explicitly excluded.
- Risks include phishing, exposed Wi-Fi secrets, malicious URI schemes and users mistaking decoding for verification.

## 17. Release recommendation and readiness

Proposed release tier: Open; no Stable Release commitment. A local generate/scan/preview/export utility may be evaluated after security, privacy, camera-permission, encoding and accessibility tests pass. Keep destination opening user-initiated and payment execution disabled. A feature flag can disable scanning or affected formats independently.

Specification completion is not implementation, test passage, specialist approval or release authorisation.
