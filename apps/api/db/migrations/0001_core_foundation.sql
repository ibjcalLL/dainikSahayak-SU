-- Dainik Sahayak core database foundation.
-- Apply through a controlled migration identity; runtime API credentials must not have DDL rights.
-- No passwords, access tokens, government identifiers, or raw personal documents belong in these tables.

CREATE TABLE IF NOT EXISTS schema_migrations (
  version text PRIMARY KEY,
  applied_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS user_accounts (
  id uuid PRIMARY KEY,
  identity_provider text NOT NULL,
  provider_subject text NOT NULL,
  account_status text NOT NULL DEFAULT 'active'
    CHECK (account_status IN ('active', 'suspended', 'closed')),
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (identity_provider, provider_subject)
);

CREATE TABLE IF NOT EXISTS user_preferences (
  user_id uuid PRIMARY KEY REFERENCES user_accounts(id) ON DELETE CASCADE,
  language_code text NOT NULL DEFAULT 'en'
    CHECK (language_code IN ('en', 'bn', 'hi', 'banglish', 'hinglish')),
  timezone text NOT NULL DEFAULT 'Asia/Kolkata',
  accessibility_preferences jsonb NOT NULL DEFAULT '{}'::jsonb
    CHECK (jsonb_typeof(accessibility_preferences) = 'object'),
  updated_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS consent_records (
  id uuid PRIMARY KEY,
  user_id uuid NOT NULL REFERENCES user_accounts(id) ON DELETE CASCADE,
  purpose_code text NOT NULL,
  notice_version text NOT NULL,
  decision text NOT NULL CHECK (decision IN ('granted', 'withdrawn', 'denied')),
  recorded_at timestamptz NOT NULL DEFAULT now(),
  source text NOT NULL CHECK (source IN ('app', 'web', 'support', 'system'))
);
CREATE INDEX IF NOT EXISTS consent_records_user_purpose_time_idx
  ON consent_records(user_id, purpose_code, recorded_at DESC);

CREATE TABLE IF NOT EXISTS role_assignments (
  user_id uuid NOT NULL REFERENCES user_accounts(id) ON DELETE CASCADE,
  role_code text NOT NULL CHECK (role_code IN ('user', 'support_agent', 'administrator', 'service_operator')),
  assigned_at timestamptz NOT NULL DEFAULT now(),
  assigned_by uuid REFERENCES user_accounts(id) ON DELETE SET NULL,
  PRIMARY KEY (user_id, role_code)
);

CREATE TABLE IF NOT EXISTS audit_events (
  id uuid PRIMARY KEY,
  actor_user_id uuid REFERENCES user_accounts(id) ON DELETE SET NULL,
  action_code text NOT NULL,
  target_type text NOT NULL,
  target_id text,
  outcome text NOT NULL CHECK (outcome IN ('success', 'denied', 'failure')),
  correlation_id uuid,
  occurred_at timestamptz NOT NULL DEFAULT now(),
  -- Store only reviewed, minimised metadata. Never place credentials or raw personal data here.
  metadata jsonb NOT NULL DEFAULT '{}'::jsonb
    CHECK (jsonb_typeof(metadata) = 'object')
);
CREATE INDEX IF NOT EXISTS audit_events_actor_time_idx
  ON audit_events(actor_user_id, occurred_at DESC);
CREATE INDEX IF NOT EXISTS audit_events_action_time_idx
  ON audit_events(action_code, occurred_at DESC);

CREATE TABLE IF NOT EXISTS offline_sync_receipts (
  id uuid PRIMARY KEY,
  user_id uuid NOT NULL REFERENCES user_accounts(id) ON DELETE CASCADE,
  operation_id uuid NOT NULL,
  module_code text NOT NULL,
  payload_sha256 char(64) NOT NULL CHECK (payload_sha256 ~ '^[0-9a-f]{64}$'),
  outcome text NOT NULL CHECK (outcome IN ('accepted', 'rejected', 'conflict', 'duplicate')),
  received_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (user_id, operation_id)
);
CREATE INDEX IF NOT EXISTS offline_sync_receipts_user_time_idx
  ON offline_sync_receipts(user_id, received_at DESC);

INSERT INTO schema_migrations(version) VALUES ('0001_core_foundation')
ON CONFLICT (version) DO NOTHING;
