import { type FormEvent, useEffect, useMemo, useState } from "react";
import LeaveApplication from "./LeaveApplication";
import LoanEmiCalculator from "./LoanEmiCalculator";
import GoldLoanEstimator from "./GoldLoanEstimator";
import SavingsEstimator from "./SavingsEstimator";
import GstProfitCalculator from "./GstProfitCalculator";
import CropInputCostCalculator from "./CropInputCostCalculator";
import MandiHarvestProfitCalculator from "./MandiHarvestProfitCalculator";
import KccApplicationDraft from "./KccApplicationDraft";
import ElectricityComplaintDraft from "./ElectricityComplaintDraft";
import RationCardMemberChangeDraft from "./RationCardMemberChangeDraft";
import CivilRegistrationLateRequest from "./CivilRegistrationLateRequest";
import CharacterDomicileDraft from "./CharacterDomicileDraft";
import NameSpellingCorrectionDraft from "./NameSpellingCorrectionDraft";
import SchoolTransferRequest from "./SchoolTransferRequest";
import FeeConcessionApplication from "./FeeConcessionApplication";
import MedicalLeaveApplication from "./MedicalLeaveApplication";
import ServiceSearch from "./ServiceSearch";
import ShopOfferBanner from "./ShopOfferBanner";
import Modules03To42Missing from "./Modules03To42Missing";
import Modules39To41 from "./Modules39To41";
import Modules43To46 from "./Modules43To46";
import Modules47To56 from "./Modules47To56";
import Modules57To102 from "./Modules57To102";
import ResumeBuilder from "./ResumeBuilder";
import AiMitra from "./AiMitra";
import { createUniqueTaskId, commitLocalTasksWithSync, readLocalTasks, readPendingSyncOperations, writeLocalTasks } from "./taskStore";
import PrivacyControls from "./PrivacyControls";
import ModuleDirectory from "./ModuleDirectory";
import BankKycUpdate from "./BankKycUpdate";
import Modules25To29 from "./Modules25To29";
import Modules30To34 from "./Modules30To34";
import { getNetworkProfile, type NetworkProfile } from "./networkProfile";
import { readDashboardPreferences, writeDashboardPreferences } from "./dashboardPreferences";
import { mergeImportedTasks } from "./localTaskMerge";
import { readCentralCommandMode, writeCentralCommandMode, type CentralCommandMode } from "./centralCommandMode";

