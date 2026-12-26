-- Stable Release identity and session security foundation.
-- No raw passwords or bearer tokens are stored. Challenge delivery remains an adapter gate.

ALTER TABLE user_accounts
  ADD COLUMN IF NOT EXISTS email_address text,
  ADD COLUMN IF NOT EXISTS email_verified_at timestamptz;

CREATE UNIQUE INDEX IF NOT EXISTS user_accounts_email_lower_uq
  ON user_accounts (lower(email_address))
  WHERE email_address IS NOT NULL;

CREATE TABLE IF NOT EXISTS account_credentials (
  user_id uuid PRIMARY KEY REFERENCES user_accounts(id) ON DELETE CASCADE,
  password_hash text NOT NULL,
  password_updated_at timestamptz NOT NULL DEFAULT now(),
  failed_login_attempts integer NOT NULL DEFAULT 0 CHECK (failed_login_attempts >= 0),
  locked_until timestamptz,
  updated_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS user_sessions (
  id uuid PRIMARY KEY,
  user_id uuid NOT NULL REFERENCES user_accounts(id) ON DELETE CASCADE,
  token_sha256 char(64) NOT NULL UNIQUE CHECK (token_sha256 ~ '^[0-9a-f]{64}$'),
  created_at timestamptz NOT NULL DEFAULT now(),
  expires_at timestamptz NOT NULL,
  last_seen_at timestamptz,
  revoked_at timestamptz,
  device_label text,
  CHECK (expires_at > created_at)
);
CREATE INDEX IF NOT EXISTS user_sessions_user_expiry_idx
  ON user_sessions(user_id, expires_at DESC);
CREATE INDEX IF NOT EXISTS user_sessions_active_idx
  ON user_sessions(user_id, expires_at) WHERE revoked_at IS NULL;

CREATE TABLE IF NOT EXISTS identity_challenges (
  id uuid PRIMARY KEY,
  user_id uuid NOT NULL REFERENCES user_accounts(id) ON DELETE CASCADE,
  challenge_type text NOT NULL CHECK (challenge_type IN ('email_verification', 'password_recovery')),
  token_sha256 char(64) NOT NULL UNIQUE CHECK (token_sha256 ~ '^[0-9a-f]{64}$'),
  created_at timestamptz NOT NULL DEFAULT now(),
  expires_at timestamptz NOT NULL,
  consumed_at timestamptz,
  CHECK (expires_at > created_at)
);
CREATE INDEX IF NOT EXISTS identity_challenges_user_type_idx
  ON identity_challenges(user_id, challenge_type, expires_at DESC);

INSERT INTO schema_migrations(version) VALUES ('0004_identity_session_security')
ON CONFLICT (version) DO NOTHING;
