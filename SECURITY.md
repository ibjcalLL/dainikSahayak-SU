# Security Policy

Dainik Sahayak | Daily Helper handles a planned range of personal, financial, identity, health, household and marketplace workflows. Security and privacy defects must be handled carefully.

## Supported versions

This repository is currently an evolving prototype and architecture workspace. No production release is declared supported. Once versioned releases exist, supported versions and security-fix windows will be published here.

## Reporting a vulnerability

Please do not publish exploitable vulnerability details, personal data, credentials, access tokens, private keys or proof-of-concept payloads in public issues or discussions.

Use GitHub's private vulnerability reporting / Security Advisories for this repository when that feature is enabled. If private reporting is unavailable, contact the repository maintainer through a private channel before disclosing technical details publicly. Do not assume a public issue is a confidential channel.

When reporting, include:
- A concise description and affected component or commit.
- Impact and realistic preconditions.
- Reproduction steps that do not expose real user data.
- Suggested mitigation, if known.
- Your preferred method for a coordinated response.

Do not test against production services, third-party providers or accounts without explicit authorisation.

## Response expectations

Reports will be triaged for validity, severity, scope and affected versions. Acknowledgement and remediation timelines are not guaranteed while the project remains an owner-led prototype. Please allow time for investigation and coordinated remediation before public disclosure.

## Security boundaries

- Never commit passwords, OTP addresses, API secrets, signing credentials, private keys or real personal records.
- Frontend variables prefixed with `VITE_` are public at build time and must never contain secrets.
- The current web prototype uses synthetic in-memory demo data and has no production authentication or backend.
- The reserved admin panel is inactive; it must not be treated as a working account or access-control system.
- Production activation requires server-side controls, independent security/privacy review and explicit owner approval.