type Language = "English" | "বাংলা" | "Banglish" | "हिन्दी" | "Hinglish";
type ServiceRegion = "domestic" | "international";
type Task = { id: number; title: string; completed: boolean };
type Copy = {
  greeting: string; subtitle: string; tasks: string; placeholder: string; add: string;
  mitra: string; helper: string; chooseLanguage: string; homeLabel: string;
  prototype: string; online: string; offline: string; dailyOverview: string;
  tasksCompleted: string; platformStatus: string; prototypeStatus: string;
  localDemo: string; organiser: string; demoTasks: string; mitraBoundary: string;
  companion: string; restrictedArea: string; adminPanel: string; inactive: string;
  adminIntro: string; adminUsername: string; otpContact: string; profileState: string;
  notActivated: string; adminUnavailable: string; adminSecurityNote: string; providerGovernance: string;
  owner: string; developer: string;
};
const copy: Record<Language, Copy> = {
  English: {
    greeting: "Good day", subtitle: "Your everyday services, in one simple place.", tasks: "My tasks",
    placeholder: "Add a task", add: "Add task", mitra: "AI Mitra", helper: "I can guide you through services, one step at a time.",
    chooseLanguage: "Choose language", homeLabel: "Dainik Sahayak home", prototype: "STABLE RELEASE PROTOTYPE · SYNTHETIC DEMO",
    online: "Online", offline: "Offline", dailyOverview: "Daily overview", tasksCompleted: "Tasks completed",
    platformStatus: "Platform status", prototypeStatus: "Prototype", localDemo: "Local demonstration",
    organiser: "PERSONAL ORGANISER", demoTasks: "Tasks are saved only in this browser on this device using local storage. They are not synced or uploaded; browser data clearing can erase them. This local store is not encrypted.",
    mitraBoundary: "Prototype guidance only · No external actions are performed.", companion: "YOUR DIGITAL COMPANION",
    restrictedArea: "RESTRICTED PLATFORM AREA", adminPanel: "Admin User Control Panel", inactive: "Inactive",
    adminIntro: "Reserved admin profile for owner-controlled activation after explicit approval. This prototype does not provide admin sign-in or privileged access.",
    adminUsername: "Admin username", otpContact: "OTP contact", profileState: "Profile state",
    notActivated: "Not activated · No privileges", adminUnavailable: "Admin login unavailable in prototype",
    adminSecurityNote: "No password is stored in this app. OTP delivery, credential verification, account recovery, audit logging and role enforcement must be implemented on a secure backend and security-reviewed before activation. No OTP address or credential is embedded in this client.",
    providerGovernance: "The administrator will select providers here. Independent eligibility, legal, privacy, security and operations approvals plus sandbox evidence are required before production access can be activated. This workflow remains inactive until admin authentication and server-side controls are approved.",
    owner: "App Owner: Dr. Patitpaban Pal", developer: "Developed by: Owner"
  },
  "বাংলা": {
    greeting: "শুভ দিন", subtitle: "আপনার দৈনন্দিন পরিষেবা, এক সহজ জায়গায়।", tasks: "আমার কাজ",
    placeholder: "একটি কাজ যোগ করুন", add: "যোগ করুন", mitra: "এআই মিত্র", helper: "আমি ধাপে ধাপে আপনাকে পরিষেবা ব্যবহারে সাহায্য করতে পারি।",
    chooseLanguage: "ভাষা নির্বাচন করুন", homeLabel: "দৈনিক সহায়ক হোম", prototype: "স্টেবল রিলিজ প্রোটোটাইপ · কৃত্রিম ডেমো",
    online: "অনলাইন", offline: "অফলাইন", dailyOverview: "দৈনিক সারাংশ", tasksCompleted: "সম্পন্ন কাজ",
    platformStatus: "প্ল্যাটফর্মের অবস্থা", prototypeStatus: "প্রোটোটাইপ", localDemo: "স্থানীয় প্রদর্শনী",
    organiser: "ব্যক্তিগত সংগঠক", demoTasks: "কাজগুলি শুধু এই ডিভাইসের ব্রাউজারে সংরক্ষিত হয়। সিঙ্ক বা আপলোড হয় না; ব্রাউজারের ডেটা মুছলে হারাতে পারে। স্থানীয় ডেটা এনক্রিপ্ট করা নয়।",
    mitraBoundary: "শুধু প্রোটোটাইপ নির্দেশনা · কোনো বাহ্যিক কাজ করা হয় না।", companion: "আপনার ডিজিটাল সঙ্গী",
    restrictedArea: "সীমাবদ্ধ প্ল্যাটফর্ম এলাকা", adminPanel: "অ্যাডমিন ব্যবহারকারী নিয়ন্ত্রণ প্যানেল", inactive: "নিষ্ক্রিয়",
    adminIntro: "স্পষ্ট অনুমোদনের পরে মালিকের নিয়ন্ত্রণে সক্রিয় করার জন্য সংরক্ষিত অ্যাডমিন প্রোফাইল। এই প্রোটোটাইপে অ্যাডমিন সাইন-ইন বা বিশেষ অধিকার নেই।",
    adminUsername: "অ্যাডমিন ব্যবহারকারীর নাম", otpContact: "ওটিপি যোগাযোগ", profileState: "প্রোফাইলের অবস্থা",
    notActivated: "সক্রিয় নয় · কোনো বিশেষ অধিকার নেই", adminUnavailable: "প্রোটোটাইপে অ্যাডমিন লগইন উপলভ্য নয়",
    adminSecurityNote: "এই অ্যাপে কোনো পাসওয়ার্ড সংরক্ষিত হয় না। সক্রিয় করার আগে নিরাপদ ব্যাকএন্ডে ওটিপি পাঠানো, পরিচয় যাচাই, অ্যাকাউন্ট পুনরুদ্ধার, অডিট লগ এবং ভূমিকা নিয়ন্ত্রণ বাস্তবায়ন ও নিরাপত্তা পর্যালোচনা করতে হবে। এই ক্লায়েন্টে কোনো ওটিপি ঠিকানা বা পরিচয়পত্র রাখা হয়নি।",
    providerGovernance: "প্রশাসক এখানে পরিষেবা প্রদানকারী নির্বাচন করবেন। স্বাধীন যোগ্যতা, আইনি, গোপনীয়তা, নিরাপত্তা ও পরিচালনাগত অনুমোদন এবং স্যান্ডবক্সের প্রমাণের পরেই প্রোডাকশন সংযোগ চালু হবে। অ্যাডমিন পরিচয় যাচাই ও সার্ভার নিয়ন্ত্রণ অনুমোদিত না হওয়া পর্যন্ত এই সুবিধা নিষ্ক্রিয় থাকবে.",
    owner: "অ্যাপের মালিক: ডাঃ পতিতপাবন পাল", developer: "নির্মাতা: মালিক"
  },
  Banglish: {
    greeting: "Bhalo din", subtitle: "Daily service ek jaygay, sohoje.", tasks: "Amar kaj",
    placeholder: "Ekta kaj likhun", add: "Jog korun", mitra: "AI Mitra", helper: "Ami apnake step by step service use korte guide korte pari.",
    chooseLanguage: "Language bachhun", homeLabel: "Dainik Sahayak home", prototype: "STABLE RELEASE PROTOTYPE · SYNTHETIC DEMO",
    online: "Online", offline: "Offline", dailyOverview: "Diner overview", tasksCompleted: "Shesh hoyeche emon kaj",
    platformStatus: "Platform status", prototypeStatus: "Prototype", localDemo: "Local demo",
    organiser: "PERSONAL ORGANISER", demoTasks: "Task ei device-er browser-e save hoy. Sync ba upload hoy na; browser data clear korle muche jete pare. Local data encrypted noy.",
    mitraBoundary: "Shudhu prototype guidance · kono external action hoy na.", companion: "YOUR DIGITAL COMPANION",
    restrictedArea: "RESTRICTED PLATFORM AREA", adminPanel: "Admin User Control Panel", inactive: "Inactive",
    adminIntro: "Explicit approval-er por owner-er control-e activate korar jonno reserved admin profile. Ei prototype-e admin sign-in ba privileged access nei.",
    adminUsername: "Admin username", otpContact: "OTP contact", profileState: "Profile status",
    notActivated: "Activate hoyni · kono privilege nei", adminUnavailable: "Prototype-e admin login available noy",
    adminSecurityNote: "Ei app-e password store hoy na. Activate korar age secure backend-e OTP delivery, credential verification, account recovery, audit log ebong role enforcement implement o security review korte hobe. Ei client-e kono OTP address ba credential nei.",
    providerGovernance: "Admin ekhane provider select korben. Independent eligibility, legal, privacy, security o operations approval ebong sandbox proof-er por production access activate hobe. Admin authentication o server-side control approve na howa porjonto ei workflow inactive thakbe.",
    owner: "App Owner: Dr. Patitpaban Pal", developer: "Developed by: Owner"
  },
  "हिन्दी": {
    greeting: "नमस्कार", subtitle: "आपकी रोज़मर्रा की सेवाएँ, एक ही जगह।", tasks: "मेरे काम",
    placeholder: "एक काम जोड़ें", add: "जोड़ें", mitra: "एआई मित्र", helper: "मैं सेवाओं के उपयोग में चरण-दर-चरण मदद कर सकता हूँ।",
    chooseLanguage: "भाषा चुनें", homeLabel: "दैनिक सहायक होम", prototype: "स्टेबल रिलीज़ प्रोटोटाइप · कृत्रिम डेमो",
    online: "ऑनलाइन", offline: "ऑफ़लाइन", dailyOverview: "दैनिक सारांश", tasksCompleted: "पूरे किए गए काम",
    platformStatus: "प्लेटफ़ॉर्म की स्थिति", prototypeStatus: "प्रोटोटाइप", localDemo: "स्थानीय प्रदर्शन",
    organiser: "व्यक्तिगत आयोजक", demoTasks: "कार्य केवल इसी डिवाइस के ब्राउज़र में सहेजे जाते हैं। सिंक या अपलोड नहीं होते; ब्राउज़र डेटा मिटाने पर हट सकते हैं। स्थानीय डेटा एन्क्रिप्टेड नहीं है।",
    mitraBoundary: "केवल प्रोटोटाइप मार्गदर्शन · कोई बाहरी कार्रवाई नहीं होती।", companion: "आपका डिजिटल साथी",
    restrictedArea: "प्रतिबंधित प्लेटफ़ॉर्म क्षेत्र", adminPanel: "एडमिन उपयोगकर्ता नियंत्रण पैनल", inactive: "निष्क्रिय",
    adminIntro: "स्पष्ट स्वीकृति के बाद मालिक के नियंत्रण में सक्रिय करने के लिए आरक्षित एडमिन प्रोफ़ाइल। इस प्रोटोटाइप में एडमिन साइन-इन या विशेष पहुँच उपलब्ध नहीं है।",
    adminUsername: "एडमिन उपयोगकर्ता नाम", otpContact: "ओटीपी संपर्क", profileState: "प्रोफ़ाइल स्थिति",
    notActivated: "सक्रिय नहीं · कोई विशेष अधिकार नहीं", adminUnavailable: "प्रोटोटाइप में एडमिन लॉगिन उपलब्ध नहीं है",
    adminSecurityNote: "इस ऐप में कोई पासवर्ड संग्रहीत नहीं है। सक्रिय करने से पहले सुरक्षित बैकएंड पर ओटीपी वितरण, पहचान सत्यापन, खाता पुनर्प्राप्ति, ऑडिट लॉग और भूमिका नियंत्रण लागू करके सुरक्षा समीक्षा करनी होगी। इस क्लाइंट में कोई ओटीपी पता या प्रमाण-पत्र शामिल नहीं है।",
    providerGovernance: "एडमिन यहाँ प्रदाता चुनेगा। स्वतंत्र पात्रता, कानूनी, गोपनीयता, सुरक्षा और संचालन अनुमोदन तथा सैंडबॉक्स प्रमाण के बाद ही प्रोडक्शन पहुँच सक्रिय होगी। एडमिन प्रमाणीकरण और सर्वर नियंत्रण स्वीकृत होने तक यह सुविधा निष्क्रिय रहेगी।",
    owner: "ऐप के स्वामी: डॉ. पतितपाबन पाल", developer: "निर्माता: स्वामी"
  },
  Hinglish: {
    greeting: "Namaste", subtitle: "Aapki daily services, ek simple jagah par.", tasks: "Mere tasks",
    placeholder: "Task add karein", add: "Add karein", mitra: "AI Mitra", helper: "Main aapko services use karne mein step by step guide kar sakta hoon.",
    chooseLanguage: "Language choose karein", homeLabel: "Dainik Sahayak home", prototype: "STABLE RELEASE PROTOTYPE · SYNTHETIC DEMO",
    online: "Online", offline: "Offline", dailyOverview: "Daily overview", tasksCompleted: "Complete hue tasks",
    platformStatus: "Platform status", prototypeStatus: "Prototype", localDemo: "Local demo",
    organiser: "PERSONAL ORGANISER", demoTasks: "Tasks sirf isi device ke browser mein save hote hain. Sync ya upload nahi hote; browser data clear karne par delete ho sakte hain. Local data encrypted nahi hai.",
    mitraBoundary: "Sirf prototype guidance · koi external action perform nahi hota.", companion: "YOUR DIGITAL COMPANION",
    restrictedArea: "RESTRICTED PLATFORM AREA", adminPanel: "Admin User Control Panel", inactive: "Inactive",
    adminIntro: "Explicit approval ke baad owner ke control mein activate karne ke liye reserved admin profile. Is prototype mein admin sign-in ya privileged access nahi hai.",
    adminUsername: "Admin username", otpContact: "OTP contact", profileState: "Profile status",
    notActivated: "Activate nahi hua · koi privileges nahi", adminUnavailable: "Prototype mein admin login available nahi hai",
    adminSecurityNote: "Is app mein password store nahi hota. Activate karne se pehle secure backend par OTP delivery, credential verification, account recovery, audit logging aur role enforcement implement karke security review karna hoga. Is client mein koi OTP address ya credential embedded nahi hai.",
    providerGovernance: "Admin yahan provider select karega. Independent eligibility, legal, privacy, security aur operations approval aur sandbox proof ke baad hi production access activate hoga. Admin authentication aur server-side control approve hone tak yeh workflow inactive rahega.",
    owner: "App Owner: Dr. Patitpaban Pal", developer: "Developed by: Owner"
  }
};

