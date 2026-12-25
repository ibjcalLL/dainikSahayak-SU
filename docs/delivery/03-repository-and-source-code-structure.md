# Repository and Source-Code Structure

- Status: Proposed structure; validate with the initial vertical slice
- Current repository work is documentation only; the following is a target structure, not a claim that application code exists

## 1. Proposed monorepo layout

```text
/
├── apps/
│   ├── android/              # Capacitor Android application shell
│   └── web/                  # Responsive web application
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── domains/
│   │   ├── integrations/
│   │   ├── workers/
│   │   └── main.py
│   └── tests/
├── packages/
│   ├── contracts/
│   ├── domain/
│   ├── api-client/
│   ├── design-tokens/
│   ├── ui/
│   ├── i18n/
│   ├── workflow-client/
│   └── sync-contract/
├── docs/
├── infra/
├── scripts/
└── .github/
    └── workflows/
```

## 2. Boundary rules

- Apps compose features and platform adapters; they should not own authoritative business rules.
- Backend domain packages own server-side business invariants and authorisation.
- Shared packages contain stable contracts, pure domain logic, design tokens or reusable UI—not server secrets.
- Integration adapters isolate provider-specific schemas and failure behaviour.
- Documentation and infrastructure definitions are versioned with code.

## 3. Module organisation

Group modules by bounded domain where it improves ownership, for example family, finance, education, agriculture, documents, health, government and marketplace. Preserve exact module IDs in catalogue metadata. Do not create a single generic CRUD layer that erases module-specific rules.

## 4. Naming and dependency rules

- Use explicit names and stable public interfaces.
- Avoid circular dependencies.
- Keep provider SDKs behind adapters.
- Do not import UI packages into backend code.
- Do not let feature modules bypass common authentication, consent, audit or workflow controls.
- Keep generated code clearly marked and reproducible.

## 5. Configuration and secrets

Commit safe examples and schemas, not real credentials. Validate environment variables at startup. Keep environment-specific configuration outside source code and secrets in approved secret management.

## 6. Evolution

Start with the smallest structure that supports the first vertical slice. Split packages or services only when ownership, scaling, security isolation or release cadence demonstrates a real need.
