# Service module catalogue and API contract requirements

The stable module identifiers `mod_01` through `mod_102` are seeded by
`0002_service_module_catalog.sql`. Migration
`0003_stable_release_catalogue_seed.sql` fills the exact approved display names
from `docs/modules/01-master-service-module-catalogue.md`. These migrations
establish catalogue identity and names; they do not implement module workflows.

## Current repository evidence (inventory snapshot)

- 102 stable module IDs and 102 exact catalogue names are represented in the database seed.
- 102 detailed specification files exist under `docs/modules/specifications/`.
- The specification tracker records 94 modules as `Drafting` and 8 as `Functional prototype slice`; all 102 still have unassigned owners, provisional risk tiers, and pending specialist/formal approvals.
- The API currently contains 31 module-domain source files and 31 dedicated
  module test files. These are partial implementation evidence, not 31 fully
  accepted modules.
- The web application currently imports 16 module-specific UI components into
  its main application. A catalogue entry or a component does not establish a
  complete end-to-end workflow.
- `GET /api/v1/modules` is a read-only catalogue endpoint. It is not a generic
  business-operation API for all 102 modules.

The machine-readable implementation evidence snapshot is
`docs/delivery/27-stable-release-audit-matrix.json`; the consolidated 102-row
implementation/acceptance matrix is
`docs/delivery/stable-release-module-acceptance-matrix.json`. The regression
inventory check is `npm run test:stable-release-audit` from `apps/web/`.

## Catalogue fields

- `module_code`: immutable stable identifier.
- `display_name`: exact approved user-facing name seeded by migration 0003.
- `lifecycle_status`: planned, prototype, stable or deprecated.
- `api_contract_version`: increment only for reviewed contract changes.
- `offline_supported` and `online_dependency`: nullable until the module's
  network behaviour is approved.

## Required contract before implementation

For each module, approve and document:

1. Exact name, purpose, user journeys and acceptance criteria.
2. Request/response schemas, validation, pagination and error codes.
3. Authentication, role/resource ownership and consent requirements.
4. Data classification, lawful purpose, retention, deletion/export and audit policy.
5. Offline support, local storage, sync ordering, idempotency and conflict resolution.
6. Online-only providers, external permissions, failure behaviour and retry limits.
7. Accessibility, supported languages, telemetry minimisation and test fixtures.
8. Domain-specific safety, legal constraints and specialist review where applicable.

Record each approved data policy in `module_data_policies`. A module must not
be marked stable or receive real-user data until its API contract, data policy,
security tests and acceptance evidence are approved.

## Release acceptance rule

A module is accepted only when its specification is approved; its user-facing
workflow and business logic are implemented; persistence and authorisation are
verified where required; offline/online behaviour is tested; external providers
are authorised and tested or the workflow is explicitly constrained; and
unit, API, integration, UI, security, accessibility and domain acceptance
evidence is recorded. A seeded ID, source file, isolated test or UI component
alone is insufficient.

## Current boundary

Do not generate routes or tables from assumed names or unrestricted generic
JSON payloads. Add module business operations from the reviewed module
specification, with explicit ownership, schemas, policy and tests.
