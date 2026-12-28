# PostgreSQL database operations baseline

- Initial database target: PostgreSQL 16 or newer.
- API persistence layer: SQLAlchemy with psycopg; the service follows FastAPI.
- Use a dedicated migration role for schema changes and a separate least-privilege runtime role.
- Runtime role must not own tables and must not have CREATE, ALTER, DROP, SUPERUSER or replication privileges.
- Apply SQL migrations in lexical order and record each migration version.
- Local Compose uses a deliberately weak placeholder password and loopback-only ports. Never use it outside local development.
- Backups, point-in-time recovery, encryption-at-rest, key management, retention, restore drills, RPO and RTO are mandatory production gates and are not configured by this scaffold.
- Do not store authentication secrets, raw identity documents, payment credentials or unrestricted personal data in audit metadata or generic JSON fields.
- Define per-module data classification, retention, deletion, lawful basis and offline handling before creating module-specific tables.
- Production connection strings and credentials must be injected by a secret manager; never commit them.

Apply all ordered migrations locally (after starting the Compose database):

```sh
for migration in db/migrations/*.sql; do
  docker compose exec -T postgres psql -U dainik_sahayak -d dainik_sahayak -v ON_ERROR_STOP=1 < "$migration"
done
```
Migration `0002_service_module_catalog.sql` registers the 102 stable module identifiers (`mod_01` through `mod_102`) without inventing display names or module-specific data policies. Those policy rows remain pending until each module's approved data classification, retention and consent requirements are reviewed.
