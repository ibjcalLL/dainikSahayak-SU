# Dainik Sahayak API foundation

This is the first deployable backend foundation for the Supreme Ultra programme, using Node.js 24, TypeScript, Fastify and PostgreSQL.

## Current implementation boundary

Implemented:
- Environment validation with Zod.
- Security headers and conservative request rate limiting.
- Redacted request logging.
- Liveness and PostgreSQL readiness endpoints.
- Versioned API metadata endpoint.
- PostgreSQL connection pool with TLS verification when enabled.

Not implemented and not production-ready:
- User authentication, identity-provider integration, sessions, RBAC and account recovery.
- Service-module business APIs for the 102 planned modules.
- Consent lifecycle workflows, encrypted personal-data storage, offline conflict resolution, payments or external provider integrations.
- Production secrets management, migrations runner, backup/restore, monitoring and deployment.

Do not expose this service publicly or connect real user data until the missing controls have been designed, implemented and independently reviewed.

## Local development

1. Install Node.js 24.x and PostgreSQL 16+.
2. Copy `.env.example` to `.env` and set a local-only database URL.
3. Install dependencies with `npm install` once; commit the generated `package-lock.json`.
4. Run `npm run typecheck`, `npm run build`, then `npm start`.

Endpoints:
- `GET /health/live`
- `GET /health/ready`
- `GET /api/v1/meta`

## Database

Apply reviewed SQL migrations in ascending order using a dedicated migration identity. The runtime API role should not own the database or have DDL privileges. Never commit production credentials or real personal data.

## Container development

The supplied `Dockerfile` builds a multi-stage Node 24 image and runs the compiled service as the unprivileged `node` user. `compose.yaml` is a loopback-bound local development stack only.

From this directory:

```sh
docker compose up --build -d
docker compose exec -T postgres psql -U dainik_sahayak -d dainik_sahayak -v ON_ERROR_STOP=1 < db/migrations/0001_core_foundation.sql
curl http://127.0.0.1:8080/health/ready
```

The Compose password is a local-only placeholder. Never reuse it or expose this stack in production. See [deployment readiness](DEPLOYMENT_READINESS.md) before any hosted deployment.
