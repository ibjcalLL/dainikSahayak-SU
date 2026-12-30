import { useEffect, useRef, useState, type FormEvent } from "react";
import { parseServiceSearchPayload, type ServiceSearchResult } from "./cataloguePayload";
import { detectIndicScript, graphemeToPhoneme, phonemeToGrapheme } from "./indicPhonetics";
import { collectSpeechTranscript } from "./speechTranscript";
import { readBoundedResponseText } from "./boundedResponse";
import { detectSensitiveDisclosure, normalizeAssistantQuery } from "./assistantQuery";
import { getNetworkProfile, lowDataRequestInit } from "./networkProfile";
import { resolveOfflineAssistantReply } from "./offlineAssistant";
import { hasNativeSystemSpeech, nativeListen, nativeSpeak, nativeStopListening, nativeStopSpeaking } from "./systemSpeech";
import { getInterfaceLocale, getSpeechRecognitionLocale } from "./languageContract";

type Language = "English" | "বাংলা" | "Banglish" | "हिन्दी" | "Hinglish";
type Result = ServiceSearchResult;
type SpeechRecognitionAlternativeLike = { transcript: string };
type SpeechRecognitionResultLike = { 0: SpeechRecognitionAlternativeLike; isFinal: boolean };
type SpeechRecognitionEventLike = { results: ArrayLike<SpeechRecognitionResultLike> };
type SpeechRecognitionLike = {
  lang: string; interimResults: boolean; maxAlternatives: number;
  onresult: ((event: SpeechRecognitionEventLike) => void) | null;
  onerror: ((event: { error?: string }) => void) | null;
  onend: (() => void) | null;
  start(): void; stop(): void;
};
type SpeechWindow = Window & { SpeechRecognition?: new () => SpeechRecognitionLike; webkitSpeechRecognition?: new () => SpeechRecognitionLike };

