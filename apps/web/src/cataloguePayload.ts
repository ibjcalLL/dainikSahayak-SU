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


export type UnifiedCatalogueResult =
  | { kind: "module"; id: string; display_name: string; lifecycle_status: string }
  | { kind: "capability"; id: string; display_name: string; lifecycle_status: string };

export type CataloguePagination = {
  limit: number;
  offset: number;
  total: number;
  has_more: boolean;
  next_offset: number | null;
};

export type UnifiedCataloguePage = {
  results: UnifiedCatalogueResult[];
  pagination: CataloguePagination;
};

/** Validate the unified API contract before rendering or paging through catalogue results. */
export function parseUnifiedCataloguePayload(payload: unknown): UnifiedCataloguePage {
  if (!isRecord(payload) || !Array.isArray(payload.results) || payload.results.length > 100
    || !isRecord(payload.pagination)) {
    throw new Error("The unified catalogue returned an invalid response.");
  }
  const page = payload.pagination;
  if (!Number.isInteger(page.limit) || (page.limit as number) < 1 || (page.limit as number) > 100
    || !Number.isInteger(page.offset) || (page.offset as number) < 0 || (page.offset as number) > 1000
    || !Number.isInteger(page.total) || (page.total as number) < 0 || (page.total as number) > 140
    || typeof page.has_more !== "boolean"
    || !(page.next_offset === null || (Number.isInteger(page.next_offset)
      && (page.next_offset as number) >= 0 && (page.next_offset as number) <= 1000))) {
    throw new Error("The unified catalogue returned invalid pagination metadata.");
  }
  if (page.has_more !== (page.next_offset !== null)
    || (page.next_offset !== null && page.next_offset !== (page.offset as number) + (page.limit as number))) {
    throw new Error("The unified catalogue returned inconsistent pagination metadata.");
  }
  const results = payload.results.map((item): UnifiedCatalogueResult => {
    if (!isRecord(item) || !boundedString(item.id, 32)
      || !boundedString(item.display_name, 160)
      || !boundedString(item.lifecycle_status, 64)) {
      throw new Error("The unified catalogue returned an invalid result.");
    }
    if (item.kind === "module" && item.id.toLowerCase().startsWith("mod_")
      && item.id.slice(4).length >= 2 && item.id.slice(4).length <= 3
      && [...item.id.slice(4)].every(character => character >= "0" && character <= "9")) {
      return { kind: "module", id: item.id, display_name: item.display_name, lifecycle_status: item.lifecycle_status };
    }
    if (item.kind === "capability" && item.id.length >= 1 && item.id.length <= 2
      && [...item.id].every(character => character >= "0" && character <= "9")) {
      return { kind: "capability", id: item.id, display_name: item.display_name, lifecycle_status: item.lifecycle_status };
    }
    throw new Error("The unified catalogue returned an unsupported result kind or identifier.");
  });
  const keys = results.map(item => item.kind + ":" + item.id);
  if (new Set(keys).size !== keys.length) throw new Error("The unified catalogue returned duplicate results.");
  return {
    results,
    pagination: {
      limit: page.limit as number, offset: page.offset as number, total: page.total as number,
      has_more: page.has_more, next_offset: page.next_offset as number | null,
    },
  };
}

/** Validate bounded prefix suggestions from the unified catalogue endpoint. */
export function parseCatalogueSuggestionsPayload(payload: unknown): UnifiedCatalogueResult[] {
  if (!isRecord(payload) || !Array.isArray(payload.results) || payload.results.length > 20) {
    throw new Error("The catalogue suggestions returned an invalid response.");
  }
  return parseUnifiedCataloguePayload({
    results: payload.results,
    pagination: { limit: Math.max(1, payload.results.length), offset: 0, total: payload.results.length,
      has_more: false, next_offset: null },
  }).results;
}
