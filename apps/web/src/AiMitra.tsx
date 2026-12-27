import { useEffect, useRef, useState, type FormEvent } from "react";
import { parseServiceSearchPayload, type ServiceSearchResult } from "./cataloguePayload";

type Language = "English" | "বাংলা" | "Banglish" | "हिन्दी" | "Hinglish";
type Result = ServiceSearchResult;

const messages: Record<Language, { intro: string; placeholder: string; send: string; boundary: string; empty: string; help: string; noMatch: string; unavailable: string; timeout: string; matched: string }> = {
  English: { intro: "Namaste. I can help find services and explain the next safe step. Try “resume”, “loan EMI”, or a module ID.", placeholder: "Ask AI Mitra or search a service…", send: "Ask", boundary: "Deterministic prototype assistant · no external action, account access or AI model call is performed.", empty: "Enter at least two characters.", help: "Try a service name, module ID (for example mod_06), or ask for help. I can search the approved catalogue; I cannot submit applications or make payments.", noMatch: "No catalogue match. Try a shorter service name or module ID.", unavailable: "The service catalogue is currently unreachable. Please try again when online.", timeout: "The catalogue request timed out. Please try again.", matched: "Approved catalogue matches" },
  "বাংলা": { intro: "নমস্কার। আমি পরিষেবা খুঁজতে এবং পরবর্তী নিরাপদ ধাপ বুঝতে সাহায্য করতে পারি। যেমন “রিজিউম”, “লোন EMI” বা মডিউল আইডি লিখুন।", placeholder: "এআই মিত্রকে জিজ্ঞাসা করুন…", send: "জিজ্ঞাসা", boundary: "নিয়মভিত্তিক প্রোটোটাইপ সহায়ক · কোনো বাহ্যিক কাজ বা পেমেন্ট হয় না।", empty: "কমপক্ষে দুটি অক্ষর লিখুন।", help: "পরিষেবার নাম বা মডিউল আইডি লিখুন। আমি অনুমোদিত তালিকা খুঁজতে পারি; আবেদন জমা বা পেমেন্ট করতে পারি না।", noMatch: "কোনো পরিষেবা মেলেনি। সংক্ষিপ্ত নাম বা মডিউল আইডি দিয়ে চেষ্টা করুন।", unavailable: "পরিষেবা তালিকা এখন পাওয়া যাচ্ছে না। অনলাইনে আবার চেষ্টা করুন।", timeout: "অনুরোধের সময় শেষ হয়েছে। আবার চেষ্টা করুন।", matched: "অনুমোদিত তালিকার ফলাফল" },
  Banglish: { intro: "Nomoshkar. Ami service khujte ebong next safe step bujhte help korte pari. “resume”, “loan EMI” ba module ID likhun.", placeholder: "AI Mitra-ke jiggesh korun…", send: "Jiggesh", boundary: "Rule-based prototype assistant · kono external action ba payment hoy na.", empty: "Kom pokkhe 2-ti character likhun.", help: "Service name ba module ID likhun. Ami approved catalogue search korte pari; application submit ba payment korte pari na.", noMatch: "Catalogue-e match nei. Chhoto service name ba module ID diye try korun.", unavailable: "Service catalogue ekhon pawa jacche na. Online hole abar try korun.", timeout: "Request-er shomoy shesh. Abar try korun.", matched: "Approved catalogue result" },
  "हिन्दी": { intro: "नमस्ते। मैं सेवाएँ खोजने और अगला सुरक्षित कदम समझाने में मदद कर सकता हूँ। “रिज़्यूमे”, “लोन EMI” या मॉड्यूल ID लिखें।", placeholder: "एआई मित्र से पूछें…", send: "पूछें", boundary: "नियम-आधारित प्रोटोटाइप सहायक · कोई बाहरी कार्रवाई या भुगतान नहीं होता।", empty: "कम से कम दो अक्षर लिखें।", help: "सेवा का नाम या मॉड्यूल ID लिखें। मैं स्वीकृत सूची खोज सकता हूँ; आवेदन जमा या भुगतान नहीं कर सकता।", noMatch: "सूची में कोई मिलान नहीं। छोटा नाम या मॉड्यूल ID आज़माएँ।", unavailable: "सेवा सूची अभी उपलब्ध नहीं है। ऑनलाइन होने पर फिर कोशिश करें।", timeout: "अनुरोध का समय समाप्त हुआ। फिर कोशिश करें।", matched: "स्वीकृत सूची के परिणाम" },
  Hinglish: { intro: "Namaste. Main services find karne aur next safe step samjhane mein help kar sakta hoon. “resume”, “loan EMI” ya module ID likhein.", placeholder: "AI Mitra se poochhein…", send: "Poochhein", boundary: "Rule-based prototype assistant · koi external action ya payment nahi hota.", empty: "Kam se kam 2 characters likhein.", help: "Service name ya module ID likhein. Main approved catalogue search kar sakta hoon; application submit ya payment nahi kar sakta.", noMatch: "Catalogue mein match nahi mila. Chhota naam ya module ID try karein.", unavailable: "Service catalogue abhi available nahi hai. Online hone par phir try karein.", timeout: "Request ka time khatam hua. Phir try karein.", matched: "Approved catalogue results" }
};

