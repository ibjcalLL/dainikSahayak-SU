import { useEffect, useRef, useState, type FormEvent } from "react";
import { lowDataRequestInit, type NetworkProfile } from "./networkProfile";
import { readBoundedResponseText } from "./boundedResponse";
import {
  normalizeCatalogueSearchTerm,
  parseUnifiedCataloguePayload,
  parseCatalogueSuggestionsPayload,
  type UnifiedCatalogueResult,
} from "./cataloguePayload";

type SearchResult = Extract<UnifiedCatalogueResult, { kind: "module" }>;
type CapabilityResult = Extract<UnifiedCatalogueResult, { kind: "capability" }>;

type SearchLanguage = "en" | "bn" | "bn-Latn" | "hi" | "hi-Latn";
const searchCopy: Record<SearchLanguage, {
  eyebrow: string; title: string; description: string; placeholder: string;
  search: string; searching: string; clear: string; offline: string;
  reduced: string; progress: string; noResults: string; services: string;
  capabilities: string; resultCount: string; boundary: string;
}> = {
  en: { eyebrow: "SHARED PLATFORM · CAPABILITY 13", title: "Search all services", description: "Find approved services by name or module ID. Enter 2–100 characters; clear to start again.", placeholder: "For example, “leave application” or “mod_10”", search: "Search", searching: "Searching…", clear: "Clear", offline: "Offline: live catalogue search is unavailable. Local tasks remain on this device.", reduced: "Reduced-data mode: requests are sent sequentially to reduce network use.", progress: "Searching the service catalogue…", noResults: "No matching service or capability was found.", services: "Services", capabilities: "Shared platform capabilities", resultCount: "Found", boundary: "Only approved catalogue names and IDs are searched. Personal records and service actions are not searched." },
  bn: { eyebrow: "শেয়ার্ড প্ল্যাটফর্ম · সক্ষমতা ১৩", title: "সব পরিষেবা খুঁজুন", description: "পরিষেবার নাম বা মডিউল আইডি দিয়ে অনুমোদিত পরিষেবা খুঁজুন। ২–১০০ অক্ষর লিখুন; নতুন করে শুরু করতে মুছুন।", placeholder: "যেমন “ছুটির আবেদন” বা “mod_10”", search: "খুঁজুন", searching: "খোঁজা হচ্ছে…", clear: "মুছুন", offline: "অফলাইন: লাইভ ক্যাটালগ অনুসন্ধান উপলভ্য নয়। স্থানীয় কাজ এই ডিভাইসেই থাকে।", reduced: "কম ডেটা মোড: নেটওয়ার্ক ব্যবহার কমাতে অনুরোধগুলি একটির পর একটি পাঠানো হয়।", progress: "পরিষেবা ক্যাটালগ খোঁজা হচ্ছে…", noResults: "কোনো মিল পাওয়া যায়নি।", services: "পরিষেবা", capabilities: "শেয়ার্ড প্ল্যাটফর্ম সক্ষমতা", resultCount: "পাওয়া গেছে", boundary: "শুধু অনুমোদিত ক্যাটালগের নাম ও আইডি খোঁজা হয়। ব্যক্তিগত তথ্য বা পরিষেবার কাজ অনুসন্ধান করা হয় না।" },
  "bn-Latn": { eyebrow: "SHARED PLATFORM · CAPABILITY 13", title: "Shob service khujun", description: "Service-er naam ba module ID diye approved service khujun. 2–100 character likhun; notun kore shuru korte clear korun.", placeholder: "Jemon “Leave Application” ba “mod_10”", search: "Search", searching: "Khonja hochhe…", clear: "Clear", offline: "Offline: live catalogue search available noy. Local task ei device-e thakbe.", reduced: "Reduced-data mode: network use komate request ek-er por ek pathano hoy.", progress: "Service catalogue khonja hochhe…", noResults: "Kono matching service ba capability paoa jayni.", services: "Services", capabilities: "Shared platform capabilities", resultCount: "Paoa gechhe", boundary: "Shudhu approved catalogue name o ID search hoy. Personal record ba service action search hoy na." },
  hi: { eyebrow: "साझा प्लेटफ़ॉर्म · क्षमता १३", title: "सभी सेवाएँ खोजें", description: "सेवा के नाम या मॉड्यूल आईडी से स्वीकृत सेवा खोजें। २–१०० अक्षर लिखें; फिर से शुरू करने के लिए साफ़ करें।", placeholder: "जैसे “अवकाश आवेदन” या “mod_10”", search: "खोजें", searching: "खोज रहे हैं…", clear: "साफ़ करें", offline: "ऑफ़लाइन: लाइव कैटलॉग खोज उपलब्ध नहीं है। स्थानीय कार्य इसी डिवाइस पर रहेंगे।", reduced: "कम-डेटा मोड: नेटवर्क गतिविधि घटाने के लिए अनुरोध क्रम से भेजे जाते हैं।", progress: "सेवा कैटलॉग खोज रहे हैं…", noResults: "कोई मेल खाती सेवा या क्षमता नहीं मिली।", services: "सेवाएँ", capabilities: "साझा प्लेटफ़ॉर्म क्षमताएँ", resultCount: "मिले", boundary: "केवल स्वीकृत कैटलॉग नाम और आईडी खोजे जाते हैं। निजी रिकॉर्ड या सेवा कार्रवाई नहीं।" },
  "hi-Latn": { eyebrow: "SHARED PLATFORM · CAPABILITY 13", title: "Sabhi services search karein", description: "Service ke naam ya module ID se approved service khojein. 2–100 character likhein; dobara shuru karne ke liye clear karein.", placeholder: "Jaise “Leave Application” ya “mod_10”", search: "Search", searching: "Search ho raha hai…", clear: "Clear", offline: "Offline: live catalogue search available nahi hai. Local tasks isi device par rahenge.", reduced: "Reduced-data mode: network activity kam karne ke liye requests kram se bheje jaate hain.", progress: "Service catalogue search ho raha hai…", noResults: "Koi matching service ya capability nahi mili.", services: "Services", capabilities: "Shared platform capabilities", resultCount: "Mile", boundary: "Sirf approved catalogue names aur IDs search hote hain. Personal records ya service actions nahi." }
};

