-- Narrow, expiring delegated access. Runtime code must validate grantor ownership
-- and re-check this row on every protected operation.
CREATE TABLE IF NOT EXISTS resource_access_grants (
  id uuid PRIMARY KEY,
  grantor_user_id uuid NOT NULL REFERENCES user_accounts(id) ON DELETE CASCADE,
  subject_user_id uuid NOT NULL REFERENCES user_accounts(id) ON DELETE CASCADE,
  resource_type text NOT NULL CHECK (resource_type ~ '^[a-z][a-z0-9_]{1,63}$'),
  resource_id text NOT NULL CHECK (length(resource_id) BETWEEN 1 AND 256),
  action_codes text[] NOT NULL
    CHECK (
      cardinality(action_codes) BETWEEN 1 AND 4
      AND action_codes <@ ARRAY['read', 'update', 'delete', 'share']::text[]
    ),
  purpose_code text NOT NULL CHECK (length(purpose_code) BETWEEN 1 AND 80),
  created_at timestamptz NOT NULL DEFAULT now(),
  expires_at timestamptz NOT NULL,
  revoked_at timestamptz,
  CHECK (expires_at > created_at),
  CHECK (revoked_at IS NULL OR revoked_at >= created_at),
  CHECK (grantor_user_id <> subject_user_id)
);

CREATE INDEX IF NOT EXISTS resource_access_grants_subject_resource_idx
  ON resource_access_grants(subject_user_id, resource_type, resource_id, expires_at)
  WHERE revoked_at IS NULL;
CREATE INDEX IF NOT EXISTS resource_access_grants_grantor_time_idx
  ON resource_access_grants(grantor_user_id, created_at DESC);

INSERT INTO schema_migrations(version)
VALUES ('0006_resource_access_grants')
ON CONFLICT (version) DO NOTHING;