const messages: Record<Language, { intro: string; placeholder: string; send: string; boundary: string; empty: string; help: string; noMatch: string; unavailable: string; timeout: string; matched: string; listen: string; stop: string; speak: string; voiceUnavailable: string; listening: string; voiceError: string; phonetic: string; phoneticNote: string }> = {
  English: { intro: "Namaste. I can help find services and explain the next safe step. Try “resume”, “loan EMI”, or a module ID.", placeholder: "Ask AI Mitra or search a service…", send: "Ask", boundary: "Prototype assistant · voice recognition and speech are provided by your device/browser; no external action, account access or AI model call is performed.", empty: "Enter at least two characters.", help: "Try a service name, module ID (for example mod_06), or ask for help. I can search the approved catalogue; I cannot submit applications or make payments.", noMatch: "No catalogue match. Try a shorter service name or module ID.", unavailable: "The service catalogue is currently unreachable. Please try again when online.", timeout: "The catalogue request timed out. Please try again.", matched: "Approved catalogue matches", listen: "🎙 Speak", stop: "Stop listening", speak: "🔊 Read reply", voiceUnavailable: "Voice input is not supported in this browser. You can still type; spoken replies may be available.", listening: "Listening… speak naturally, then pause.", voiceError: "Voice input could not start. Check microphone permission and try again.", phonetic: "Show phonetic guide", phoneticNote: "Approximate grapheme-to-phoneme guide; pronunciation varies by language and dialect." },
  "বাংলা": { intro: "নমস্কার। আমি পরিষেবা খুঁজতে এবং পরবর্তী নিরাপদ ধাপ বুঝতে সাহায্য করতে পারি।", placeholder: "এআই মিত্রকে জিজ্ঞাসা করুন…", send: "জিজ্ঞাসা", boundary: "প্রোটোটাইপ সহায়ক · ভয়েস আপনার ডিভাইস/ব্রাউজার ব্যবহার করে; কোনো বাহ্যিক কাজ বা পেমেন্ট হয় না।", empty: "কমপক্ষে দুটি অক্ষর লিখুন।", help: "পরিষেবার নাম বা মডিউল আইডি লিখুন। আমি তালিকা খুঁজতে পারি; আবেদন জমা বা পেমেন্ট করতে পারি না।", noMatch: "কোনো পরিষেবা মেলেনি। সংক্ষিপ্ত নাম দিয়ে চেষ্টা করুন।", unavailable: "পরিষেবা তালিকা এখন পাওয়া যাচ্ছে না।", timeout: "অনুরোধের সময় শেষ হয়েছে। আবার চেষ্টা করুন।", matched: "অনুমোদিত তালিকার ফলাফল", listen: "🎙 বলুন", stop: "শোনা বন্ধ", speak: "🔊 উত্তর শুনুন", voiceUnavailable: "এই ব্রাউজারে ভয়েস ইনপুট নেই। টাইপ করে ব্যবহার করুন।", listening: "শুনছি… স্বাভাবিকভাবে বলুন, তারপর একটু থামুন।", voiceError: "মাইক্রোফোন অনুমতি পরীক্ষা করে আবার চেষ্টা করুন।", phonetic: "ধ্বনিগত নির্দেশিকা", phoneticNote: "এটি আনুমানিক ধ্বনি-রূপ; ভাষা ও উপভাষা অনুযায়ী উচ্চারণ বদলায়।" },
  Banglish: { intro: "Nomoshkar. Ami service khujte ebong next safe step bujhte help korte pari.", placeholder: "AI Mitra-ke jiggesh korun…", send: "Jiggesh", boundary: "Prototype assistant · voice apnar device/browser-e chole; kono external action ba payment hoy na.", empty: "Kom pokkhe 2-ti character likhun.", help: "Service name ba module ID likhun. Ami catalogue search korte pari; application submit ba payment korte pari na.", noMatch: "Catalogue-e match nei. Chhoto naam diye try korun.", unavailable: "Service catalogue ekhon pawa jacche na.", timeout: "Request-er shomoy shesh. Abar try korun.", matched: "Approved catalogue result", listen: "🎙 Bolun", stop: "Shona bondho", speak: "🔊 Reply shunun", voiceUnavailable: "Ei browser-e voice input nei. Type korte parben.", listening: "Shunchhi… shabhabik bhabe bolun, tarpor ektu thamun.", voiceError: "Microphone permission check kore abar try korun.", phonetic: "Phonetic guide", phoneticNote: "Eta approximate sound guide; accent o dialect-e pronunciation bodlay." },
  "हिन्दी": { intro: "नमस्ते। मैं सेवाएँ खोजने और अगला सुरक्षित कदम समझाने में मदद कर सकता हूँ।", placeholder: "एआई मित्र से पूछें…", send: "पूछें", boundary: "प्रोटोटाइप सहायक · आवाज़ आपके डिवाइस/ब्राउज़र से चलती है; कोई बाहरी कार्रवाई या भुगतान नहीं होता।", empty: "कम से कम दो अक्षर लिखें।", help: "सेवा का नाम या मॉड्यूल ID लिखें। मैं सूची खोज सकता हूँ; आवेदन जमा या भुगतान नहीं कर सकता।", noMatch: "सूची में कोई मिलान नहीं। छोटा नाम आज़माएँ।", unavailable: "सेवा सूची अभी उपलब्ध नहीं है।", timeout: "अनुरोध का समय समाप्त हुआ। फिर कोशिश करें।", matched: "स्वीकृत सूची के परिणाम", listen: "🎙 बोलें", stop: "सुनना बंद करें", speak: "🔊 जवाब सुनें", voiceUnavailable: "इस ब्राउज़र में आवाज़ इनपुट उपलब्ध नहीं है। आप टाइप कर सकते हैं।", listening: "सुन रहा हूँ… सामान्य रूप से बोलें, फिर थोड़ा रुकें।", voiceError: "माइक्रोफ़ोन अनुमति जाँचकर फिर कोशिश करें।", phonetic: "ध्वन्यात्मक मार्गदर्शिका", phoneticNote: "यह अनुमानित ध्वनि-रूप है; उच्चारण भाषा और बोली के अनुसार बदलता है।" },
  Hinglish: { intro: "Namaste. Main services find karne aur next safe step samjhane mein help kar sakta hoon.", placeholder: "AI Mitra se poochhein…", send: "Poochhein", boundary: "Prototype assistant · voice aapke device/browser se chalta hai; koi external action ya payment nahi hota.", empty: "Kam se kam 2 characters likhein.", help: "Service name ya module ID likhein. Main catalogue search kar sakta hoon; application submit ya payment nahi kar sakta.", noMatch: "Catalogue mein match nahi mila. Chhota naam try karein.", unavailable: "Service catalogue abhi available nahi hai.", timeout: "Request ka time khatam hua. Phir try karein.", matched: "Approved catalogue results", listen: "🎙 Bolen", stop: "Sunna band karein", speak: "🔊 Reply sunein", voiceUnavailable: "Is browser mein voice input nahi hai. Type kar sakte hain.", listening: "Sun raha hoon… naturally boliye, phir thoda pause karein.", voiceError: "Microphone permission check karke phir try karein.", phonetic: "Phonetic guide", phoneticNote: "Yeh approximate sound guide hai; accent aur dialect se pronunciation badalta hai." }
};



