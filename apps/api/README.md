# Dainik Sahayak API foundation

This backend follows the approved **FastAPI + PostgreSQL** direction. It uses Python 3.12, FastAPI, SQLAlchemy and psycopg. The web prototype remains a separate Vite/React application.

## Current implementation boundary

Implemented:
- Environment validation using Pydantic Settings.
- FastAPI liveness, database-readiness and versioned metadata routes.
- PostgreSQL connectivity through SQLAlchemy/psycopg.
- Trusted-host validation, production database-TLS/host guards and production-only suppression of interactive API documentation.
- Core SQL migrations for account references, language/accessibility preferences, consent history, role assignments, minimised audit events, offline-sync receipts, 102 module identifiers and pending module data-policy records.
- OpenAPI contract, test suite, container and local Compose foundation.

Not implemented and not production-ready:
- User authentication, identity-provider integration, sessions, MFA, RBAC enforcement and account recovery.
- Service-module business APIs for all approved modules.
- Consent lifecycle workflows, encrypted personal-data storage, offline conflict resolution, payments or external provider integrations.
- Production secrets management, migration automation, backup/restore, monitoring and deployment.

Do not expose this service publicly or connect real user data until the missing controls have been designed, implemented and independently reviewed.

## Local development

1. Install Python 3.12 and PostgreSQL 16+.
2. Create a virtual environment.
3. Install the generated, hash-pinned development requirements with `pip install --require-hashes -r requirements-dev.txt`.
4. Apply every `db/migrations/*.sql` file in lexical order using a dedicated migration identity (the second migration seeds `mod_01`–`mod_102`).
5. Run `uvicorn dainik_sahayak_api.main:app --app-dir src --reload`.
6. Run tests with `pytest`.

Endpoints:
- `GET /health/live`
- `GET /health/ready`
- `GET /api/v1/meta`

- `GET /api/v1/modules` returns the 102 registered module identifiers and lifecycle states from the database. Display names and module-specific workflows are deliberately not fabricated; fill them from the approved module catalogue and reviewed module contracts.

## Local containers

`compose.yaml` is local-only and binds services to loopback. Start it with `docker compose up --build -d`, apply the migration using the command in [DB operations](DB_OPERATIONS.md), then check `http://127.0.0.1:8080/health/ready`. Never reuse its placeholder password.

## Module catalogue

See [module catalogue and API contract requirements](MODULE_CATALOG.md) before adding any module-specific route or data table.

## Database

Apply reviewed SQL migrations in ascending order using a dedicated migration identity. The runtime API role should not own the database or have DDL privileges. Never commit production credentials or real personal data.
- `GET /api/v1/capabilities` returns the 38 approved shared platform capability identifiers, names and lifecycle states from `shared_capability_catalog`.
- Migration `0003_stable_release_catalogue_seed.sql` fills exact names for all 102 module IDs and seeds the 38 capability records from the approved catalogues.
