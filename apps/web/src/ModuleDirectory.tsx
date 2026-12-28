import { useEffect, useMemo, useState } from "react";
import { parseCapabilityDirectoryPayload, parseModuleDirectoryPayload, type DirectoryCapability, type DirectoryModule } from "./directoryPayload";
import { readDirectoryCache, writeDirectoryCache } from "./directoryCache";
import { getModuleWorkflowTarget } from "./moduleWorkflowTargets";

type ModuleItem = DirectoryModule;
type CapabilityItem = DirectoryCapability;

export default function ModuleDirectory() {
  const [tab, setTab] = useState<"modules" | "capabilities">("modules");
  const [modules, setModules] = useState<ModuleItem[]>([]);
  const [capabilities, setCapabilities] = useState<CapabilityItem[]>([]);
  const [query, setQuery] = useState("");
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
    return modules.filter(item => !term || item.module_code.toLocaleLowerCase().includes(term) || item.display_name.toLocaleLowerCase().includes(term));
  }, [modules, query]);
  const filteredCapabilities = useMemo(() => {
    const term = query.trim().toLocaleLowerCase();
    return capabilities.filter(item => !term || item.capability_id.includes(term) || item.display_name.toLocaleLowerCase().includes(term));
  }, [capabilities, query]);

  return <section className="panel module-directory" aria-labelledby="module-directory-title">
    <div className="panel-heading"><div><p className="eyebrow">SUPREME ULTRA · SERVICE DIRECTORY</p><h2 id="module-directory-title">Explore the platform</h2></div><span className="count-pill">{modules.length}/102 modules</span></div>
    <div className="directory-tabs" role="group" aria-label="Directory type">
      <button type="button" aria-pressed={tab === "modules"} onClick={() => setTab("modules")}>Services ({modules.length})</button>
      <button type="button" aria-pressed={tab === "capabilities"} onClick={() => setTab("capabilities")}>Platform capabilities ({capabilities.length})</button>
    </div>
    <label className="sr-only" htmlFor="directory-search">Search directory</label>
    <input id="directory-search" className="directory-search" value={query} onChange={event => setQuery(event.target.value)} placeholder="Search by name or ID…" maxLength={100} />
    {loading && <p className="demo-note" role="status">Loading approved catalogue…</p>}
    {cacheNotice && <p className="demo-note" role="status">{cacheNotice}</p>}
    {error && <p className="leave-error" role="alert">{error}</p>}
    {!loading && !error && tab === "modules" && <>
      <p className="demo-note">Approved catalogue entries are not necessarily implemented or available yet. Only services with a working workflow should be treated as operational.</p>
      <ul className="directory-list">{filteredModules.map(item => {
        const workflowTarget = getModuleWorkflowTarget(item.module_code);
        return <li key={item.module_code}>
          <div><strong>{item.display_name}</strong><small>{item.module_code}</small></div>
          <div className="directory-entry-actions">
            <span className="directory-status">{item.lifecycle_status ?? "Planned"}</span>
            {workflowTarget
              ? <a className="directory-open-link" href={workflowTarget} aria-label={`Open ${item.display_name} workflow`}>Open workflow</a>
              : <details className="directory-details">
                <summary>Availability</summary>
                <p>This catalogue entry does not yet have a connected, user-facing workflow in this build. No submission or external action is available from this entry.</p>
              </details>}
          </div>
        </li>;
      })}</ul>
      {filteredModules.length === 0 && <p className="demo-note">No matching service modules.</p>}
    </>}
    {!loading && !error && tab === "capabilities" && <>
      <p className="demo-note">Shared platform capabilities support multiple service modules; catalogue inclusion is not implementation evidence.</p>
      <ul className="directory-list">{filteredCapabilities.map(item => <li key={item.capability_id}>
        <div><strong>{item.display_name}</strong><small>Capability {item.capability_id}</small></div>
        <div className="directory-entry-actions">
          <span className="directory-status">{item.lifecycle_status}</span>
          <details className="directory-details">
            <summary>Integration notes</summary>
            <p>Shared platform capability. This directory confirms catalogue registration only; runtime integration, provider authorisation and formal acceptance are tracked separately.</p>
          </details>
        </div>
      </li>)}</ul>
      {filteredCapabilities.length === 0 && <p className="demo-note">No matching capabilities.</p>}
    </>}
  </section>;
}
