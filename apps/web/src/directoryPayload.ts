export type DirectoryModule = {
  module_code: string;
  display_name: string;
  lifecycle_status: string | null;
};

export type DirectoryCapability = {
  capability_id: string;
  display_name: string;
  lifecycle_status: string;
};

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function safeText(value: unknown, maximum: number): value is string {
  return typeof value === "string"
    && value.trim().length > 0
    && value.length <= maximum
    && !/[\p{Cc}\p{Cf}]/u.test(value);
}

/** Validate full module-directory responses before displaying API-controlled content. */
export function parseModuleDirectoryPayload(payload: unknown): DirectoryModule[] {
  if (!isRecord(payload) || !Array.isArray(payload.modules) || payload.modules.length > 102) {
    throw new Error("The module directory returned an invalid response.");
  }
  const seen = new Set<string>();
  return payload.modules.map((entry): DirectoryModule => {
    if (!isRecord(entry)
      || !safeText(entry.module_code, 32)
      || !/^mod_\d{2,3}$/i.test(entry.module_code)
      || !safeText(entry.display_name, 160)
      || !(entry.lifecycle_status === null || safeText(entry.lifecycle_status, 64))) {
      throw new Error("The module directory returned an invalid record.");
    }
    if (seen.has(entry.module_code)) throw new Error("The module directory returned a duplicate identifier.");
    seen.add(entry.module_code);
    return {
      module_code: entry.module_code,
      display_name: entry.display_name,
      lifecycle_status: entry.lifecycle_status,
    };
  });
}

/** Validate full capability-directory responses and enforce the fixed 38-item catalogue bound. */
export function parseCapabilityDirectoryPayload(payload: unknown): DirectoryCapability[] {
  if (!isRecord(payload) || !Array.isArray(payload.capabilities) || payload.capabilities.length > 38) {
    throw new Error("The capability directory returned an invalid response.");
  }
  const seen = new Set<string>();
  return payload.capabilities.map((entry): DirectoryCapability => {
    if (!isRecord(entry)
      || !safeText(entry.capability_id, 8)
      || !/^\d{2}$/.test(entry.capability_id)
      || !safeText(entry.display_name, 160)
      || !safeText(entry.lifecycle_status, 64)) {
      throw new Error("The capability directory returned an invalid record.");
    }
    if (seen.has(entry.capability_id)) throw new Error("The capability directory returned a duplicate identifier.");
    seen.add(entry.capability_id);
    return {
      capability_id: entry.capability_id,
      display_name: entry.display_name,
      lifecycle_status: entry.lifecycle_status,
    };
  });
}
