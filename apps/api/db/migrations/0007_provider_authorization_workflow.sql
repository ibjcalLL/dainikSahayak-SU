-- Admin-controlled provider lifecycle with independent specialist approvals.
-- Runtime activation remains disabled until authenticated admin APIs are implemented.
ALTER TABLE role_assignments
  DROP CONSTRAINT IF EXISTS role_assignments_role_code_check;
ALTER TABLE role_assignments
  ADD CONSTRAINT role_assignments_role_code_check CHECK (
    role_code IN (
      'user', 'support_agent', 'administrator', 'service_operator',
      'provider_eligibility_reviewer', 'provider_legal_reviewer',
      'provider_privacy_reviewer', 'provider_security_reviewer',
      'provider_operations_reviewer'
    )
  );

CREATE TABLE IF NOT EXISTS provider_authorization_workflows (
  integration_id text PRIMARY KEY CHECK (integration_id ~ '^INT-[0-9]{2}$'),
  provider_name text NOT NULL CHECK (length(provider_name) BETWEEN 2 AND 160),
  selected_by_admin_id uuid NOT NULL REFERENCES user_accounts(id),
  workflow_status text NOT NULL DEFAULT 'candidate_identified'
    CHECK (workflow_status IN (
      'candidate_identified', 'eligibility_approved', 'sandbox_authorised',
      'security_approved', 'pilot_approved', 'production_approved',
      'suspended', 'rejected'
    )),
  external_calls_enabled boolean NOT NULL DEFAULT false,
  selected_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now(),
  production_enabled_at timestamptz,
  production_enabled_by_admin_id uuid REFERENCES user_accounts(id),
  suspended_reason text,
  CHECK (
    (external_calls_enabled = false)
    OR (workflow_status = 'production_approved' AND production_enabled_at IS NOT NULL AND production_enabled_by_admin_id = selected_by_admin_id)
  )
);

CREATE TABLE IF NOT EXISTS provider_authorization_reviews (
  id uuid PRIMARY KEY,
  integration_id text NOT NULL REFERENCES provider_authorization_workflows(integration_id) ON DELETE CASCADE,
  review_type text NOT NULL CHECK (review_type IN (
    'eligibility', 'legal', 'privacy', 'security', 'operations'
  )),
  reviewer_user_id uuid NOT NULL REFERENCES user_accounts(id),
  decision text NOT NULL CHECK (decision IN ('approved', 'rejected')),
  evidence_reference text NOT NULL CHECK (length(evidence_reference) BETWEEN 1 AND 512),
  decided_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (integration_id, review_type, reviewer_user_id)
);
CREATE INDEX IF NOT EXISTS provider_authorization_reviews_lookup_idx
  ON provider_authorization_reviews(integration_id, review_type, decided_at DESC);
CREATE INDEX IF NOT EXISTS provider_authorization_workflows_status_idx
  ON provider_authorization_workflows(workflow_status, updated_at DESC);

INSERT INTO schema_migrations(version)
VALUES ('0007_provider_authorization_workflow')
ON CONFLICT (version) DO NOTHING;
