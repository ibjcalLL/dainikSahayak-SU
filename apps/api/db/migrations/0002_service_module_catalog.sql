-- Stable Release module registry foundation.
-- The 102 approved module identifiers are seeded without inventing display names,
-- module workflows, data classifications or integration decisions.

CREATE TABLE IF NOT EXISTS service_module_catalog (
  module_code text PRIMARY KEY
    CHECK (module_code ~ '^mod_[0-9]{2,3}$'),
  display_name text,
  lifecycle_status text NOT NULL DEFAULT 'planned'
    CHECK (lifecycle_status IN ('planned', 'prototype', 'stable', 'deprecated')),
  api_contract_version integer NOT NULL DEFAULT 1
    CHECK (api_contract_version > 0),
  offline_supported boolean,
  online_dependency boolean,
  created_at timestamptz NOT NULL DEFAULT now(),
  updated_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS module_data_policies (
  id uuid PRIMARY KEY,
  module_code text NOT NULL REFERENCES service_module_catalog(module_code) ON DELETE CASCADE,
  policy_version integer NOT NULL CHECK (policy_version > 0),
  purpose_code text NOT NULL,
  data_classification text NOT NULL
    CHECK (data_classification IN ('public', 'internal', 'confidential', 'restricted')),
  consent_required boolean NOT NULL,
  offline_storage_allowed boolean NOT NULL,
  retention_policy_code text NOT NULL,
  approval_status text NOT NULL DEFAULT 'pending'
    CHECK (approval_status IN ('pending', 'approved', 'rejected', 'superseded')),
  approved_at timestamptz,
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (module_code, policy_version, purpose_code),
  CHECK (
    (approval_status = 'approved' AND approved_at IS NOT NULL)
    OR (approval_status <> 'approved')
  )
);
CREATE INDEX IF NOT EXISTS module_data_policies_module_status_idx
  ON module_data_policies(module_code, approval_status);

INSERT INTO service_module_catalog(module_code)
SELECT 'mod_' || CASE WHEN module_number < 10 THEN '0' || module_number::text ELSE module_number::text END
FROM generate_series(1, 102) AS module_numbers(module_number)
ON CONFLICT (module_code) DO NOTHING;

INSERT INTO schema_migrations(version) VALUES ('0002_service_module_catalog')
ON CONFLICT (version) DO NOTHING;
