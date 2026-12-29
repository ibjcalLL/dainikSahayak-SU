import { useEffect, useMemo, useState } from "react";
import { parseIntegrationReadinessPayload, type IntegrationReadinessRecord } from "./integrationReadiness";

type ReadinessFilter = "all" | "enabled" | "provider" | "blocked";

export default function IntegrationReadinessPanel() {
  const [records, setRecords] = useState<IntegrationReadinessRecord[]>([]);
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState<ReadinessFilter>("all");
  const [selectedId, setSelectedId] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [refreshKey, setRefreshKey] = useState(0);

  useEffect(() => {
    const controller = new AbortController();
    let active = true;
    setLoading(true);
    setError("");
    const base = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
    fetch(`${base}/api/v1/integrations/status`, {
      signal: AbortSignal.any([controller.signal, AbortSignal.timeout(10000)]),
      headers: { Accept: "application/json" },
      credentials: "omit",
      cache: "no-store",
    }).then(async response => {
      if (!response.ok) throw new Error("Integration readiness service is unavailable.");
      const length = Number(response.headers.get("content-length"));
      if (Number.isFinite(length) && length > 65536) throw new Error("Integration readiness response exceeded its safety limit.");
      return response.json() as Promise<unknown>;
    }).then(payload => {
      const snapshot = parseIntegrationReadinessPayload(payload);
      if (active) setRecords(snapshot.integrations);
    }).catch(() => {
      if (active) setError("Live integration status could not be verified. No provider is assumed to be connected.");
    }).finally(() => { if (active) setLoading(false); });
    return () => { active = false; controller.abort(); };
  }, [refreshKey]);

  const providerCount = records.filter(item => item.provider !== null).length;
  const enabledCount = records.filter(item => item.externalCallsEnabled).length;
  const filtered = useMemo(() => {
    const term = query.trim().toLocaleLowerCase();
    return records.filter(item => (filter === "all"
      || (filter === "enabled" && item.externalCallsEnabled)
      || (filter === "provider" && item.provider !== null)
      || (filter === "blocked" && !item.externalCallsEnabled))
      && (!term || item.integrationId.toLocaleLowerCase().includes(term)
        || item.family.toLocaleLowerCase().includes(term)
        || item.status.toLocaleLowerCase().includes(term)));
  }, [records, query, filter]);
  const selected = records.find(item => item.integrationId === selectedId) ?? null;

  return <section className="panel integration-readiness" aria-labelledby="integration-readiness-title">
    <div className="integration-heading">
      <div><p className="eyebrow">CONNECTED SERVICES · LIVE REGISTRY</p>
        <h2 id="integration-readiness-title">Integration control centre</h2>
        <p>Inspect provider selection, external-call permissions and safe fallback for every registered integration.</p></div>
      <button type="button" className="directory-reset" onClick={() => setRefreshKey(value => value + 1)} disabled={loading}>Refresh status</button>
    </div>
    <div className="integration-metrics" aria-label="Integration readiness summary">
      <article><span>Registered integrations</span><strong>{records.length}</strong></article>
      <article><span>Providers selected</span><strong>{providerCount}</strong></article>
      <article><span>External calls enabled</span><strong>{enabledCount}</strong></article>
      <article><span>Safe fallbacks</span><strong>{records.filter(item => !item.externalCallsEnabled).length}</strong></article>
    </div>
    <p className="integration-safety-note" role="note">Read-only readiness view. This dashboard does not connect providers, transmit data, initiate payments or submit government forms.</p>
    <div className="integration-controls">
      <label htmlFor="integration-search">Search integrations
        <input id="integration-search" value={query} onChange={event => setQuery(event.target.value)} maxLength={100} placeholder="Search provider family or INT ID…" /></label>
      <div className="integration-filter-group" role="group" aria-label="Filter integration status">
        {(["all", "enabled", "provider", "blocked"] as const).map(value => <button type="button" key={value} aria-pressed={filter === value} onClick={() => setFilter(value)}>{({all:"All",enabled:"Calls enabled",provider:"Provider selected",blocked:"Safe fallback"})[value]}</button>)}
      </div>
    </div>
    {loading && <p className="demo-note" role="status">Loading verified integration readiness…</p>}
    {error && <p className="leave-error" role="alert">{error} <button type="button" onClick={() => setRefreshKey(value => value + 1)}>Try again</button></p>}
    {!loading && !error && <>
      <div className="integration-record-grid">
        {filtered.map(item => <button type="button" key={item.integrationId} className={selectedId === item.integrationId ? "integration-record is-selected" : "integration-record"} aria-pressed={selectedId === item.integrationId} onClick={() => setSelectedId(current => current === item.integrationId ? "" : item.integrationId)}>
          <span className="integration-record-top"><small>{item.integrationId}</small><span className={item.externalCallsEnabled ? "integration-status is-enabled" : "integration-status"}>{item.externalCallsEnabled ? "Calls enabled" : "Fallback only"}</span></span>
          <strong>{item.family}</strong><span className="integration-provider">{item.provider ?? "No provider selected"}</span>
          <span className="integration-record-action">{selectedId === item.integrationId ? "Hide details" : "Inspect readiness →"}</span>
        </button>)}
        {filtered.length === 0 && <p className="demo-note">No integrations match this filter.</p>}
      </div>
      {selected && <div className="integration-detail" aria-live="polite">
        <div><p className="eyebrow">{selected.integrationId} · READINESS DETAIL</p><h3>{selected.family}</h3></div>
        <dl><div><dt>Registry status</dt><dd>{selected.status}</dd></div><div><dt>Provider</dt><dd>{selected.provider ?? "Not identified or authorised"}</dd></div><div><dt>External calls</dt><dd>{selected.externalCallsEnabled ? "Enabled by registry" : "Disabled"}</dd></div></dl>
        <div className="integration-fallback"><strong>Safe user-facing fallback</strong><p>{selected.safeFallback}</p></div>
      </div>}
    </>}
    <p className="demo-note">A provider being listed is not proof of eligibility, credentials, sandbox validation, production approval or successful end-to-end operation.</p>
  </section>;
}
