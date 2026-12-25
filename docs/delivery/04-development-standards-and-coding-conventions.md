# Development Standards and Coding Conventions

- Status: Proposed engineering standard; refine after stack proof of concept

## 1. General principles

Prefer readable, explicit, testable code. Optimise for correctness, security and maintainability before cleverness. Keep business rules separate from UI and provider SDKs. Avoid premature abstraction.

## 2. TypeScript client standards

- Enable strict type checking.
- Avoid implicit any and unsafe type assertions.
- Validate external/API data at runtime.
- Use shared contracts where stable, while keeping server validation authoritative.
- Keep components focused and accessible.
- Handle loading, error, empty, offline and pending states explicitly.

## 3. Python backend standards

- Add type annotations to public interfaces.
- Validate request and provider payloads.
- Use parameterised database access and explicit transaction boundaries.
- Keep route handlers thin; place domain rules in service/domain layers.
- Avoid logging sensitive payloads.
- Make background jobs idempotent where possible.

## 4. API and data standards

- Maintain OpenAPI contracts.
- Use consistent error envelopes and pagination.
- Version breaking changes.
- Use stable IDs, timestamps and schema versions.
- Define migration and rollback plans.
- Never rely on client-supplied ownership or role fields without server verification.

## 5. Security standards

- Apply least privilege and secure defaults.
- No secrets in code, logs, screenshots or test fixtures.
- Review new dependencies and permissions.
- Encode output and validate untrusted input.
- Require explicit confirmation for high-impact actions.
- Record security-relevant events without collecting unnecessary content.

## 6. Code review requirements

Every change should explain purpose, scope, tests, risks and migration impact. Reviewers check correctness, security, privacy, accessibility, localisation, performance and maintainability. Large changes should be split into independently reviewable units.

## 7. Documentation

Update architecture decisions, API contracts, module specifications, operational runbooks and user-facing help when behaviour changes. Record unresolved decisions rather than silently choosing a permanent policy.

## 8. Quality gates

Formatting, lint, type checks, unit tests, contract tests and security scans should run automatically. Critical warnings must not be routinely waived. Exceptions require an owner, reason, expiry and mitigation.
