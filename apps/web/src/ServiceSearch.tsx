import { useState, type FormEvent } from "react";

type SearchResult = {
  module_code: string;
  display_name: string;
  lifecycle_status: string;
};

export default function ServiceSearch() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<SearchResult[]>([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [searched, setSearched] = useState(false);

  async function search(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const term = query.trim();
    if (term.length < 2) {
      setError("Enter at least two characters.");
      setResults([]);
      setSearched(false);
      return;
    }
    setLoading(true);
    setError("");
    setSearched(false);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const response = await fetch(`${baseUrl}/api/v1/search?q=${encodeURIComponent(term)}`);
      const payload = await response.json();
      if (!response.ok) throw new Error("Service search is temporarily unavailable.");
      setResults(payload.results as SearchResult[]);
      setSearched(true);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to connect to the service catalogue API.");
      setResults([]);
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
      <form className="task-form" onSubmit={search}>
        <label className="sr-only" htmlFor="service-search-query">Service name or module ID</label>
        <input id="service-search-query" value={query} onChange={event => setQuery(event.target.value)} placeholder="Try “Leave Application” or “mod_10”" maxLength={100} />
        <button type="submit" disabled={loading || query.trim().length < 2}>{loading ? "Searching…" : "Search"}</button>
      </form>
      {error && <p className="leave-error" role="alert">{error}</p>}
      {searched && results.length === 0 && <p className="demo-note" role="status">No matching catalogue services found.</p>}
      {results.length > 0 && <ul className="service-search-results" aria-live="polite">
        {results.map(item => <li key={item.module_code}>
          <div><strong>{item.display_name}</strong><small>{item.module_code}</small></div>
          <span>{item.lifecycle_status}</span>
        </li>)}
      </ul>}
      <p className="demo-note">Search covers catalogue names and IDs only. It does not search personal records or perform service actions. Service status reflects the catalogue, not full implementation acceptance.</p>
    </section>
  );
}