export default function ServiceSearch({ networkProfile, language }: { networkProfile: NetworkProfile; language: SearchLanguage }) {
  const copy = searchCopy[language];
  const [query, setQuery] = useState("");
  const [lifecycleFilter, setLifecycleFilter] = useState("");
  const [kindFilter, setKindFilter] = useState("");
  const [results, setResults] = useState<SearchResult[]>([]);
  const [capabilities, setCapabilities] = useState<CapabilityResult[]>([]);
  const [suggestions, setSuggestions] = useState<UnifiedCatalogueResult[]>([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [searched, setSearched] = useState(false);
  const [pagination, setPagination] = useState<import("./cataloguePayload").CataloguePagination | null>(null);
  const [pageLoading, setPageLoading] = useState(false);
  const activeRequest = useRef<AbortController | null>(null);
  const requestSequence = useRef(0);

  useEffect(() => () => {
    requestSequence.current += 1;
    activeRequest.current?.abort();
  }, []);

  useEffect(() => {
    let term: string;
    try {
      term = normalizeCatalogueSearchTerm(query);
    } catch {
      setSuggestions([]);
      return;
    }
    if (networkProfile.label === "offline") {
      setSuggestions([]);
      return;
    }
    const controller = new AbortController();
    const timeout = window.setTimeout(async () => {
      try {
        const configuredBaseUrl = import.meta.env.VITE_API_BASE_URL ?? "";
      const baseUrl = configuredBaseUrl.endsWith("/") ? configuredBaseUrl.slice(0, -1) : configuredBaseUrl;
        const response = await fetch(
          `${baseUrl}/api/v1/catalog/suggestions?${new URLSearchParams({
            q: term, limit: "8", ...(kindFilter ? { kind: kindFilter } : {}),
          }).toString()}`,
          { ...lowDataRequestInit(networkProfile), signal: controller.signal },
        );
        if (!response.ok) throw new Error("Suggestions unavailable.");
        const responseText = await readBoundedResponseText(response, 16_384);
        const payload: unknown = JSON.parse(responseText);
        if (!controller.signal.aborted) setSuggestions(parseCatalogueSuggestionsPayload(payload));
      } catch {
        if (!controller.signal.aborted) setSuggestions([]);
      }
    }, 250);
    return () => {
      window.clearTimeout(timeout);
      controller.abort();
    };
  }, [query, kindFilter, networkProfile.label, networkProfile.constrained]);

  function updateQuery(value: string) {
    activeRequest.current?.abort();
    activeRequest.current = null;
    requestSequence.current += 1;
    setLoading(false);
    setPageLoading(false);
    setQuery(value);
    setError("");
    setResults([]);
    setCapabilities([]);
    setSearched(false);
    setPagination(null);
  }

  async function search(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    // Invalidate any earlier response even when this submission is invalid.
    activeRequest.current?.abort();
    activeRequest.current = null;
    const sequence = ++requestSequence.current;
    let term: string;
    try {
      term = normalizeCatalogueSearchTerm(query);
    } catch (caught) {
      setLoading(false);
      setError(caught instanceof Error ? caught.message : "Invalid catalogue search query.");
      setResults([]);
      setCapabilities([]);
      setSearched(false);
      return;
    }
    const controller = new AbortController();
    activeRequest.current = controller;
    setLoading(true);
    setPageLoading(false);
    setError("");
    setSearched(false);
    setResults([]);
    setCapabilities([]);
    setPagination(null);
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      if (networkProfile.label === "offline") {
        throw new Error("You are offline. Reconnect to search the live service catalogue.");
      }
      const requestInit = { ...lowDataRequestInit(networkProfile), signal: controller.signal };
      const response = await fetch(
        `${baseUrl}/api/v1/catalog/search?${new URLSearchParams({
          q: term,
          limit: "100",
          ...(lifecycleFilter ? { lifecycle_status: lifecycleFilter } : {}),
          ...(kindFilter ? { kind: kindFilter } : {}),
        }).toString()}`,
        requestInit,
      );
      if (!response.ok) throw new Error("Catalogue search is temporarily unavailable.");
      const responseText = await readBoundedResponseText(response, 65_536);
      let payload: unknown;
      try {
        payload = JSON.parse(responseText);
      } catch {
        throw new Error("The catalogue returned malformed data. Please try again.");
      }
      const page = parseUnifiedCataloguePayload(payload);
      if (sequence !== requestSequence.current) return;
      setResults(page.results.filter((item): item is SearchResult => item.kind === "module"));
      setCapabilities(page.results.filter((item): item is CapabilityResult => item.kind === "capability"));
      setPagination(page.pagination);
      setSearched(true);
    } catch (caught) {
      if (controller.signal.aborted || (caught instanceof Error && caught.name === "AbortError")) return;
      if (sequence !== requestSequence.current) return;
      setError(caught instanceof Error ? caught.message : "Unable to connect to the service catalogue API.");
      setResults([]);
      setCapabilities([]);
    } finally {
      if (sequence === requestSequence.current) {
        activeRequest.current = null;
        setLoading(false);
      }
    }
  }

  async function loadMore() {
    if (!pagination?.has_more || pagination.next_offset === null || pageLoading) return;
    let term: string;
    try {
      term = normalizeCatalogueSearchTerm(query);
    } catch {
      setError("Enter a valid search query before loading more results.");
      return;
    }
    activeRequest.current?.abort();
    const controller = new AbortController();
    activeRequest.current = controller;
    const sequence = ++requestSequence.current;
    setPageLoading(true);
    setError("");
    try {
      const configuredBaseUrl = import.meta.env.VITE_API_BASE_URL ?? "";
      const baseUrl = configuredBaseUrl.endsWith("/") ? configuredBaseUrl.slice(0, -1) : configuredBaseUrl;
      if (networkProfile.label === "offline") throw new Error("You are offline. Reconnect to load more results.");
      const params = new URLSearchParams({
        q: term, limit: String(pagination.limit), offset: String(pagination.next_offset),
        ...(lifecycleFilter ? { lifecycle_status: lifecycleFilter } : {}),
        ...(kindFilter ? { kind: kindFilter } : {}),
      });
      const response = await fetch(`${baseUrl}/api/v1/catalog/search?${params.toString()}`,
        { ...lowDataRequestInit(networkProfile), signal: controller.signal });
      if (!response.ok) throw new Error("More catalogue results are temporarily unavailable.");
      const responseText = await readBoundedResponseText(response, 65_536);
      const page = parseUnifiedCataloguePayload(JSON.parse(responseText));
      if (page.pagination.offset !== pagination.next_offset) throw new Error("The catalogue returned an unexpected page.");
      if (sequence !== requestSequence.current) return;
      setResults(current => {
        const known = new Set(current.map(item => item.id));
        return [...current, ...page.results.filter((item): item is SearchResult => item.kind === "module" && !known.has(item.id))];
      });
      setCapabilities(current => {
        const known = new Set(current.map(item => item.id));
        return [...current, ...page.results.filter((item): item is CapabilityResult => item.kind === "capability" && !known.has(item.id))];
      });
      setPagination(page.pagination);
    } catch (caught) {
      if (!controller.signal.aborted && sequence === requestSequence.current) {
        setError(caught instanceof Error ? caught.message : "Unable to load more catalogue results.");
      }
    } finally {
      if (sequence === requestSequence.current) {
        activeRequest.current = null;
        setPageLoading(false);
      }
    }
  }

  return (
    <section className="panel service-search-panel" aria-labelledby="service-search-title" aria-busy={loading}>
      <div className="panel-heading">
        <div><p className="eyebrow">{copy.eyebrow}</p><h2 id="service-search-title">{copy.title}</h2></div>
      </div>
      <p className="leave-description" id="service-search-help">{copy.description}</p>
      {networkProfile.label === "reduced-data" && <p className="demo-note" role="status">{copy.reduced}</p>}
      {networkProfile.label === "offline" && <p className="demo-note" role="status">{copy.offline}</p>}
      <form className="task-form" onSubmit={search}>
        <label className="sr-only" htmlFor="service-search-query">Service name or module ID</label>
        <input id="service-search-query" type="search" list="service-search-suggestions" required minLength={2} autoComplete="off" aria-describedby="service-search-help" value={query} onChange={event => updateQuery(event.target.value)} placeholder={copy.placeholder} maxLength={100} />
        <label className="sr-only" htmlFor="service-search-kind">Catalogue item type</label>
        <select id="service-search-kind" value={kindFilter} onChange={event => {
          setKindFilter(event.target.value);
          setResults([]); setCapabilities([]); setSearched(false); setPagination(null);
        }} aria-label="Filter by catalogue item type">
          <option value="">All types</option><option value="module">Services</option><option value="capability">Capabilities</option>
        </select>
        <label className="sr-only" htmlFor="service-search-lifecycle">Lifecycle status</label>
        <select id="service-search-lifecycle" value={lifecycleFilter} onChange={event => {
          setLifecycleFilter(event.target.value);
          setResults([]); setCapabilities([]); setSearched(false); setPagination(null);
        }} aria-label="Filter by lifecycle status">
          <option value="">All lifecycle statuses</option>
          <option value="planned">Planned</option><option value="in_development">In development</option>
          <option value="implemented">Implemented</option><option value="deprecated">Deprecated</option>
        </select>
        <datalist id="service-search-suggestions">
          {suggestions.map(item => <option key={item.kind + ":" + item.id} value={item.display_name} label={item.kind === "module" ? item.id : `Capability ${item.id}`} />)}
        </datalist>
        <button type="submit" disabled={loading || query.trim().length < 2}>{loading ? copy.searching : copy.search}</button>
        <button type="button" className="copy-draft" disabled={!query && !results.length && !capabilities.length && !error} onClick={() => updateQuery("")} aria-label={copy.clear}>{copy.clear}</button>
      </form>
      {loading && <p className="demo-note" role="status" aria-live="polite">{copy.progress}</p>}
      {error && <p className="leave-error" role="alert">{error}</p>}
      {searched && results.length === 0 && capabilities.length === 0 && <p className="demo-note" role="status">{copy.noResults}</p>}
      {searched && (results.length > 0 || capabilities.length > 0) && <p className="demo-note" role="status" aria-live="polite">{copy.resultCount} {results.length} {copy.services.toLowerCase()} · {capabilities.length} {copy.capabilities.toLowerCase()}.</p>}
      {results.length > 0 && <><h3 className="search-results-heading">{copy.services}</h3><ul className="service-search-results" aria-live="polite">
        {results.map(item => <li key={item.id}>
          <div><strong>{item.display_name}</strong><small>{item.id}</small></div>
          <span>{item.lifecycle_status}</span>
        </li>)}
      </ul></>}
      {capabilities.length > 0 && <><h3 className="search-results-heading">{copy.capabilities}</h3><ul className="service-search-results" aria-live="polite">
        {capabilities.map(item => <li key={item.id}>
          <div><strong>{item.display_name}</strong><small>Capability {item.id}</small></div>
          <span>{item.lifecycle_status}</span>
        </li>)}
      </ul></>}
      {pagination?.has_more && <button type="button" className="copy-draft" onClick={loadMore} disabled={pageLoading || loading}>
        {pageLoading ? "Loading…" : "Load more results"}
      </button>}
      <p className="demo-note">{copy.boundary}</p>
    </section>
  );
}