const languageTag: Record<Language, string> = {
  English: "en", "বাংলা": "bn", Banglish: "bn-Latn", "हिन्दी": "hi", Hinglish: "hi-Latn"
};

export default function App() {
  const [language, setLanguage] = useState<Language>(() => readDashboardPreferences().language);
  const [textScale, setTextScale] = useState(() => readDashboardPreferences().textScale);
  const [preferencesStorageError, setPreferencesStorageError] = useState(false);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [tasksReady, setTasksReady] = useState(false);
  const [storageError, setStorageError] = useState(false);
  const [storageWritable, setStorageWritable] = useState(false);
  const [syncQueueError, setSyncQueueError] = useState(false);
  const [pendingSyncCount, setPendingSyncCount] = useState(0);
  const [draft, setDraft] = useState("");
  const [online, setOnline] = useState(navigator.onLine);
  const [networkProfile, setNetworkProfile] = useState<NetworkProfile>(() => getNetworkProfile());
  const [serviceRegion, setServiceRegion] = useState<ServiceRegion>("domestic");
  const [commandMode, setCommandMode] = useState<CentralCommandMode>(() => readCentralCommandMode());
  const text = copy[language];
  const completedCount = useMemo(() => tasks.filter((task) => task.completed).length, [tasks]);

  async function refreshPendingSyncCount() {
    try {
      const pending = await readPendingSyncOperations();
      setPendingSyncCount(pending.length);
      setSyncQueueError(false);
    } catch {
      setSyncQueueError(true);
    }
  }

  useEffect(() => {
    void refreshPendingSyncCount();
  }, []);

  useEffect(() => {
    setPreferencesStorageError(!writeDashboardPreferences({ language, textScale }));
  }, [language, textScale]);

  useEffect(() => {
    writeCentralCommandMode(commandMode);
  }, [commandMode]);

  useEffect(() => {
    let active = true;
    readLocalTasks().then((saved) => {
      if (!active) return;
      setTasks(saved ?? []);
      setStorageWritable(true);
      setTasksReady(true);
    }).catch(() => {
      if (!active) return;
      setStorageError(true);
      setStorageWritable(false);
      setTasks([]);
      setTasksReady(true);
    });
    return () => { active = false; };
  }, []);

  useEffect(() => {
    if (!tasksReady || !storageWritable) return;
    writeLocalTasks(tasks).then(() => setStorageError(false)).catch(() => setStorageError(true));
  }, [tasks, tasksReady, storageWritable]);

  useEffect(() => {
    document.documentElement.lang = languageTag[language];
  }, [language]);

  useEffect(() => {
    document.documentElement.style.setProperty("--user-text-scale", String(textScale));
  }, [textScale]);

  useEffect(() => {
    const update = () => {
      setOnline(navigator.onLine);
      setNetworkProfile(getNetworkProfile());
    };
    const connection = (navigator as Navigator & { connection?: EventTarget }).connection;
    window.addEventListener("online", update);
    window.addEventListener("offline", update);
    connection?.addEventListener("change", update);
    return () => {
      window.removeEventListener("online", update);
      window.removeEventListener("offline", update);
      connection?.removeEventListener("change", update);
    };
  }, []);

  async function addTask(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!storageWritable) { setStorageError(true); return; }
    const title = draft.trim();
    if (!title) return;
    const task = { id: createUniqueTaskId(tasks.map(item => item.id)), title, completed: false };
    const nextTasks = [...tasks, task];
    try {
      await commitLocalTasksWithSync(nextTasks, [{ kind: "task-upsert", taskId: task.id, payload: task }]);
      setTasks(nextTasks);
      await refreshPendingSyncCount();
      setDraft("");
    } catch {
      setSyncQueueError(true);
    }
  }

  async function toggleTask(id: number) {
    if (!storageWritable) { setStorageError(true); return; }
    const existing = tasks.find((task) => task.id === id);
    if (!existing) return;
    const updated = { ...existing, completed: !existing.completed };
    const nextTasks = tasks.map(task => task.id === id ? updated : task);
    try {
      await commitLocalTasksWithSync(nextTasks, [{ kind: "task-upsert", taskId: updated.id, payload: updated }]);
      setTasks(nextTasks);
      await refreshPendingSyncCount();
    } catch {
      setSyncQueueError(true);
    }
  }

  return (
    <main id="main-content" className="app-shell" lang={languageTag[language]} tabIndex={-1}>
      <a className="skip-link" href="#main-content">Skip to main content</a>
      <header className="topbar">
        <a className="brand" href="/" aria-label={text.homeLabel}>
          <img className="brand-mark" src="/brand/dainik-sahayak-mark.svg" alt="" aria-hidden="true" />
          <span className="brand-copy"><strong>Dainik Sahayak <i>| Daily Helper</i></strong><small>दैनिक सहायक · দৈনিক সহায়ক · Your Life • Our Support • A Better Tomorrow</small></span>
          <span className="brand-edition">SUPREME ULTRA</span>
        </a>
        <div className="accessibility-tools" role="group" aria-label="Text size controls">
          <button type="button" onClick={() => setTextScale(value => Math.max(0.9, Math.round((value - 0.1) * 10) / 10))} aria-label="Decrease text size" disabled={textScale <= 0.9}>A−</button>
          <span aria-live="polite" aria-label={`Text size ${Math.round(textScale * 100)} percent`}>{Math.round(textScale * 100)}%</span>
          <button type="button" onClick={() => setTextScale(value => Math.min(2.0, Math.round((value + 0.1) * 10) / 10))} aria-label="Increase text size" disabled={textScale >= 1.3}>A+</button>
        </div>
        <label className="language-picker">
          <span className="sr-only">{text.chooseLanguage}</span>
          <select value={language} onChange={(event) => setLanguage(event.target.value as Language)}>
            {Object.keys(copy).map((item) => <option key={item} value={item}>{item}</option>)}
          </select>
        </label>
      </header>

      <nav className="dashboard-nav" aria-label="Main navigation">
        <a href="#home" className="nav-active">⌂ <span>Home</span></a>
        <a href="#module-directory-title">▦ <span>102 Services</span></a>
        <a href="#my-tasks">✓ <span>My tasks</span></a>
        <a href="#ai-mitra">✦ <span>AI Mitra</span></a>
        <a href="#privacy-controls">♙ <span>Privacy</span></a><a href="#admin-panel-title">⚙ <span>Settings</span></a>
      </nav>

      <section className="global-hero" id="home" aria-labelledby="hero-title">
        <div className="hero-copy">
          <span className="hero-kicker">ONE PLATFORM · INDIA ROOTED · GLOBALLY WELCOMING</span>
          <h1 id="hero-title">Everyday life.<br /><em>Made simpler.</em></h1>
          <p>Meet Dainik Sahayak AI Mitra — your digital companion for discovering services, organising everyday tasks and finding guided support.</p>
          <div className="hero-actions">
            <a className="hero-cta hero-cta-primary" href="#services">◈ Explore services <span aria-hidden="true">→</span></a>
            <a className="hero-cta hero-cta-secondary" href="#ai-mitra">✦ Meet AI Mitra <span aria-hidden="true">→</span></a>
          </div>
          <div className="hero-trust"><span>✓ Multilingual interface</span><span>✓ Privacy controls</span><span>✓ Designed for local and global needs</span></div>
        </div>
        <div className="hero-art" aria-hidden="true">
          <div className="orbit orbit-one"></div><div className="orbit orbit-two"></div>
          <div className="hero-globe">🌐</div><div className="hero-bot">✦</div>
          <span className="float-chip chip-india">🇮🇳 India</span><span className="float-chip chip-world">🌍 Global</span>
          <span className="float-chip chip-spark">✧</span>
        </div>
      </section>

      <section className="region-selector" aria-labelledby="region-selector-title">
        <div className="region-selector-copy">
          <p className="eyebrow">SERVICE EXPERIENCE</p>
          <h2 id="region-selector-title">Choose your service region</h2>
          <p>Switch the experience context. Availability, providers, laws and supported services are confirmed separately for each country.</p>
        </div>
        <div className="region-options" role="group" aria-label="Service region">
          <button type="button" className={serviceRegion === "domestic" ? "region-option is-selected" : "region-option"} aria-pressed={serviceRegion === "domestic"} onClick={() => setServiceRegion("domestic")}>
            <span aria-hidden="true">🇮🇳</span><strong>India · Domestic</strong><small>India-first services and local workflows</small>
          </button>
          <button type="button" className={serviceRegion === "international" ? "region-option is-selected" : "region-option"} aria-pressed={serviceRegion === "international"} onClick={() => setServiceRegion("international")}>
            <span aria-hidden="true">🌐</span><strong>International</strong><small>Country-ready experience; availability varies</small>
          </button>
        </div>
        <p className="region-disclaimer" role="status">{serviceRegion === "domestic" ? "India domestic experience selected. Government, payment and live-provider integrations remain subject to verified availability." : "International experience selected. This changes the experience context only; it does not enable country services, payments or legal coverage."}</p>
      </section>

      <section className="central-command-panel" aria-labelledby="central-command-title">
        <div className="central-command-heading">
          <div><p className="eyebrow">ONE CENTRAL COMMAND · THREE MODES</p><h2 id="central-command-title">How would you like to use Dainik Sahayak?</h2><p>Choose one operating mode. Your selection is saved on this device and can be changed any time.</p></div>
          <span className="primary-mode-pill">Voice is primary</span>
        </div>
        <div className="command-mode-options" role="group" aria-label="Central command mode">
          <button type="button" className={commandMode === "voice" ? "command-mode-option is-selected" : "command-mode-option"} aria-pressed={commandMode === "voice"} onClick={() => setCommandMode("voice")}><strong>🎙 Voice mode</strong><small>Primary · speak naturally</small></button>
          <button type="button" className={commandMode === "text" ? "command-mode-option is-selected" : "command-mode-option"} aria-pressed={commandMode === "text"} onClick={() => setCommandMode("text")}><strong>⌨ Text mode</strong><small>Type a request or command</small></button>
          <button type="button" className={commandMode === "manual" ? "command-mode-option is-selected" : "command-mode-option"} aria-pressed={commandMode === "manual"} onClick={() => setCommandMode("manual")}><strong>☷ Manual mode</strong><small>Use dashboards and controls</small></button>
        </div>
        <p className="command-mode-status" role="status">{commandMode === "voice" ? "Voice mode selected · use the central microphone below to speak. Review results before any sensitive action." : commandMode === "text" ? "Text mode selected · type requests in the central command box below." : "Manual mode selected · use the service directory, dashboards and on-screen controls directly. Voice and text command input are paused."}</p>
      </section>

      <section className="account-access-section" aria-labelledby="account-access-title">
        <div className="account-access-heading">
          <p className="eyebrow">ACCOUNT ACCESS · FREE BY DEFAULT</p>
          <h2 id="account-access-title">Create your account or access administration</h2>
          <p>Every new normal user starts on Free. You can compare paid plans before choosing an upgrade. Account services remain inactive until secure server authentication is connected.</p>
        </div>
        <div className="account-access-grid">
          <article className="account-access-card" aria-labelledby="user-signup-title">
            <span className="account-card-kicker">NORMAL USER</span>
            <h3 id="user-signup-title">Create your free account</h3>
            <p>Free / Freemium is selected by default. No payment details are required to view this plan.</p>
            <label>Full name<input type="text" autoComplete="name" disabled placeholder="Available when registration is activated" /></label>
            <label>Email or mobile number<input type="text" autoComplete="username" disabled placeholder="Secure account registration pending" /></label>
            <label>Password<input type="password" autoComplete="new-password" disabled placeholder="Secure registration pending" /></label>
            <div className="default-plan-banner"><strong>✓ Free / Freemium · Default</strong><span>₹0 / $0 · No subscription payment</span></div>
            <button type="button" className="account-disabled-button" disabled aria-disabled="true">Sign-up unavailable until backend activation</button>
            <p className="account-safety-note">This is a non-submitting interface preview. It does not collect, store or transmit registration details.</p>
          </article>
          <article className="account-access-card admin-login-card" aria-labelledby="admin-login-title">
            <span className="account-card-kicker">RESTRICTED ACCESS</span>
            <h3 id="admin-login-title">Administrator login</h3>
            <p>Primary administrator account reserved for the product owner. This panel is intentionally inactive until the stable release is verified and the owner explicitly requests activation.</p>
            <label>Administrator username<input type="text" autoComplete="username" value="DainikSahayak-SU_DrPPal" readOnly /></label>
            <div className="admin-otp-destinations" aria-label="Configured OTP destination plan">
              <strong>Email OTP · primary</strong><span>p***@gmail.com</span>
              <strong>Mobile OTP · optional fallback order</strong>
              <ol><li>+91 9749****51 · first choice</li><li>+91 9477****66 · second choice</li><li>+91 9477****95 · third choice</li></ol>
            </div>
            <label>Password<input type="password" autoComplete="current-password" disabled placeholder="Authentication inactive" /></label>
            <label>Email OTP<input type="text" inputMode="numeric" disabled placeholder="Email OTP delivery inactive" /></label>
            <label>Optional mobile OTP<input type="text" inputMode="numeric" disabled placeholder="Mobile OTP fallback inactive" /></label>
            <button type="button" className="account-disabled-button" disabled aria-disabled="true">INACTIVE · Awaiting owner activation instruction</button>
            <p className="account-safety-note">No password or OTP is configured here. Contact destinations are masked in the UI and must be stored in secure server-side configuration, never in source code. All administrator privileges must be enforced server-side, protected by MFA and recorded in an audit log. No access is granted by this preview.</p>
          </article>
        </div>
      </section>

      <section className="reviewer-registration-section" aria-labelledby="reviewer-registration-title">
        <div className="account-access-heading">
          <p className="eyebrow">FORMAL ACCEPTANCE · INDEPENDENT REVIEW</p>
          <h2 id="reviewer-registration-title">Independent reviewer registration</h2>
          <p>Qualified users may request reviewer consideration for SR-03 capability and SR-04 module acceptance. Registration is a request only; it does not grant reviewer authority or mark any item accepted.</p>
        </div>
        <article className="account-access-card reviewer-registration-card">
          <span className="account-card-kicker">REVIEWER APPLICATION · INACTIVE</span>
          <h3>Apply to become an independent reviewer</h3>
          <label>Full name<input type="text" disabled placeholder="Registration awaiting owner approval" /></label>
          <label>Verified email<input type="email" disabled placeholder="Unavailable until activation" /></label>
          <label>GitHub username or professional identity<input type="text" disabled placeholder="Unavailable until activation" /></label>
          <label>Relevant technical or domain expertise<input type="text" disabled placeholder="Describe expertise after activation" /></label>
          <label>Relevant experience and credentials<textarea disabled rows={3} placeholder="Evidence and credentials upload will be available after activation" /></label>
          <label>Conflict-of-interest declaration<textarea disabled rows={2} placeholder="Declare implementation, ownership or other conflicts after activation" /></label>
          <label>Review scope requested<input type="text" disabled placeholder="SR-03 / SR-04 items and specialist domains" /></label>
          <button type="button" className="account-disabled-button" disabled aria-disabled="true">Reviewer registration inactive · Owner approval required</button>
          <p className="account-safety-note">Applicants must be identifiable, competent for the assigned scope, independent of the implementation and accountable for evidence-backed decisions. The owner/governance process must verify qualifications, conflicts and authorization. Dr. Patitpaban Pal remains the accountable programme owner; the owner cannot independently review their own delivery decisions. No application is currently collected or transmitted.</p>
        </article>
      </section>

      <section className="plan-comparison-section" aria-labelledby="plan-comparison-title">
        <div className="account-access-heading">
          <p className="eyebrow">SUBSCRIPTION OPTIONS</p>
          <h2 id="plan-comparison-title">Choose the facilities that fit your needs</h2>
          <p>Free is the default. The following paid-plan facilities are proposed product entitlements, not currently guaranteed live services. Final limits and availability require approval.</p>
        </div>
        <div className="plan-comparison-grid">
          <article className="plan-card plan-card-free"><span className="plan-label">DEFAULT</span><h3>Free / Freemium</h3><strong>₹0 <small>/ $0</small></strong><ul><li>Basic account and profile</li><li>Essential daily-helper workflows</li><li>Core service directory and available tools</li><li>Essential accessibility and safety controls</li></ul><span className="plan-status">Selected by default · No payment</span></article>
          <article className="plan-card"><h3>Premium Individual</h3><strong>₹149 <small>/ $4.99 monthly</small></strong><ul><li>Higher AI assistance usage allowance</li><li>Expanded personal document and voice tools</li><li>Personal automation and storage allowance</li></ul><span className="plan-status">Proposed · Not live</span></article>
          <article className="plan-card"><h3>Family Premium</h3><strong>₹249 <small>/ $8.99 monthly</small></strong><ul><li>Multiple household profiles</li><li>Permission-controlled family sharing</li><li>Shared lists and family reminders</li></ul><span className="plan-status">Proposed · Not live</span></article>
          <article className="plan-card"><h3>Senior Citizen</h3><strong>₹99 <small>/ $2.99 monthly</small></strong><ul><li>Simplified senior-focused experience</li><li>Voice-first assistance options</li><li>Optional trusted-contact workflows</li><li>Essential accessibility remains free</li></ul><span className="plan-status">Proposed · Not live</span></article>
          <article className="plan-card"><h3>Business Starter</h3><strong>₹499 <small>/ $14.99 monthly</small></strong><ul><li>Basic cash-memo and billing workflows</li><li>Customer records and shop offers</li><li>Basic business summaries</li></ul><span className="plan-status">Proposed · Not live</span></article>
          <article className="plan-card"><h3>Business Pro</h3><strong>₹1,299 <small>/ $39.99 monthly</small></strong><ul><li>Expanded business workflows</li><li>Staff and supplier role concepts</li><li>Analytics and data exports</li></ul><span className="plan-status">Proposed · Not live</span></article>
          <article className="plan-card"><h3>Enterprise / Institutional</h3><strong>Custom quote</strong><ul><li>Organisation administration and roles</li><li>Auditability and approved integrations</li><li>Deployment controls and negotiated support</li></ul><span className="plan-status">Quote-based · Not live</span></article>
        </div>
        <p className="plan-disclaimer">International amounts are USD reference prices. Annual options and applicable taxes must be confirmed in a secure server-generated quote. Do not pay or rely on these proposed prices until checkout is activated and final terms are displayed.</p>
      </section>

      <section className="global-trust-strip" aria-label="Platform principles">
        <div><span className="trust-symbol">✦</span><span><strong>India rooted</strong><small>Local-first service discovery</small></span></div>
        <div><span className="trust-symbol">◎</span><span><strong>Globally welcoming</strong><small>Designed for diverse communities</small></span></div>
        <div><span className="trust-symbol">⌑</span><span><strong>Privacy in your hands</strong><small>Clear controls and honest boundaries</small></span></div>
        <div><span className="trust-symbol">文</span><span><strong>Language friendly</strong><small>English, বাংলা, हिन्दी and more</small></span></div>
      </section>

      <section className="reference-category-section" aria-labelledby="reference-category-title">
        <div className="reference-section-heading">
          <div><p className="eyebrow">FIND THE RIGHT HELP</p><h2 id="reference-category-title">Service Categories</h2></div>
          <a href="#module-directory-title">View all 102 services <span aria-hidden="true">→</span></a>
        </div>
        <div className="reference-category-grid">
          <a className="reference-category category-documents" href="#module-directory-title"><span className="category-art" aria-hidden="true"><svg viewBox="0 0 72 72"><path d="M17 8h27l13 13v42H17z" fill="#1675df"/><path d="M44 8v14h13" fill="#8fcaff"/><path d="M25 33h23M25 41h23M25 49h14" stroke="#fff" strokeWidth="4" strokeLinecap="round"/><circle cx="52" cy="53" r="12" fill="#17a45b" stroke="#fff" strokeWidth="3"/><path d="m46 53 4 4 8-9" fill="none" stroke="#fff" strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"/></svg></span><strong>Documents &amp; Certificates</strong><small>Get and manage your documents</small><i className="category-arrow" aria-hidden="true">→</i></a>
          <a className="reference-category category-family" href="#module-directory-title"><span className="category-art" aria-hidden="true"><svg viewBox="0 0 72 72"><circle cx="36" cy="19" r="10" fill="#f2a52b"/><circle cx="17" cy="28" r="8" fill="#159b54"/><circle cx="55" cy="28" r="8" fill="#0874c9"/><path d="M19 57c0-13 7-21 17-21s17 8 17 21" fill="#f0a62a"/><path d="M4 56c0-11 5-18 13-18 4 0 7 2 9 5-5 5-7 10-7 14zm42 1c0-6-2-11-6-15 3-3 6-4 10-4 8 0 13 7 13 19z" fill="#159b54"/><path d="M29 57v-8h14v8" fill="#fff" opacity=".8"/></svg></span><strong>Family &amp; Daily Life</strong><small>Support for your family and home</small><i className="category-arrow" aria-hidden="true">→</i></a>
          <a className="reference-category category-money" href="#module-directory-title"><span className="category-art" aria-hidden="true"><svg viewBox="0 0 72 72"><path d="M36 8 15 19l7 8h28l7-8z" fill="#f7b32b"/><path d="M18 27c0 20 6 35 18 35s18-15 18-35z" fill="#dc8b10"/><path d="M18 27h36" stroke="#a95c08" strokeWidth="3"/><text x="36" y="50" textAnchor="middle" fontSize="25" fontWeight="800" fill="#fff">₹</text><circle cx="55" cy="16" r="8" fill="#ffcf45" stroke="#dc8b10" strokeWidth="2"/></svg></span><strong>Money &amp; Business</strong><small>Manage finances and grow business</small><i className="category-arrow" aria-hidden="true">→</i></a>
          <a className="reference-category category-farming" href="#module-directory-title"><span className="category-art" aria-hidden="true"><svg viewBox="0 0 72 72"><path d="M8 55h56" stroke="#4d9d48" strokeWidth="4" strokeLinecap="round"/><path d="M14 55c4-13 10-17 16-17s12 4 16 17" fill="#8cc65b"/><circle cx="47" cy="46" r="11" fill="#2458c7"/><circle cx="22" cy="56" r="8" fill="#193f9a"/><circle cx="49" cy="56" r="8" fill="#193f9a"/><path d="M20 27h28l7 12H17z" fill="#2368dc"/><path d="M28 17h18v10H28z" fill="#3159b9"/><path d="M32 20h8" stroke="#fff" strokeWidth="2"/></svg></span><strong>Farming &amp; Rural</strong><small>Support for farmers and rural life</small><i className="category-arrow" aria-hidden="true">→</i></a>
          <a className="reference-category category-education" href="#module-directory-title"><span className="category-art" aria-hidden="true"><svg viewBox="0 0 72 72"><path d="m7 27 29-14 29 14-29 14z" fill="#1764c9"/><path d="M17 33v14c12 10 26 10 38 0V33L36 42z" fill="#0b4cae"/><path d="M62 28v20" stroke="#e0a321" strokeWidth="3"/><circle cx="62" cy="51" r="4" fill="#e0a321"/><path d="M24 56h24" stroke="#fff" strokeWidth="3" strokeLinecap="round"/></svg></span><strong>Education &amp; Career</strong><small>Learn, prepare and advance</small><i className="category-arrow" aria-hidden="true">→</i></a>
          <a className="reference-category category-travel" href="#module-directory-title"><span className="category-art" aria-hidden="true"><svg viewBox="0 0 72 72"><path d="m8 39 23-7 15-19c3-4 8-2 7 3l-7 14 17 7c4 2 3 7-2 7l-21-2-15 17c-3 3-7 1-6-3l5-14-12 2c-5 1-7-3-4-5z" fill="#2456d8"/><path d="m29 35 9 2-8 9z" fill="#91c8ff"/></svg></span><strong>Travel &amp; Public Services</strong><small>Travel and public services made easy</small><i className="category-arrow" aria-hidden="true">→</i></a>
        </div>
      </section>

      <section className="welcome">
        <div>
          <p className="eyebrow">{text.prototype}</p>
          <h1>{text.greeting}</h1>
          <p className="subtitle">{text.subtitle}</p>
        </div>
        <span role="status" aria-live="polite" aria-atomic="true" className={online ? "connection online" : "connection offline"}>{online ? text.online : text.offline}</span>
      </section>

      {preferencesStorageError && <p className="demo-note" role="status">Dashboard preferences could not be saved on this device. Your current selections remain active until the app closes.</p>}

      <section className="summary-grid" aria-label={text.dailyOverview}>
        <article className="summary-card">
          <span className="summary-label">{text.tasksCompleted}</span>
          <strong aria-live="polite" aria-atomic="true">{completedCount}<small> / {tasks.length}</small></strong>
        </article>
        <article className="summary-card">
          <span className="summary-label">{text.platformStatus}</span>
          <strong className="status-word">{text.prototypeStatus}</strong>
          <small>{text.localDemo}</small>
          <small className="network-hint" role="status">{networkProfile.label === "offline" ? "Offline · local features only" : networkProfile.label === "reduced-data" ? `Reduced data · ${networkProfile.reason.replaceAll("-", " ")}${networkProfile.downlinkMbps === null ? "" : ` · ${networkProfile.downlinkMbps} Mbps`}${networkProfile.rttMs === null ? "" : ` · ${networkProfile.rttMs} ms RTT`}` : `Network profile · ${networkProfile.effectiveType}`}</small>
        </article>
      </section>

      <section className="dashboard-counts" aria-label="Platform catalogue overview">
        <article><strong>102</strong><span>Service modules listed</span></article>
        <article><strong>38</strong><span>Shared capabilities catalogued</span></article>
        <article><strong>5</strong><span>Interface languages</span></article>
        <article><strong>1</strong><span>Unified service workspace</span></article>
      </section>

      <section className="content-grid">
        <article className="panel tasks-panel" id="my-tasks">
          <div className="panel-heading">
            <div><p className="eyebrow">{text.organiser}</p><h2>{text.tasks}</h2></div>
            <span className="count-pill">{tasks.length}</span>
          </div>
          <form className="task-form" onSubmit={addTask}>
            <label className="sr-only" htmlFor="task-entry">{text.placeholder}</label>
            <input id="task-entry" lang={languageTag[language]} value={draft} onChange={(event) => setDraft(event.target.value)} placeholder={text.placeholder} maxLength={120} disabled={!storageWritable} />
            <button type="submit" disabled={!draft.trim()}>{text.add}</button>
          </form>
          <ul className="task-list">
            {tasks.map((task) => (
              <li key={task.id}>
                <label className={task.completed ? "task completed" : "task"}>
                  <input type="checkbox" checked={task.completed} onChange={() => toggleTask(task.id)} disabled={!storageWritable} />
                  <span>{task.title}</span>
                </label>
              </li>
            ))}
          </ul>
          <p className="demo-note">{text.demoTasks}</p>
          <p className="demo-note" role="note">Privacy note: tasks are stored in this app's local device/browser storage and are not separately encrypted by this feature. Do not save passwords, PINs, OTPs, bank credentials or other highly sensitive information here. This task outbox is not uploaded or synchronised to a server, and no backup/recovery service is enabled.</p>
          {storageError && <p className="leave-error" role="alert">Local storage is unavailable. Changes may not survive reload.</p>}
          {syncQueueError && <p className="leave-error" role="status">Offline sync queue is unavailable. Your task remains local and has not been synced.</p>}
          {!syncQueueError && <p className="demo-note" role="status">{pendingSyncCount} pending change(s) stored in the local outbox. They are not uploaded or synchronised to a server yet.</p>}
        </article>

        {commandMode === "manual" ? <section className="panel manual-mode-panel" aria-labelledby="manual-mode-title"><p className="eyebrow">MANUAL MODE</p><h2 id="manual-mode-title">Your dashboards and controls</h2><p>Browse the service directory, open a module dashboard and complete its available on-screen steps. The central voice/text command input is paused while manual mode is active.</p><a className="hero-cta" href="#module-directory-title">Open service dashboards →</a></section> : <AiMitra language={language} mode={commandMode} />}
      </section>

      <section id="services" className="service-showcase" aria-label="Featured service shortcuts">
        <div className="showcase-heading"><div><p className="eyebrow">YOUR EVERYDAY, ONE PLACE</p><h2>Explore your services</h2><p>Quick access to the workflows currently available in this prototype.</p></div><a href="#module-directory-title">Browse all 102 services →</a></div>
        <div className="showcase-grid">
          <a className="showcase-card card-resume" href="#resume-title"><span>▤</span><strong>Job Biodata / Resume</strong><small>Create an editable resume draft</small></a>
          <a className="showcase-card card-leave" href="#leave-title"><span>✉</span><strong>Leave Application</strong><small>Prepare a multilingual leave letter</small></a>
          <a className="showcase-card card-loan" href="#loan-title"><span>▦</span><strong>Loan EMI Calculator</strong><small>Estimate EMI and interest</small></a>
          <a className="showcase-card card-offer" href="#gold-loan-title"><span>◈</span><strong>Gold Loan Estimator</strong><small>Estimate gold value and interest</small></a>
          <a className="showcase-card card-offer" href="#savings-title"><span>◷</span><strong>RD / SIP Savings Estimator</strong><small>Compare contribution scenarios</small></a>
          <a className="showcase-card card-offer" href="#gst-profit-title"><span>₹</span><strong>GST &amp; Shop Profit</strong><small>Estimate tax and shop margin</small></a>
          <a className="showcase-card card-offer" href="#crop-input-title"><span>🌱</span><strong>Crop Input Budget</strong><small>Estimate seed and fertilizer costs</small></a>
          <a className="showcase-card card-offer" href="#mandi-profit-title"><span>🚜</span><strong>Mandi Harvest Profit</strong><small>Estimate crop revenue, transport and net profit</small></a>
          <a className="showcase-card card-offer" href="#kcc-title"><span>🌾</span><strong>KCC Application Draft</strong><small>Prepare an editable bank request letter</small></a>
          <a className="showcase-card card-offer" href="#offer-title"><span>✧</span><strong>Shop Offer &amp; Festival</strong><small>Prepare promotional copy</small></a>
        </div>
      </section>
      <ModuleDirectory />
      <BankKycUpdate />
      <PrivacyControls tasks={tasks} onImport={async (incoming) => {
        if (!storageWritable) throw new Error("Local storage could not be read safely. Existing data was preserved; reload after resolving the storage issue.");
        const nextTasks = mergeImportedTasks(tasks, incoming);
        const imported = nextTasks.slice(tasks.length);
        try {
          await commitLocalTasksWithSync(nextTasks, imported.map(task => ({ kind: "task-upsert" as const, taskId: task.id, payload: task })));
          setTasks(nextTasks);
          setSyncQueueError(false);
          await refreshPendingSyncCount();
        } catch {
          setSyncQueueError(true);
          throw new Error("Tasks could not be safely committed with their offline sync records. No imported tasks were added.");
        }
      }} onClear={async () => {
        if (!storageWritable) throw new Error("Local storage could not be read safely. Existing data was preserved; reload after resolving the storage issue.");
        try {
          await commitLocalTasksWithSync([], tasks.map(task => ({ kind: "task-delete" as const, taskId: task.id, payload: null })));
          setTasks([]);
          setSyncQueueError(false);
          await refreshPendingSyncCount();
        } catch {
          setSyncQueueError(true);
          throw new Error("Tasks could not be safely cleared with their offline sync records.");
        }
      }} />
      <ResumeBuilder />
      <LeaveApplication language={language} />
      <LoanEmiCalculator />
      <GoldLoanEstimator />
      <SavingsEstimator />
      <GstProfitCalculator />
      <CropInputCostCalculator />
      <MandiHarvestProfitCalculator />
      <KccApplicationDraft />
      <ElectricityComplaintDraft />
      <RationCardMemberChangeDraft />
      <CivilRegistrationLateRequest />
      <CharacterDomicileDraft />
      <NameSpellingCorrectionDraft />
      <SchoolTransferRequest />
      <Modules25To29 />
          <Modules30To34 />
      <FeeConcessionApplication />
      <MedicalLeaveApplication />
      <ServiceSearch networkProfile={networkProfile} language={languageTag[language] as "en" | "bn" | "bn-Latn" | "hi" | "hi-Latn"} />
      <ShopOfferBanner />
      <Modules03To42Missing />
      <Modules39To41 />
      <Modules43To46 />
      <Modules47To56 />
      <Modules57To102 />

      <section className="panel admin-panel" aria-labelledby="admin-panel-title">
        <div className="panel-heading">
          <div><p className="eyebrow">{text.restrictedArea}</p><h2 id="admin-panel-title">{text.adminPanel}</h2></div>
          <span className="inactive-pill">{text.inactive}</span>
        </div>
        <p className="admin-intro">{text.adminIntro}</p>
        <dl className="admin-details">
          <div><dt>{text.adminUsername}</dt><dd>Not configured</dd></div>
          <div><dt>{text.otpContact}</dt><dd>Configured securely on the backend only when activated</dd></div>
          <div><dt>{text.profileState}</dt><dd>{text.notActivated}</dd></div>
        </dl>
        <button className="admin-disabled-button" type="button" disabled aria-disabled="true">{text.adminUnavailable}</button>
        <p className="demo-note">{text.adminSecurityNote}</p>
        <p className="demo-note">{text.providerGovernance}</p>
      </section>

      <footer className="footer">
        <div className="footer-brand"><img src="/brand/dainik-sahayak-global-mark.svg" alt="" /><span><strong>Dainik Sahayak | Daily Helper</strong><small>Supreme Ultra · Your Life • Our Support • A Better Tomorrow</small></span></div>
        <div className="footer-meta"><span>{text.owner}</span><span>{text.developer}</span><span>India rooted · Globally welcoming</span></div>
      </footer>
    </main>
  );
}