export default function AiMitra({ language, mode }: { language: Language; mode: "voice" | "text" }) {
  const [query, setQuery] = useState("");
  const [reply, setReply] = useState(messages[language].intro);
  const [results, setResults] = useState<Result[]>([]);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [listening, setListening] = useState(false);
  const [voicePreview, setVoicePreview] = useState("");
  const [phoneticVisible, setPhoneticVisible] = useState(false);
  const [phonemeInput, setPhonemeInput] = useState("");
  const activeRequest = useRef<AbortController | null>(null);
  const requestSequence = useRef(0);
  const recognition = useRef<SpeechRecognitionLike | null>(null);

  useEffect(() => () => {
    requestSequence.current += 1;
    activeRequest.current?.abort();
    recognition.current?.stop();
    void nativeStopListening().catch(() => undefined);
    void nativeStopSpeaking().catch(() => undefined);
    window.speechSynthesis?.cancel();
  }, []);

  useEffect(() => {
    activeRequest.current?.abort();
    activeRequest.current = null;
    requestSequence.current += 1;
    recognition.current?.stop();
    void nativeStopListening().catch(() => undefined);
    setListening(false);
    setVoicePreview("");
    window.speechSynthesis?.cancel();
    void nativeStopSpeaking().catch(() => undefined);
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
    setPhoneticVisible(false);
    setPhonemeInput("");
  }

  async function toggleVoiceInput() {
    if (listening) {
      recognition.current?.stop();
      if (hasNativeSystemSpeech()) void nativeStopListening().catch(() => undefined);
      setListening(false);
      setVoicePreview("");
      return;
    }
    setError("");
    if (hasNativeSystemSpeech()) {
      setListening(true);
      setVoicePreview(messages[language].listening);
      try {
        const transcript = await nativeListen(getSpeechRecognitionLocale(language));
        if (transcript.trim()) { const finalText = collectSpeechTranscript([{ 0: { transcript }, isFinal: true }]).final ?? transcript.trim(); updateQuery(finalText); void ask(undefined, finalText); }
        else setError(messages[language].voiceError);
      } catch {
        setError(messages[language].voiceError);
      } finally {
        setListening(false);
        setVoicePreview("");
      }
      return;
    }
    const speechWindow = window as SpeechWindow;
    const Recognition = speechWindow.SpeechRecognition ?? speechWindow.webkitSpeechRecognition;
    if (!Recognition) { setError(messages[language].voiceUnavailable); return; }
    try {
      const instance = new Recognition();
      instance.lang = getSpeechRecognitionLocale(language);
      instance.interimResults = true;
      instance.maxAlternatives = 1;
      instance.onresult = event => {
        const { preview, final } = collectSpeechTranscript(event.results);
        if (!preview) return;
        setVoicePreview(preview);
        if (final) { updateQuery(final); setVoicePreview(""); void ask(undefined, final); }
      };
      instance.onerror = () => { setListening(false); setVoicePreview(""); recognition.current = null; setError(messages[language].voiceError); };
      instance.onend = () => { setListening(false); setVoicePreview(""); recognition.current = null; };
      recognition.current = instance;
      instance.start();
      setListening(true);
    } catch {
      setListening(false);
      recognition.current = null;
      setError(messages[language].voiceError);
    }
  }

  async function speakReply() {
    if (hasNativeSystemSpeech()) {
      try {
        const spoken = await nativeSpeak(reply, getSpeechRecognitionLocale(language));
        if (spoken) return;
      } catch {
        // Fall through to the browser speech engine when Android has no voice data.
      }
    }
    if (!("speechSynthesis" in window)) { setError(messages[language].voiceUnavailable); return; }
    window.speechSynthesis.cancel();
    const utterance = new SpeechSynthesisUtterance(reply);
    utterance.lang = getSpeechRecognitionLocale(language);
    utterance.rate = 0.94;
    utterance.pitch = 1;
    window.speechSynthesis.speak(utterance);
  }

  async function ask(event?: FormEvent<HTMLFormElement>, commandOverride?: string) {
    event?.preventDefault();
    const copy = messages[language];
    let term: string;
    try { term = normalizeAssistantQuery(commandOverride ?? query); }
    catch (caught) { setError(caught instanceof Error ? caught.message : copy.empty); return; }
    if (detectSensitiveDisclosure(term)) {
      const warning = {"English":"For your safety, do not share passwords, PINs, OTPs or card security codes. Remove the secret and ask again.","বাংলা":"আপনার নিরাপত্তার জন্য পাসওয়ার্ড, PIN, OTP বা কার্ডের নিরাপত্তা কোড দেবেন না। গোপন তথ্য মুছে আবার জিজ্ঞাসা করুন।","Banglish":"Safety-r jonno password, PIN, OTP ba card security code share korben na. Secret muche abar jiggesh korun.","हिन्दी":"आपकी सुरक्षा के लिए पासवर्ड, PIN, OTP या कार्ड सुरक्षा कोड साझा न करें। गोपनीय जानकारी हटाकर फिर पूछें।","Hinglish":"Safety ke liye password, PIN, OTP ya card security code share na karein. Secret hata kar phir poochhein."};
      setError(warning[language]);
      setReply(warning[language]);
      setResults([]);
      return;
    }
    activeRequest.current?.abort();
    activeRequest.current = null;
    const sequence = ++requestSequence.current;
    setBusy(true); setError(""); setResults([]);
    const helpIntent = /^(help|হেল্প|সাহায্য|madad|मदद|kibhabe|how do i)\b/i.test(term);
    if (helpIntent) { setReply(copy.help); setBusy(false); return; }
    try {
      const baseUrl = (import.meta.env.VITE_API_BASE_URL ?? "").replace(/\/$/, "");
      const networkProfile = getNetworkProfile();
      if (networkProfile.label === "offline") {
        setReply(resolveOfflineAssistantReply(term, language));
        return;
      }
      const controller = new AbortController();
      activeRequest.current = controller;
      const response = await fetch(`${baseUrl}/api/v1/search?q=${encodeURIComponent(term)}`, { ...lowDataRequestInit(networkProfile), signal: AbortSignal.any([controller.signal, AbortSignal.timeout(15000)]) });
      if (!response.ok) throw new Error(copy.unavailable);
      const declaredLength = Number(response.headers.get("content-length"));
      if (Number.isFinite(declaredLength) && declaredLength > 65536) throw new Error("Catalogue response exceeded its safety limit.");
      const responseBody = await readBoundedResponseText(response, 65536);
      let payload: unknown;
      try { payload = JSON.parse(responseBody); } catch { throw new Error("Catalogue response was not valid JSON."); }
      const matches = parseServiceSearchPayload(payload);
      if (sequence !== requestSequence.current) return;
      setResults(matches);
      setReply(matches.length ? copy.matched : copy.noMatch);
    } catch (caught) {
      if (caught instanceof Error && caught.name === "AbortError") return;
      if (sequence !== requestSequence.current) return;
      // A dropped connection or timed-out catalogue request should degrade to
      // the same bounded, multilingual offline guidance as an explicit offline
      // network profile. Never imply that live catalogue data was retrieved.
      if (caught instanceof Error && (caught.name === "TimeoutError" || caught instanceof TypeError)) {
        setReply(resolveOfflineAssistantReply(term, language));
        return;
      }
      setReply(copy.unavailable);
    } finally {
      if (sequence === requestSequence.current) { activeRequest.current = null; setBusy(false); }
    }
  }

  const detectedScript = detectIndicScript(query);
  const phonetic = graphemeToPhoneme(query, detectedScript);
  const reconstructedText = phonemeToGrapheme(phonemeInput, detectedScript);
  const sectionLocale = getInterfaceLocale(language);

  return <section id="ai-mitra" lang={sectionLocale} className="panel ai-mitra-panel" aria-labelledby="ai-mitra-title" aria-busy={busy}>
    <div className="panel-heading"><div><p className="eyebrow">DAINIK SAHAYAK AI MITRA</p><h2 id="ai-mitra-title">AI Mitra · {language}</h2></div><span className="count-pill">{mode === "voice" ? "Voice mode · primary" : "Text mode"}</span></div>
    <p className="ai-mitra-reply" role="status" aria-live="polite">{reply}</p>
    {mode === "voice" && <div className="voice-controls">
      <button type="button" onClick={toggleVoiceInput} aria-pressed={listening} disabled={busy}>{listening ? messages[language].stop : messages[language].listen}</button>
      <button type="button" onClick={speakReply}> {messages[language].speak}</button>
      <button type="button" onClick={() => setPhoneticVisible(value => !value)} aria-pressed={phoneticVisible} disabled={query.trim().length === 0}>{messages[language].phonetic}</button>
    </div>}
    {listening && <p className="voice-hint" role="status" aria-live="polite">{messages[language].listening}{voicePreview ? ` “${voicePreview}”` : ""}</p>}
    {phoneticVisible && <div className="phonetic-guide"><strong>{detectedScript}</strong><p className="indic-text" lang={sectionLocale}>{query}</p><p>{phonetic || "—"}</p><small>{messages[language].phoneticNote}</small><label className="phoneme-label" htmlFor="ai-mitra-phoneme-input">Phoneme sequence → script graphemes</label><input id="ai-mitra-phoneme-input" value={phonemeInput} onChange={event => setPhonemeInput(event.target.value)} placeholder="Example: k tʃ" autoComplete="off" /><p className="indic-text" lang={sectionLocale}>{reconstructedText || "—"}</p></div>}
    {mode === "text" && <form className="task-form" onSubmit={ask}>
      <label className="sr-only" htmlFor="ai-mitra-query">{messages[language].placeholder}</label>
      <input id="ai-mitra-query" className="indic-text" value={query} onChange={event => updateQuery(event.target.value)} placeholder={messages[language].placeholder} maxLength={1200} minLength={2} required autoComplete="off" aria-describedby="ai-mitra-boundary" />
      <button type="submit" disabled={busy || query.trim().length < 2}>{busy ? "…" : messages[language].send}</button>
    </form>}
    {error && <p className="leave-error" role="alert">{error}</p>}
    {results.length > 0 && <><h3 className="search-results-heading">{messages[language].matched}</h3><ul className="service-search-results">{results.map(item => <li key={item.module_code}><div><strong>{item.display_name}</strong><small>{item.module_code}</small></div><span>{item.lifecycle_status}</span></li>)}</ul></>}
    <p className="demo-note" id="ai-mitra-boundary">{messages[language].boundary}</p>
  </section>;
}
