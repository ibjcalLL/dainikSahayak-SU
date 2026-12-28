import { useEffect, useMemo, useState } from "react";
import { parseCapabilityDirectoryPayload, parseModuleDirectoryPayload, type DirectoryCapability, type DirectoryModule } from "./directoryPayload";
import { readDirectoryCache, writeDirectoryCache } from "./directoryCache";
import { getModuleWorkflowTarget } from "./moduleWorkflowTargets";

type DirectoryTab = "modules" | "capabilities";
type LifecycleFilter = "all" | "planned" | "in_development" | "implemented" | "deprecated";

function lifecycleLabel(value: string | null): string {
  if (!value) return "Not classified";
  return value.replaceAll("_", " ");
}

export default function ModuleDirectory() {
  const [tab, setTab] = useState<DirectoryTab>("modules");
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
      if (Number.isFinite(declaredLength) && declaredLength > 131072) {
        throw new Error("Catalogue response exceeded its safety limit.");
      }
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
        try {
          if (typeof window !== "undefined") writeDirectoryCache(window.localStorage, nextModules, nextCapabilities);
        } catch { /* The live catalogue remains usable when browser storage is unavailable. */ }
      }).catch(() => {
        if (!active) return;
        if (cached) {
          setCacheNotice("Offline or refresh unavailable · showing the last saved catalogue snapshot. Verify service availability before relying on an entry.");
        } else {
          setError("The catalogue could not be loaded or returned invalid data. Check the API connection and try again.");
        }
      }).finally(() => { if (active) setLoading(false); });
    return () => { active = false; controller.abort(); };
  }, []);

  const filteredModules = useMemo(() => {
    const term = query.trim().toLocaleLowerCase();
    return modules.filter(item => {
      const matchesTerm = !term || item.module_code.toLocaleLowerCase().includes(term) || item.display_name.toLocaleLowerCase().includes(term);
      const matchesStatus = lifecycle === "all" || item.lifecycle_status === lifecycle;
      return matchesTerm && matchesStatus;
    });
  }, [modules, query, lifecycle]);

  const filteredCapabilities = useMemo(() => {
    const term = query.trim().toLocaleLowerCase();
    return capabilities.filter(item => {
      const matchesTerm = !term || item.capability_id.includes(term) || item.display_name.toLocaleLowerCase().includes(term);
      const matchesStatus = lifecycle === "all" || item.lifecycle_status === lifecycle;
      return matchesTerm && matchesStatus;
    });
  }, [capabilities, query, lifecycle]);

  const mountedWorkflowCount = useMemo(
    () => modules.filter(item => getModuleWorkflowTarget(item.module_code) !== null).length,
    [modules],
  );
  const selectedModule = tab === "modules"
    ? modules.find(item => `module:${item.module_code}` === selectedKey) ?? null
    : null;
  const selectedCapability = tab === "capabilities"
    ? capabilities.find(item => `capability:${item.capability_id}` === selectedKey) ?? null
    : null;
  const selectedWorkflow = selectedModule ? getModuleWorkflowTarget(selectedModule.module_code) : null;

  function switchTab(next: DirectoryTab) {
    setTab(next);
    setSelectedKey("");
    setLifecycle("all");
  }

  return <section className="panel module-directory" id="services" aria-labelledby="module-directory-title">
    <div className="directory-hero">
      <div>
        <p className="eyebrow">SUPREME ULTRA · CONTROL CENTRE</p>
        <h2 id="module-directory-title">All service dashboards</h2>
        <p>One place to explore service modules and shared platform capabilities.</p>
      </div>
      <span className="directory-total"><strong>{modules.length + capabilities.length}</strong><small>catalogue items</small></span>
    </div>

    <div className="directory-metrics" aria-label="Catalogue overview">
      <article><span>Service modules</span><strong>{modules.length}<small> / 102</small></strong></article>
      <article><span>Shared capabilities</span><strong>{capabilities.length}<small> / 38</small></strong></article>
      <article><span>Existing workflows</span><strong>{mountedWorkflowCount}<small> / {modules.length}</small></strong></article>
      <article><span>Not yet connected</span><strong>{Math.max(0, modules.length - mountedWorkflowCount)}</strong></article>
    </div>

    <div className="directory-tabs" role="group" aria-label="Dashboard category">
      <button type="button" aria-pressed={tab === "modules"} onClick={() => switchTab("modules")}>Service dashboards ({modules.length})</button>
      <button type="button" aria-pressed={tab === "capabilities"} onClick={() => switchTab("capabilities")}>Platform dashboards ({capabilities.length})</button>
    </div>

    <div className="directory-controls">
      <label className="directory-search-wrap" htmlFor="directory-search">
        <span>Search dashboards</span>
        <input id="directory-search" className="directory-search" value={query} onChange={event => setQuery(event.target.value)} placeholder="Search by name or ID…" maxLength={100} />
      </label>
      <label className="directory-filter-wrap" htmlFor="directory-lifecycle">
        <span>Lifecycle status</span>
        <select id="directory-lifecycle" value={lifecycle} onChange={event => setLifecycle(event.target.value as LifecycleFilter)}>
          <option value="all">All statuses</option>
          <option value="planned">Planned</option>
          <option value="in_development">In development</option>
          <option value="implemented">Implemented (catalogue)</option>
          <option value="deprecated">Deprecated</option>
        </select>
      </label>
      <button type="button" className="directory-reset" onClick={() => { setQuery(""); setLifecycle("all"); setSelectedKey(""); }}>Reset</button>
    </div>

    {loading && <p className="demo-note" role="status">Loading the live service and capability catalogues…</p>}
    {cacheNotice && <p className="demo-note" role="status">{cacheNotice}</p>}
    {error && <p className="leave-error" role="alert">{error}</p>}

    {!loading && !error && <>
      <div className="directory-results-heading">
        <h3>{tab === "modules" ? "Service workspaces" : "Shared platform workspaces"}</h3>
        <span>{tab === "modules" ? filteredModules.length : filteredCapabilities.length} results</span>
      </div>

      {tab === "modules" && <div className="dashboard-card-grid">
        {filteredModules.map(item => {
          const workflowTarget = getModuleWorkflowTarget(item.module_code);
          const key = `module:${item.module_code}`;
          return <button type="button" className={`directory-dashboard-card ${selectedKey === key ? "is-selected" : ""}`} key={item.module_code} onClick={() => setSelectedKey(key)} aria-pressed={selectedKey === key}>
            <span className="dashboard-card-top"><span className="dashboard-card-icon" aria-hidden="true">▦</span><span className={workflowTarget ? "integration-chip is-live" : "integration-chip"}>{workflowTarget ? "Workflow linked" : "Not connected"}</span></span>
            <strong>{item.display_name}</strong>
            <span className="dashboard-card-meta">{item.module_code} · {lifecycleLabel(item.lifecycle_status)}</span>
            <span className="dashboard-card-action">{selectedKey === key ? "Dashboard selected" : "Open dashboard →"}</span>
          </button>;
        })}
        {filteredModules.length === 0 && <p className="demo-note">No matching service modules. Try another search or lifecycle filter.</p>}
      </div>}

      {tab === "capabilities" && <div className="dashboard-card-grid capability-card-grid">
        {filteredCapabilities.map(item => {
          const key = `capability:${item.capability_id}`;
          return <button type="button" className={`directory-dashboard-card ${selectedKey === key ? "is-selected" : ""}`} key={item.capability_id} onClick={() => setSelectedKey(key)} aria-pressed={selectedKey === key}>
            <span className="dashboard-card-top"><span className="dashboard-card-icon capability-icon" aria-hidden="true">✦</span><span className="integration-chip">Shared service</span></span>
            <strong>{item.display_name}</strong>
            <span className="dashboard-card-meta">Capability {item.capability_id} · {lifecycleLabel(item.lifecycle_status)}</span>
            <span className="dashboard-card-action">{selectedKey === key ? "Dashboard selected" : "Open dashboard →"}</span>
          </button>;
        })}
        {filteredCapabilities.length === 0 && <p className="demo-note">No matching capabilities. Try another search or lifecycle filter.</p>}
      </div>}

      {(selectedModule || selectedCapability) && <section className="item-dashboard" aria-live="polite" aria-labelledby="item-dashboard-title">
        <div className="item-dashboard-heading">
          <div><p className="eyebrow">{selectedModule ? "SERVICE MODULE DASHBOARD" : "SHARED CAPABILITY DASHBOARD"}</p><h3 id="item-dashboard-title">{selectedModule?.display_name ?? selectedCapability?.display_name}</h3><p>{selectedModule?.module_code ?? `Capability ${selectedCapability?.capability_id}`}</p></div>
          <button type="button" className="dashboard-close" onClick={() => setSelectedKey("")} aria-label="Close selected dashboard">×</button>
        </div>
        <div className="item-dashboard-facts">
          <div><span>Catalogue lifecycle</span><strong>{lifecycleLabel(selectedModule?.lifecycle_status ?? selectedCapability?.lifecycle_status ?? null)}</strong></div>
          <div><span>Connection state</span><strong>{selectedModule ? (selectedWorkflow ? "Existing UI workflow linked" : "No user workflow linked") : "Shared capability · integration not verified"}</strong></div>
          <div><span>Dashboard identity</span><strong>{selectedModule?.module_code ?? selectedCapability?.capability_id}</strong></div>
        </div>
        {selectedModule && selectedWorkflow ? <div className="item-dashboard-action">
          <div><strong>Ready to open an existing workflow</strong><p>This module has a user-facing component mounted in the current application.</p></div>
          <a className="directory-launch-button" href={selectedWorkflow}>Open service workflow <span aria-hidden="true">→</span></a>
        </div> : <div className="item-dashboard-notice">
          <strong>{selectedModule ? "Workflow integration pending" : "Shared capability integration requires verification"}</strong>
          <p>{selectedModule
            ? "This dashboard provides catalogue and lifecycle information only. A working form, API connection, persistence path and end-to-end tests are not yet evidenced for this module. No submission action is offered."
            : "This entry identifies a shared platform capability. Its consumers, runtime implementation, API contracts, security controls and end-to-end behaviour must be verified before it can be marked integrated. Catalogue presence is not proof of completion."}</p>
        </div>}
      </section>}
    </>}

    <p className="demo-note">Lifecycle status is catalogue metadata, not formal implementation or acceptance. Dashboard cards expose only verified existing UI entry points; unavailable workflows remain clearly identified.</p>
  </section>;
}
