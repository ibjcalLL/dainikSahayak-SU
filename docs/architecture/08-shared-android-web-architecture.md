# Shared Android–Web Application Architecture

- Status: Proposed cross-client architecture baseline
- Principle: one product and shared domain contracts, with platform-appropriate presentation and adapters

## 1. Shared versus platform-specific

| Shared across clients | Platform-specific |
|---|---|
| API contracts and generated types | Android native plugins |
| Domain models and validation rules | Browser APIs and service worker |
| Module catalogue and availability rules | Native navigation and browser routing details |
| Language resources and terminology | Platform speech engines |
| Design tokens and reusable interaction patterns | Device-specific accessibility integration |
| Workflow state and confirmation policy | Local storage implementation |
| Sync protocol and conflict semantics | SQLite versus IndexedDB |
| Feature flags and entitlement rules | App signing versus web deployment |

Do not force identical UI where platform conventions differ. Consistency means coherent behaviour, terminology and trust rules.

## 2. Monorepo package proposal

Illustrative structure:
- apps/android
- apps/web
- packages/design-tokens
- packages/ui
- packages/domain
- packages/contracts
- packages/api-client
- packages/i18n
- packages/workflow-client
- packages/sync-contract
- backend/

Capacitor may wrap the shared web client for Android, but native-critical features must be tested and implemented through explicit adapters. Avoid placing all logic in a single shared UI package.

## 3. Contract-first development

- Define OpenAPI and shared schemas.
- Generate or validate client types from contracts.
- Keep server validation authoritative.
- Version breaking changes and provide compatibility windows.
- Add contract tests for both clients.

## 4. Cross-client synchronisation

- Use the same entity IDs, sync cursors, operation IDs and conflict semantics.
- Keep local persistence adapters separate while sharing sync protocol logic.
- Define ownership and last-write/conflict policies by entity type.
- Do not silently overwrite concurrent edits.
- Test edits made offline on one client and online on another.

## 5. Language and accessibility

- Share translations, terminology and language preference contracts.
- Verify Bengali and Devanagari font rendering on real devices and browsers.
- Support text-first use and optional speech.
- Test screen-reader labels and focus behaviour independently on Android and web.

## 6. Shared release controls

- Use feature flags and entitlement checks consistently.
- Keep provider credentials and secret operations server-side.
- Coordinate API compatibility with Android app review and web deployment.
- Track client version, schema version and minimum supported API version.

## 7. Architecture validation

Build a thin vertical slice on both clients: sign-in, language selection, service discovery, one offline-capable local workflow, sync and AI Mitra guidance. Use results to confirm package boundaries and the proposed cross-platform approach.
