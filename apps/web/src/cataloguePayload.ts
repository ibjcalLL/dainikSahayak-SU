export type ServiceSearchResult = {
  module_code: string;
  display_name: string;
  lifecycle_status: string | null;
};

export type CapabilitySearchResult = {
  capability_id: string;
  display_name: string;
  lifecycle_status: string;
};

/** Canonicalise catalogue search input before it is sent to the API. */
export function normalizeCatalogueSearchTerm(value: string): string {
  if (typeof value !== "string") throw new Error("Search query must be text.");
  const normalized = value.normalize("NFC").replace(/\s+/gu, " ").trim();
  const hasUnsafeControl = Array.from(normalized).some(character => {
    const category = /\p{Cc}/u.test(character) ? "Cc"
      : /\p{Cf}/u.test(character) ? "Cf"
      : /\p{Cs}/u.test(character) ? "Cs" : "";
    // Preserve joiners needed by Indic shaping; reject other invisible controls.
    return category === "Cc" || category === "Cs"
      || (category === "Cf" && character !== "\u200c" && character !== "\u200d");
  });
  if (hasUnsafeControl) {
    throw new Error("Search query contains unsupported control characters.");
  }
  const length = Array.from(normalized).length;
  if (length < 2) throw new Error("Enter at least two characters.");
  if (length > 100) throw new Error("Search query must be 100 characters or fewer.");
  return normalized;
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

function boundedString(value: unknown, maxLength: number): value is string {
  return typeof value === "string"
    && value.trim().length > 0
    && value.length <= maxLength
    && !/[\u0000-\u001f\u007f]/.test(value);
}

/** Validate untrusted service-catalogue JSON before it reaches React rendering. */
export function parseServiceSearchPayload(payload: unknown): ServiceSearchResult[] {
  if (!isRecord(payload) || !Array.isArray(payload.results) || payload.results.length > 102) {
    throw new Error("The service catalogue returned an invalid response.");
  }

  return payload.results.map((item): ServiceSearchResult => {
    if (
      !isRecord(item)
      || !boundedString(item.module_code, 32)
      || !/^mod_\d{2,3}$/i.test(item.module_code)
      || !boundedString(item.display_name, 160)
      || !(item.lifecycle_status === null || boundedString(item.lifecycle_status, 64))
    ) {
      throw new Error("The service catalogue returned an invalid service record.");
    }
    return {
      module_code: item.module_code,
      display_name: item.display_name,
      lifecycle_status: item.lifecycle_status,
    };
  });
}

/** Validate shared-capability JSON and enforce the known 38-capability catalogue bound. */
export function parseCapabilitySearchPayload(payload: unknown): CapabilitySearchResult[] {
  if (!isRecord(payload) || !Array.isArray(payload.results) || payload.results.length > 38) {
    throw new Error("The shared-capability catalogue returned an invalid response.");
  }

  return payload.results.map((item): CapabilitySearchResult => {
    if (
      !isRecord(item)
      || !boundedString(item.capability_id, 8)
      || !/^\d{2}$/.test(item.capability_id)
      || !boundedString(item.display_name, 160)
      || !boundedString(item.lifecycle_status, 64)
    ) {
      throw new Error("The shared-capability catalogue returned an invalid capability record.");
    }
    return {
      capability_id: item.capability_id,
      display_name: item.display_name,
      lifecycle_status: item.lifecycle_status,
    };
  });
}
