export type IntegrationReadinessRecord = {
  integrationId: string;
  family: string;
  provider: string | null;
  status: string;
  externalCallsEnabled: boolean;
  safeFallback: string;
};

export type IntegrationReadinessSnapshot = {
  integrations: IntegrationReadinessRecord[];
  providerSelectedCount: number;
  externallyEnabledCount: number;
  externalCallsEnabled: boolean;
};

function isRecord(value: unknown): value is Record<string, unknown> {
  return Boolean(value) && typeof value === "object" && !Array.isArray(value);
}

/** Parse the live, read-only API contract. Unknown or malformed records fail closed. */
export function parseIntegrationReadinessPayload(value: unknown): IntegrationReadinessSnapshot {
  if (!isRecord(value) || !Array.isArray(value.integrations) || value.integrations.length > 50) {
    throw new Error("Integration readiness response is invalid.");
  }
  const seen = new Set<string>();
  const integrations = value.integrations.map((entry): IntegrationReadinessRecord => {
    if (!isRecord(entry)) throw new Error("Integration readiness record is invalid.");
    const id = entry.integration_id;
    const family = entry.family;
    const provider = entry.provider;
    const status = entry.status;
    const enabled = entry.external_calls_enabled;
    const fallback = entry.safe_fallback;
    if (typeof id !== "string" || !/^INT-[0-9]{2}$/.test(id) || seen.has(id)
      || typeof family !== "string" || !family.trim()
      || !(provider === null || (typeof provider === "string" && Boolean(provider.trim())))
      || typeof status !== "string" || !status.trim()
      || typeof enabled !== "boolean"
      || typeof fallback !== "string" || !fallback.trim()) {
      throw new Error("Integration readiness record failed validation.");
    }
    seen.add(id);
    return { integrationId: id, family: family.trim(), provider, status: status.trim(),
      externalCallsEnabled: enabled, safeFallback: fallback.trim() };
  });
  const providerSelectedCount = integrations.filter(item => item.provider !== null).length;
  const externallyEnabledCount = integrations.filter(item => item.externalCallsEnabled).length;
  return {
    integrations,
    providerSelectedCount,
    externallyEnabledCount,
    externalCallsEnabled: integrations.length > 0 && externallyEnabledCount === integrations.length,
  };
}
