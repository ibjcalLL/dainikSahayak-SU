# Service module catalogue and API contract requirements

The database migration seeds the stable identifiers `mod_01` through `mod_102` in `service_module_catalog`. This preserves module identity without fabricating display names, workflows or data-policy decisions.

## Catalogue fields

- `module_code`: immutable stable identifier.
- `display_name`: exact approved user-facing name; currently unset in the database seed.
- `lifecycle_status`: planned, prototype, stable or deprecated.
- `api_contract_version`: increment only for reviewed contract changes.
- `offline_supported` and `online_dependency`: nullable until the module's network behaviour is approved.

## Required contract before implementation

For each module, approve and document:

1. Exact name, purpose, user journeys and acceptance criteria.
2. Request/response schemas, validation, pagination and error codes.
3. Authentication, role/resource ownership and consent requirements.
4. Data classification, lawful purpose, retention, deletion/export and audit policy.
5. Offline support, encrypted local storage, sync ordering, idempotency and conflict resolution.
6. Online-only providers, external permissions, failure behaviour and retry limits.
7. Accessibility, supported languages, telemetry minimisation and test fixtures.

Record each approved data policy in `module_data_policies`. A module must not be marked stable or receive real-user data until its API contract, data policy, security tests and acceptance evidence are approved.

## Current boundary

The initial `GET /api/v1/modules` endpoint is a read-only catalogue endpoint. It does not implement business operations for the 102 modules. Those routes and tables must be added from the reviewed module catalogue, not generated from assumed names or generic unrestricted JSON payloads.
