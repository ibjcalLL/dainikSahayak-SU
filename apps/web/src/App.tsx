import { type FormEvent, useEffect, useMemo, useState } from "react";

type Language = "English" | "বাংলা" | "Banglish" | "हिन्दी" | "Hinglish";
type Task = { id: number; title: string; completed: boolean };

const copy: Record<Language, { greeting: string; subtitle: string; tasks: string; placeholder: string; add: string; mitra: string; helper: string }> = {
  English: { greeting: "Good day", subtitle: "Your everyday services, in one simple place.", tasks: "My tasks", placeholder: "Add a task", add: "Add task", mitra: "AI Mitra", helper: "I can guide you through services, one step at a time." },
  "বাংলা": { greeting: "শুভ দিন", subtitle: "আপনার দৈনন্দিন পরিষেবা, এক সহজ জায়গায়।", tasks: "আমার কাজ", placeholder: "একটি কাজ যোগ করুন", add: "যোগ করুন", mitra: "এআই মিত্র", helper: "আমি ধাপে ধাপে আপনাকে পরিষেবা ব্যবহারে সাহায্য করতে পারি।" },
  Banglish: { greeting: "Bhalo din", subtitle: "Daily service ek jaygay, sohoje.", tasks: "Amar kaj", placeholder: "Ekta kaj likhun", add: "Jog korun", mitra: "AI Mitra", helper: "Ami apnake step by step guide korte pari." },
  "हिन्दी": { greeting: "नमस्कार", subtitle: "आपकी रोज़मर्रा की सेवाएँ, एक ही जगह।", tasks: "मेरे काम", placeholder: "एक काम जोड़ें", add: "जोड़ें", mitra: "एआई मित्र", helper: "मैं सेवाओं के उपयोग में चरण-दर-चरण मदद कर सकता हूँ।" },
  Hinglish: { greeting: "Namaste", subtitle: "Aapki daily services, ek simple jagah par.", tasks: "Mere tasks", placeholder: "Task add karein", add: "Add karein", mitra: "AI Mitra", helper: "Main aapko step by step guide kar sakta hoon." }
};

