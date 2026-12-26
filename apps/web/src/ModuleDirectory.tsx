import { useEffect, useMemo, useState } from "react";

type ModuleItem = { module_code: string; display_name: string; lifecycle_status: string | null };
type CapabilityItem = { capability_id: string; display_name: string; lifecycle_status: string };

export default function ModuleDirectory() {
  const [tab, setTab] = useState<"modules" | "capabilities">("modules");
  const [modules, setModules] = useState<ModuleItem[]>([]);
  const [capabilities, setCapabilities] = useState<CapabilityItem[]>([]);
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;
    const base = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
    Promise.all([
      fetch(`${base}/api/v1/modules`).then(response => {
        if (!response.ok) throw new Error("Module catalogue unavailable");
        return response.json() as Promise<{ modules: ModuleItem[] }>;
      }),
      fetch(`${base}/api/v1/capabilities`).then(response => {
        if (!response.ok) throw new Error("Capability catalogue unavailable");
        return response.json() as Promise<{ capabilities: CapabilityItem[] }>;
      })
    ]).then(([moduleData, capabilityData]) => {
      if (!active) return;
      setModules(moduleData.modules);
      setCapabilities(capabilityData.capabilities);
    }).catch(() => {
      if (active) setError("The catalogue could not be loaded. Check the API connection and try again.");
    }).finally(() => { if (active) setLoading(false); });
    return () => { active = false; };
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
    {error && <p className="leave-error" role="alert">{error}</p>}
    {!loading && !error && tab === "modules" && <>
      <p className="demo-note">Approved catalogue entries are not necessarily implemented or available yet. Only services with a working workflow should be treated as operational.</p>
      <ul className="directory-list">{filteredModules.map(item => <li key={item.module_code}><div><strong>{item.display_name}</strong><small>{item.module_code}</small></div><span className="directory-status">{item.lifecycle_status ?? "Planned"}</span></li>)}</ul>
      {filteredModules.length === 0 && <p className="demo-note">No matching service modules.</p>}
    </>}
    {!loading && !error && tab === "capabilities" && <>
      <p className="demo-note">Shared platform capabilities support multiple service modules; catalogue inclusion is not implementation evidence.</p>
      <ul className="directory-list">{filteredCapabilities.map(item => <li key={item.capability_id}><div><strong>{item.display_name}</strong><small>Capability {item.capability_id}</small></div><span className="directory-status">{item.lifecycle_status}</span></li>)}</ul>
      {filteredCapabilities.length === 0 && <p className="demo-note">No matching capabilities.</p>}
    </>}
  </section>;
}
