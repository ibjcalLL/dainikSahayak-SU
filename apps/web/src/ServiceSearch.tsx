import { useState, type FormEvent } from "react";
import { lowDataRequestInit, type NetworkProfile } from "./networkProfile";
import {
  parseCapabilitySearchPayload,
  parseServiceSearchPayload,
  type CapabilitySearchResult,
  type ServiceSearchResult,
} from "./cataloguePayload";

type SearchResult = ServiceSearchResult;
type CapabilityResult = CapabilitySearchResult;

export default function ServiceSearch({ networkProfile }: { networkProfile: NetworkProfile }) {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<SearchResult[]>([]);
  const [capabilities, setCapabilities] = useState<CapabilityResult[]>([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [searched, setSearched] = useState(false);

  async function search(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const term = query.trim();
    if (term.length < 2) {
      setError("Enter at least two characters.");
      setResults([]);
      setCapabilities([]);
      setSearched(false);
      return;
    }
    setLoading(true);
    setError("");
    setSearched(false);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      if (networkProfile.label === "offline") {
        throw new Error("You are offline. Reconnect to search the live service catalogue.");
      }
      const requestInit = lowDataRequestInit(networkProfile);
      let serviceResponse: Response;
      let capabilityResponse: Response;
      if (networkProfile.constrained) {
        // Avoid competing requests on a constrained connection.
        serviceResponse = await fetch(`${baseUrl}/api/v1/search?q=${encodeURIComponent(term)}`, requestInit);
        if (!serviceResponse.ok) throw new Error("Service search is temporarily unavailable.");
        capabilityResponse = await fetch(`${baseUrl}/api/v1/search/capabilities?q=${encodeURIComponent(term)}`, requestInit);
      } else {
        [serviceResponse, capabilityResponse] = await Promise.all([
          fetch(`${baseUrl}/api/v1/search?q=${encodeURIComponent(term)}`, requestInit),
          fetch(`${baseUrl}/api/v1/search/capabilities?q=${encodeURIComponent(term)}`, requestInit)
        ]);
      }
      if (!serviceResponse.ok || !capabilityResponse.ok) throw new Error("Catalogue search is temporarily unavailable.");
      const [servicePayload, capabilityPayload]: [unknown, unknown] = await Promise.all([
        serviceResponse.json(),
        capabilityResponse.json(),
      ]);
      setResults(parseServiceSearchPayload(servicePayload));
      setCapabilities(parseCapabilitySearchPayload(capabilityPayload));
      setSearched(true);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to connect to the service catalogue API.");
      setResults([]);
      setCapabilities([]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="panel service-search-panel" aria-labelledby="service-search-title">
      <div className="panel-heading">
        <div><p className="eyebrow">SHARED PLATFORM · CAPABILITY 13</p><h2 id="service-search-title">Search all services</h2></div>
      </div>
      <p className="leave-description">Find an approved service by its name or module ID across the service catalogue.</p>
      {networkProfile.label === "reduced-data" && <p className="demo-note" role="status">Reduced-data mode: catalogue requests are sent sequentially to limit simultaneous network activity.</p>}
      {networkProfile.label === "offline" && <p className="demo-note" role="status">Offline: live catalogue search is unavailable. Your locally stored tasks remain on this device.</p>}
      <form className="task-form" onSubmit={search}>
        <label className="sr-only" htmlFor="service-search-query">Service name or module ID</label>
        <input id="service-search-query" value={query} onChange={event => setQuery(event.target.value)} placeholder="Try “Leave Application” or “mod_10”" maxLength={100} />
        <button type="submit" disabled={loading || query.trim().length < 2}>{loading ? "Searching…" : "Search"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {searched && results.length === 0 && capabilities.length === 0 && <p className="demo-note" role="status">No matching catalogue services or capabilities found.</p>}
      {results.length > 0 && <><h3 className="search-results-heading">Services</h3><ul className="service-search-results" aria-live="polite">
        {results.map(item => <li key={item.module_code}>
          <div><strong>{item.display_name}</strong><small>{item.module_code}</small></div>
          <span>{item.lifecycle_status}</span>
        </li>)}
      </ul></>}
      {capabilities.length > 0 && <><h3 className="search-results-heading">Shared platform capabilities</h3><ul className="service-search-results" aria-live="polite">
        {capabilities.map(item => <li key={item.capability_id}>
          <div><strong>{item.display_name}</strong><small>Capability {item.capability_id}</small></div>
          <span>{item.lifecycle_status}</span>
        </li>)}
      </ul></>}
      <p className="demo-note">Search covers approved catalogue names and IDs only. It does not search personal records or perform service actions. Catalogue status does not prove implementation acceptance.</p>
    </section>
  );
}
