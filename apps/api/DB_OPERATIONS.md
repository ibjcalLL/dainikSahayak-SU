# PostgreSQL database operations baseline

- Supported initial database target: PostgreSQL 16 or newer.
- Use a dedicated migration role for schema changes and a separate least-privilege runtime role.
- Runtime role must not own tables and must not have CREATE, ALTER, DROP, SUPERUSER or replication privileges.
- Apply SQL migrations in lexical order and record each migration version.
- Backups, point-in-time recovery, encryption-at-rest, key management, retention, restore drills, RPO and RTO are mandatory production gates and are not configured by this scaffold.
- Do not store authentication secrets, raw identity documents, payment credentials or unrestricted personal data in audit metadata or generic JSON fields.
- Define per-module data classification, retention, deletion, legal basis and offline handling before creating module-specific tables.
- Production connection strings and credentials must be injected by a secret manager; never commit them.