export default function App() {
  const [language, setLanguage] = useState<Language>("English");
  const [tasks, setTasks] = useState<Task[]>([
    { id: 1, title: "Explore the Dainik Sahayak prototype", completed: false },
    { id: 2, title: "Review today's priorities", completed: true }
  ]);
  const [draft, setDraft] = useState("");
  const [online, setOnline] = useState(navigator.onLine);
  const text = copy[language];
  const languageTag: Record<Language, string> = {
    English: "en",
    "বাংলা": "bn",
    Banglish: "bn-Latn",
    "हिन्दी": "hi",
    Hinglish: "hi-Latn"
  };
  const completedCount = useMemo(() => tasks.filter((task) => task.completed).length, [tasks]);

  useEffect(() => {
    document.documentElement.lang = languageTag[language];
  }, [language]);

  useEffect(() => {
    const update = () => setOnline(navigator.onLine);
    window.addEventListener("online", update);
    window.addEventListener("offline", update);
    return () => {
      window.removeEventListener("online", update);
      window.removeEventListener("offline", update);
    };
  }, []);

  function addTask(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const title = draft.trim();
    if (!title) return;
    setTasks((current) => [...current, { id: Date.now(), title, completed: false }]);
    setDraft("");
  }

  function toggleTask(id: number) {
    setTasks((current) => current.map((task) => task.id === id ? { ...task, completed: !task.completed } : task));
  }

  return (
    <main className="app-shell" lang={languageTag[language]}>
      <header className="topbar">
        <a className="brand" href="/" aria-label="Dainik Sahayak home">
          <span className="brand-mark" aria-hidden="true">DS</span>
          <span><strong>Dainik Sahayak</strong><small>Daily Helper · Supreme Ultra</small></span>
        </a>
        <label className="language-picker">
          <span className="sr-only">Choose language</span>
          <select value={language} onChange={(event) => setLanguage(event.target.value as Language)}>
            {Object.keys(copy).map((item) => <option key={item} value={item}>{item}</option>)}
          </select>
        </label>
      </header>

      <section className="welcome">
        <div>
          <p className="eyebrow">STABLE VERSION PROTOTYPE · SYNTHETIC DEMO</p>
          <h1>{text.greeting}</h1>
          <p className="subtitle">{text.subtitle}</p>
        </div>
        <span role="status" aria-live="polite" aria-atomic="true" className={online ? "connection online" : "connection offline"}>{online ? "Online" : "Offline"}</span>
      </section>

      <section className="summary-grid" aria-label="Daily overview">
        <article className="summary-card">
          <span className="summary-label">Tasks completed</span>
          <strong aria-live="polite" aria-atomic="true">{completedCount}<small> / {tasks.length}</small></strong>
        </article>
        <article className="summary-card">
          <span className="summary-label">Platform status</span>
          <strong className="status-word">Prototype</strong>
          <small>Local demonstration</small>
        </article>
      </section>

      <section className="content-grid">
        <article className="panel tasks-panel">
          <div className="panel-heading">
            <div><p className="eyebrow">PERSONAL ORGANISER</p><h2>{text.tasks}</h2></div>
            <span className="count-pill">{tasks.length}</span>
          </div>
          <form className="task-form" onSubmit={addTask}>
            <label className="sr-only" htmlFor="task-entry">{text.placeholder}</label>
            <input id="task-entry" lang={languageTag[language]} value={draft} onChange={(event) => setDraft(event.target.value)} placeholder={text.placeholder} maxLength={120} />
            <button type="submit" disabled={!draft.trim()}>{text.add}</button>
          </form>
          <ul className="task-list">
            {tasks.map((task) => (
              <li key={task.id}>
                <label className={task.completed ? "task completed" : "task"}>
                  <input type="checkbox" checked={task.completed} onChange={() => toggleTask(task.id)} />
                  <span>{task.title}</span>
                </label>
              </li>
            ))}
          </ul>
          <p className="demo-note">Demo tasks stay in memory and reset when this page reloads. No account or personal data is collected.</p>
        </article>

        <aside className="panel mitra-panel">
          <div className="mitra-icon" aria-hidden="true">✦</div>
          <p className="eyebrow">YOUR DIGITAL COMPANION</p>
          <h2>{text.mitra}</h2>
          <p>{text.helper}</p>
          <div className="mitra-boundary">Prototype guidance only · No external actions are performed.</div>
        </aside>
      </section>

      <section className="panel admin-panel" aria-labelledby="admin-panel-title">
        <div className="panel-heading">
          <div><p className="eyebrow">RESTRICTED PLATFORM AREA</p><h2 id="admin-panel-title">Admin User Control Panel</h2></div>
          <span className="inactive-pill">Inactive</span>
        </div>
        <p className="admin-intro">Reserved admin profile for owner-controlled activation after explicit approval. This prototype does not provide admin sign-in or privileged access.</p>
        <dl className="admin-details">
          <div><dt>Admin username</dt><dd>P3@allRounder</dd></div>
          <div><dt>OTP contact</dt><dd>Configured securely on the backend only when activated</dd></div>
          <div><dt>Profile state</dt><dd>Not activated · No privileges</dd></div>
        </dl>
        <button className="admin-disabled-button" type="button" disabled aria-disabled="true">Admin login unavailable in prototype</button>
        <p className="demo-note">No password is stored in this app. OTP delivery, credential verification, account recovery, audit logging and role enforcement must be implemented on a secure backend and security-reviewed before activation. No OTP address or credential is embedded in this client.</p>
      </section>

      <footer className="footer">
        <span>App Owner: Dr. Patitpaban Pal</span>
        <span>Developed by: Owner</span>
      </footer>
    </main>
  );
}