export default function AiMitra({ language }: { language: Language }) {
  const [query, setQuery] = useState("");
  const [reply, setReply] = useState(messages[language].intro);
  const [results, setResults] = useState<Result[]>([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const activeRequest = useRef<AbortController | null>(null);
  const requestSequence = useRef(0);

  useEffect(() => () => {
    requestSequence.current += 1;
    activeRequest.current?.abort();
  }, []);

  useEffect(() => {
    activeRequest.current?.abort();
    activeRequest.current = null;
    requestSequence.current += 1;
    setBusy(false);
    setError("");
    setResults([]);
    setReply(messages[language].intro);
  }, [language]);

  function updateQuery(value: string) {
    activeRequest.current?.abort();
    activeRequest.current = null;
    requestSequence.current += 1;
    setBusy(false);
    setError("");
    setResults([]);
    setQuery(value);
  }

  async function ask(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const term = query.trim();
    const copy = messages[language];
    if (term.length < 2) { setError(copy.empty); return; }
    activeRequest.current?.abort();
    activeRequest.current = null;
    const sequence = ++requestSequence.current;
    setBusy(true); setError(""); setResults([]);
    const helpIntent = /^(help|হেল্প|সাহায্য|madad|मदद|kibhabe|how do i)\b/i.test(term);
    if (helpIntent) {
      setReply(copy.help);
      setBusy(false);
      return;
    }
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const controller = new AbortController();
      activeRequest.current = controller;
      const response = await fetch(`${baseUrl}/api/v1/search?q=${encodeURIComponent(term)}`, { signal: AbortSignal.any([controller.signal, AbortSignal.timeout(15000)]) });
      if (!response.ok) throw new Error(copy.unavailable);
      const declaredLength = Number(response.headers.get("content-length"));
      if (Number.isFinite(declaredLength) && declaredLength > 65536) throw new Error("Catalogue response exceeded its safety limit.");
      const responseBody = await response.text();
      if (responseBody.length > 65536) throw new Error("Catalogue response exceeded its safety limit.");
      let payload: unknown;
      try {
        payload = JSON.parse(responseBody);
      } catch {
        throw new Error("Catalogue response was not valid JSON.");
      }
      const matches = parseServiceSearchPayload(payload);
      if (sequence !== requestSequence.current) return;
      setResults(matches);
      setReply(matches.length ? copy.matched : copy.noMatch);
    } catch (caught) {
      if (caught instanceof Error && caught.name === "AbortError") return;
      if (caught instanceof Error && caught.name === "TimeoutError") { if (sequence === requestSequence.current) setReply(copy.timeout); return; }
      if (sequence !== requestSequence.current) return;
      setReply(copy.unavailable);
    } finally {
      if (sequence === requestSequence.current) {
        activeRequest.current = null;
        setBusy(false);
      }
    }
  }

  return <section id="ai-mitra" className="panel ai-mitra-panel" aria-labelledby="ai-mitra-title" aria-busy={busy}>
    <div className="panel-heading"><div><p className="eyebrow">DAINIK SAHAYAK AI MITRA</p><h2 id="ai-mitra-title">AI Mitra · {language}</h2></div><span className="count-pill">Prototype</span></div>
    <p className="ai-mitra-reply" role="status" aria-live="polite">{reply}</p>
    <form className="task-form" onSubmit={ask}>
      <label className="sr-only" htmlFor="ai-mitra-query">{messages[language].placeholder}</label>
      <input id="ai-mitra-query" value={query} onChange={event => updateQuery(event.target.value)} placeholder={messages[language].placeholder} maxLength={100} minLength={2} required autoComplete="off" aria-describedby="ai-mitra-boundary" />
      <button type="submit" disabled={busy || query.trim().length < 2}>{busy ? "…" : messages[language].send}</button>
    </form>
    {error && <p className="leave-error" role="alert">{error}</p>}
    {results.length > 0 && <><h3 className="search-results-heading">{messages[language].matched}</h3><ul className="service-search-results">{results.map(item => <li key={item.module_code}><div><strong>{item.display_name}</strong><small>{item.module_code}</small></div><span>{item.lifecycle_status}</span></li>)}</ul></>}
    <p className="demo-note" id="ai-mitra-boundary">{messages[language].boundary}</p>
  </section>;
}
