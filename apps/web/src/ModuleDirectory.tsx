import { useEffect, useMemo, useState } from "react";
import { parseCapabilityDirectoryPayload, parseModuleDirectoryPayload, type DirectoryCapability, type DirectoryModule } from "./directoryPayload";
import { readDirectoryCache, writeDirectoryCache } from "./directoryCache";
import { getModuleWorkflowTarget } from "./moduleWorkflowTargets";
import IntegrationReadinessPanel from "./IntegrationReadinessPanel";

type DirectoryTab = "all" | "modules" | "capabilities";
type LifecycleFilter = "all" | "planned" | "in_development" | "implemented" | "deprecated";
type WorkspaceItem = { kind: "module"; key: string; code: string; name: string; lifecycle: string | null } |
  { kind: "capability"; key: string; code: string; name: string; lifecycle: string | null };

function lifecycleLabel(value: string | null): string {
  if (!value) return "Not classified";
  return value.replaceAll("_", " ");
}

export default function ModuleDirectory() {
  const [tab, setTab] = useState<DirectoryTab>("all");
  const [modules, setModules] = useState<DirectoryModule[]>([]);
  const [capabilities, setCapabilities] = useState<DirectoryCapability[]>([]);
  const [query, setQuery] = useState("");
  const [lifecycle, setLifecycle] = useState<LifecycleFilter>("all");
  const [selectedKey, setSelectedKey] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [cacheNotice, setCacheNotice] = useState("");

  useEffect(() => {
    let active = true;
    const controller = new AbortController();
    let cached: ReturnType<typeof readDirectoryCache> = null;
    try {
      if (typeof window !== "undefined") cached = readDirectoryCache(window.localStorage);
    } catch { /* Private browsing or storage policy may block localStorage. */ }
    if (cached) {
      setModules(cached.modules);
      setCapabilities(cached.capabilities);
      setCacheNotice("Showing a saved catalogue snapshot while refreshing. Cached entries may be out of date.");
    }
    setLoading(!cached);
    const base = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
    const request = (path: string) => fetch(`${base}${path}`, {
      signal: AbortSignal.any([controller.signal, AbortSignal.timeout(10000)]),
      headers: { Accept: "application/json" },
      credentials: "omit",
      cache: "no-store",
    }).then(async response => {
      if (!response.ok) throw new Error("Catalogue request failed");
      const declaredLength = Number(response.headers.get("content-length"));
      if (Number.isFinite(declaredLength) && declaredLength > 131072) throw new Error("Catalogue response exceeded its safety limit.");
      return response.json() as Promise<unknown>;
    });
    Promise.all([request("/api/v1/modules"), request("/api/v1/capabilities")])
      .then(([moduleData, capabilityData]) => {
        if (!active) return;
        const nextModules = parseModuleDirectoryPayload(moduleData);
        const nextCapabilities = parseCapabilityDirectoryPayload(capabilityData);
        setModules(nextModules);
        setCapabilities(nextCapabilities);
        setCacheNotice("");
        try { if (typeof window !== "undefined") writeDirectoryCache(window.localStorage, nextModules, nextCapabilities); }
        catch { /* Live catalogue remains usable without browser storage. */ }
      }).catch(() => {
        if (!active) return;
        if (cached) setCacheNotice("Offline or refresh unavailable · showing the last saved catalogue snapshot. Verify service availability before relying on an entry.");
        else setError("The catalogue could not be loaded or returned invalid data. Check the API connection and try again.");
      }).finally(() => { if (active) setLoading(false); });
    return () => { active = false; controller.abort(); };
  }, []);

  const items = useMemo<WorkspaceItem[]>(() => [
    ...modules.map(item => ({ kind: "module" as const, key: `module:${item.module_code}`, code: item.module_code, name: item.display_name, lifecycle: item.lifecycle_status })),
    ...capabilities.map(item => ({ kind: "capability" as const, key: `capability:${item.capability_id}`, code: item.capability_id, name: item.display_name, lifecycle: item.lifecycle_status })),
  ], [modules, capabilities]);
  const filteredItems = useMemo(() => {
    const term = query.trim().toLocaleLowerCase();
    return items.filter(item => (tab === "all" || (tab === "modules" ? item.kind === "module" : item.kind === "capability"))
      && (!term || item.code.toLocaleLowerCase().includes(term) || item.name.toLocaleLowerCase().includes(term))
      && (lifecycle === "all" || item.lifecycle === lifecycle));
  }, [items, tab, query, lifecycle]);
  const mountedWorkflowCount = useMemo(() => modules.filter(item => getModuleWorkflowTarget(item.module_code) !== null).length, [modules]);
  const selected = items.find(item => item.key === selectedKey) ?? null;
  const selectedWorkflow = selected?.kind === "module" ? getModuleWorkflowTarget(selected.code) : null;
  const expectedTotal = 140;
  const catalogueComplete = modules.length === 102 && capabilities.length === 38 && items.length === expectedTotal;

  return <section className="panel module-directory" aria-labelledby="module-directory-title">
    <div className="directory-hero">
      <div>
        <p className="eyebrow">SUPREME ULTRA · UNIFIED WORKSPACE</p>
        <h2 id="module-directory-title">All 140 dashboards. One workflow.</h2>
        <p>Search, filter and open shared capabilities and service modules from one workspace. Each entry shows its actual connection state.</p>
      </div>
      <span className="directory-total"><strong>{items.length}</strong><small>of 140 catalogue items</small></span>
    </div>

    <div className="directory-metrics" aria-label="Unified workspace overview">
      <article><span>All workspaces</span><strong>{items.length}<small> / 140</small></strong></article>
      <article><span>Service modules</span><strong>{modules.length}<small> / 102</small></strong></article>
      <article><span>Shared capabilities</span><strong>{capabilities.length}<small> / 38</small></strong></article>
      <article><span>Mounted module workflows</span><strong>{mountedWorkflowCount}<small> / {modules.length}</small></strong></article>
    </div>

    <div className="directory-tabs" role="group" aria-label="Unified workspace filter">
      <button type="button" aria-pressed={tab === "all"} onClick={() => { setTab("all"); setSelectedKey(""); }}>All 140 ({items.length})</button>
      <button type="button" aria-pressed={tab === "modules"} onClick={() => { setTab("modules"); setSelectedKey(""); }}>Service modules ({modules.length})</button>
      <button type="button" aria-pressed={tab === "capabilities"} onClick={() => { setTab("capabilities"); setSelectedKey(""); }}>Shared capabilities ({capabilities.length})</button>
    </div>

    <div className="directory-controls">
      <label className="directory-search-wrap" htmlFor="directory-search"><span>Search all dashboards</span>
        <input id="directory-search" className="directory-search" value={query} onChange={event => setQuery(event.target.value)} placeholder="Search name, module ID or capability ID…" maxLength={100} />
      </label>
      <label className="directory-filter-wrap" htmlFor="directory-lifecycle"><span>Lifecycle status</span>
        <select id="directory-lifecycle" value={lifecycle} onChange={event => setLifecycle(event.target.value as LifecycleFilter)}>
          <option value="all">All statuses</option><option value="planned">Planned</option><option value="in_development">In development</option><option value="implemented">Implemented (catalogue)</option><option value="deprecated">Deprecated</option>
        </select>
      </label>
      <button type="button" className="directory-reset" onClick={() => { setQuery(""); setLifecycle("all"); setSelectedKey(""); setTab("all"); }}>Reset</button>
    </div>

    {loading && <p className="demo-note" role="status">Loading both live catalogues into the unified workspace…</p>}
    {cacheNotice && <p className="demo-note" role="status">{cacheNotice}</p>}
    {error && <p className="leave-error" role="alert">{error}</p>}
    {!loading && !error && <>
      {!catalogueComplete && <p className="leave-error" role="status">Catalogue coverage is incomplete: {modules.length}/102 modules and {capabilities.length}/38 capabilities loaded. Missing entries are not silently fabricated.</p>}
      <div className="directory-results-heading"><h3>{tab === "all" ? "Unified workspace directory" : tab === "modules" ? "Service module workspaces" : "Shared capability workspaces"}</h3><span>{filteredItems.length} results</span></div>
      <div className="dashboard-card-grid">
        {filteredItems.map(item => {
          const workflowTarget = item.kind === "module" ? getModuleWorkflowTarget(item.code) : null;
          const selectedNow = selectedKey === item.key;
          return <button type="button" className={`directory-dashboard-card ${selectedNow ? "is-selected" : ""}`} key={item.key} onClick={() => setSelectedKey(selectedNow ? "" : item.key)} aria-pressed={selectedNow}>
            <span className="dashboard-card-top"><span className={item.kind === "module" ? "dashboard-card-icon" : "dashboard-card-icon capability-icon"} aria-hidden="true">{item.kind === "module" ? "▦" : "✦"}</span>
              <span className={workflowTarget ? "integration-chip is-live" : "integration-chip"}>{workflowTarget ? "UI workflow linked" : item.kind === "module" ? "Integration pending" : "Shared capability"}</span></span>
            <strong>{item.name}</strong>
            <span className="dashboard-card-meta">{item.kind === "module" ? item.code : `Capability ${item.code}`} · {lifecycleLabel(item.lifecycle)}</span>
            <span className="dashboard-card-action">{selectedNow ? "Dashboard selected" : "View workspace details →"}</span>
          </button>;
        })}
        {filteredItems.length === 0 && <p className="demo-note">No matching entries. Try another search or lifecycle filter.</p>}
      </div>
      {selected && <section className="item-dashboard" aria-live="polite" aria-labelledby="item-dashboard-title">
        <div className="item-dashboard-heading"><div><p className="eyebrow">{selected.kind === "module" ? "SERVICE MODULE WORKSPACE" : "SHARED CAPABILITY WORKSPACE"}</p><h3 id="item-dashboard-title">{selected.name}</h3><p>{selected.kind === "module" ? selected.code : `Capability ${selected.code}`}</p></div>
          <button type="button" className="dashboard-close" onClick={() => setSelectedKey("")} aria-label="Close selected dashboard">×</button></div>
        <div className="item-dashboard-facts">
          <div><span>Catalogue lifecycle</span><strong>{lifecycleLabel(selected.lifecycle)}</strong></div>
          <div><span>Workflow connection</span><strong>{selected.kind === "module" ? (selectedWorkflow ? "Existing UI entry point linked" : "No user workflow linked") : "Consumer integration not verified"}</strong></div>
          <div><span>Workspace identity</span><strong>{selected.kind === "module" ? selected.code : `SR-03 · ${selected.code}`}</strong></div>
        </div>
        {selected.kind === "module" && selectedWorkflow ? <div className="item-dashboard-action"><div><strong>Open existing user workflow</strong><p>This module has a user-facing component mounted in the application. This does not by itself prove end-to-end integration.</p></div><a className="directory-launch-button" href={selectedWorkflow}>Open service workflow <span aria-hidden="true">→</span></a></div>
          : <div className="item-dashboard-notice"><strong>{selected.kind === "module" ? "Workflow integration pending" : "Shared capability integration requires verification"}</strong><p>{selected.kind === "module" ? "This entry is visible in the unified workspace, but no mounted user workflow is evidenced. API, persistence, authorization, provider and end-to-end checks remain separate gates." : "This shared capability is discoverable here. Its runtime implementation, consuming modules, API contracts, security controls and end-to-end behaviour must be verified before it is marked integrated."}</p></div>}
      </section>}
    </>}
    <p className="demo-note">One unified directory and selection model covers both catalogues. A linked UI entry point is not proof of backend integration or formal acceptance; unavailable workflows remain non-actionable.</p>
    <IntegrationReadinessPanel />
  </section>;
}
