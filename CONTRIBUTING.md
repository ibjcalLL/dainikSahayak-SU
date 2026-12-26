# Contributing

Thank you for helping plan and build Dainik Sahayak Supreme Ultra.

## Current phase

The repository is in WP-08 prototype implementation and Android build-readiness preparation. The current React/TypeScript client is a synthetic-data-only prototype; native Android generation, reproducible dependency installation, runtime validation and production services remain gated. Architecture decisions and specifications must be reviewed before Stable Release implementation.

## Working principles

- Keep changes focused, traceable and independently reviewable.
- Preserve approved module IDs and names. Never renumber an existing module to resolve an overlap.
- Distinguish approved planning scope from specified, implemented, tested and released functionality.
- Record material architecture decisions and their rationale.
- Prefer small pull requests; batches may contain up to 10 independent PRs where dependencies and review quality permit. Do not force a batch size.
- Update documentation when a change affects requirements, interfaces, dependencies, security or user experience.
- Do not commit secrets, private user data, production credentials, signing keys or real payment information.

## Pull requests

Every pull request should state:

1. Purpose and scope.
2. Requirements or architecture references.
3. Files and interfaces affected.
4. Security, privacy, accessibility and offline implications.
5. Tests or validation performed (or why none apply).
6. Risks, dependencies and follow-up work.

Avoid combining unrelated module changes in one PR. Use dependency-aware sequencing and run relevant checks before merging.

## Documentation conventions

- Use Markdown and descriptive headings.
- Use stable IDs for modules, capabilities, requirements and architecture decisions.
- Mark unresolved decisions as **Proposed** or **Open**.
- Mark a decision **Approved** only after explicit project approval.
- Include status, owner/role, date and related documents where useful.
- Do not invent the names or details of the original module catalogue; reconcile them against the approved master catalogue.

## Security and privacy

- Never publish credentials, API keys, tokens, private keys, personal documents or identifiable production data.
- Use environment variables and documented secret-management mechanisms for runtime configuration.
- Design least-privilege access, explicit consent, auditability and user-controlled data export/deletion.
- Report suspected vulnerabilities privately to the repository maintainer rather than publishing exploit details in an issue.

## Quality expectations

- Add or update tests with implementation changes.
- Validate language/script rendering, keyboard and assistive-technology access, and touch target sizes.
- Test offline behaviour, retries, duplicate submission protection and synchronisation conflicts where relevant.
- Do not represent an external action (payment, government submission, booking, shipment) as successful until its provider confirms it.
