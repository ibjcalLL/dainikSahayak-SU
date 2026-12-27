export type OfflineAssistantLanguage = "English" | "বাংলা" | "Banglish" | "हिन्दी" | "Hinglish";
export type OfflineAssistantIntent = "navigation" | "voice" | "privacy" | "service-search" | "unsupported" | "unknown";

const replies: Record<OfflineAssistantLanguage, Record<OfflineAssistantIntent, string>> = {
  English: {
    navigation: "Offline help: use the dashboard and its service categories to navigate. Open a service card to read its available steps. Live account status and submissions need a connection.",
    voice: "Offline help: voice recognition depends on your browser and may need an online speech service. You can always type your request instead.",
    privacy: "Privacy help: share only the information needed for a task. Do not enter passwords, PINs, OTPs or full identity numbers in chat. Review permissions before sharing private records.",
    "service-search": "The live service catalogue needs an internet connection. You can browse any service information already loaded on this device; reconnect to search the latest catalogue.",
    unsupported: "I cannot perform payments, submit applications, access accounts or verify official status while offline. Reconnect and use the authorised service workflow.",
    unknown: "I am in offline help mode. Try asking about navigation, voice input, privacy or service search. Live answers need an internet connection."
  },
  "বাংলা": {
    navigation: "অফলাইন সহায়তা: ড্যাশবোর্ড ও পরিষেবা বিভাগ থেকে নেভিগেট করুন। পরিষেবার ধাপ দেখতে কার্ড খুলুন। অ্যাকাউন্টের অবস্থা ও জমা দিতে ইন্টারনেট দরকার।",
    voice: "অফলাইন সহায়তা: ভয়েস সুবিধা ব্রাউজারের ওপর নির্ভর করে এবং অনলাইন পরিষেবা লাগতে পারে। চাইলে লিখে প্রশ্ন করুন।",
    privacy: "গোপনীয়তা: কাজের জন্য যতটুকু দরকার ততটুকুই তথ্য দিন। পাসওয়ার্ড, PIN, OTP বা সম্পূর্ণ পরিচয় নম্বর চ্যাটে দেবেন না।",
    "service-search": "সরাসরি পরিষেবা তালিকা খুঁজতে ইন্টারনেট দরকার। ডিভাইসে আগে থেকে থাকা তথ্য দেখতে পারেন; নতুন তালিকার জন্য সংযোগ করুন।",
    unsupported: "অফলাইনে পেমেন্ট, আবেদন জমা, অ্যাকাউন্টে প্রবেশ বা সরকারি অবস্থা যাচাই করতে পারি না। অনুমোদিত পরিষেবা ব্যবহারের জন্য সংযোগ করুন।",
    unknown: "আমি এখন অফলাইন সহায়তা মোডে আছি। নেভিগেশন, ভয়েস, গোপনীয়তা বা পরিষেবা খোঁজা সম্পর্কে জিজ্ঞাসা করুন। লাইভ উত্তরের জন্য ইন্টারনেট দরকার।"
  },
  Banglish: {
    navigation: "Offline help: dashboard ebong service category diye navigate korun. Step dekhte service card khulun. Account status ba submission-er jonno internet dorkar.",
    voice: "Offline help: voice browser-er upor nirvor kore, online speech service-o lagte pare. Chaile type kore jiggesh korun.",
    privacy: "Privacy: kajer jonno jototuku dorkar tototukui information din. Password, PIN, OTP ba full identity number chat-e deben na.",
    "service-search": "Live service catalogue search korte internet dorkar. Device-e age theke thaka information dekhte paren; latest search-er jonno reconnect korun.",
    unsupported: "Offline-e payment, application submit, account access ba official status verify korte pari na. Authorised workflow-er jonno reconnect korun.",
    unknown: "Ami offline help mode-e achhi. Navigation, voice, privacy ba service search niye jiggesh korun. Live answer-er jonno internet dorkar."
  },
  "हिन्दी": {
    navigation: "ऑफ़लाइन सहायता: डैशबोर्ड और सेवा श्रेणियों से आगे बढ़ें। चरण देखने के लिए सेवा कार्ड खोलें। खाते की स्थिति और आवेदन जमा करने के लिए इंटरनेट चाहिए।",
    voice: "ऑफ़लाइन सहायता: आवाज़ की सुविधा ब्राउज़र पर निर्भर है और ऑनलाइन सेवा की ज़रूरत हो सकती है। आप लिखकर भी पूछ सकते हैं।",
    privacy: "गोपनीयता: काम के लिए केवल आवश्यक जानकारी दें। पासवर्ड, PIN, OTP या पूरा पहचान नंबर चैट में न लिखें।",
    "service-search": "लाइव सेवा सूची खोजने के लिए इंटरनेट चाहिए। इस डिवाइस पर पहले से उपलब्ध जानकारी देखें; नई सूची के लिए कनेक्ट करें।",
    unsupported: "ऑफ़लाइन भुगतान, आवेदन जमा, खाते तक पहुँच या आधिकारिक स्थिति सत्यापित नहीं कर सकता। अधिकृत प्रक्रिया के लिए कनेक्ट करें।",
    unknown: "मैं ऑफ़लाइन सहायता मोड में हूँ। नेविगेशन, आवाज़, गोपनीयता या सेवा खोज के बारे में पूछें। लाइव उत्तर के लिए इंटरनेट चाहिए।"
  },
  Hinglish: {
    navigation: "Offline help: dashboard aur service categories se navigate karein. Steps dekhne ke liye service card kholein. Account status aur submission ke liye internet chahiye.",
    voice: "Offline help: voice browser par depend karta hai aur online speech service lag sakti hai. Aap type karke bhi pooch sakte hain.",
    privacy: "Privacy: task ke liye sirf zaroori information dein. Password, PIN, OTP ya full identity number chat mein na likhein.",
    "service-search": "Live service catalogue search ke liye internet chahiye. Device par pehle se available info dekh sakte hain; latest search ke liye reconnect karein.",
    unsupported: "Offline payment, application submit, account access ya official status verify nahi kar sakta. Authorised workflow ke liye reconnect karein.",
    unknown: "Main offline help mode mein hoon. Navigation, voice, privacy ya service search ke baare mein poochhein. Live answer ke liye internet chahiye."
  }
};

const patterns: Array<[OfflineAssistantIntent, RegExp]> = [
  ["privacy", /(privacy|private|password|pin|otp|গোপনীয়তা|পাসওয়ার্ড|গোপনীয়তা|पासवर्ड|गोपनीयता|suraksha|niji|goponiyota)/i],
  ["voice", /(voice|speak|microphone|mic|ভয়েস|কথা|आवाज़|बोलना|awaz|bolna|kotha)/i],
  ["navigation", /(navigate|navigation|dashboard|menu|home|কোথায়|নেভিগেশন|डैशबोर्ड|मेनू|kothay|menu|dashboard)/i],
  ["unsupported", /(pay|payment|submit|application status|account|পেমেন্ট|জমা|আবেদন|भुगतान|जमा|आवेदन|payment|jama|submit)/i],
  ["service-search", /(service|catalogue|catalog|search|scheme|পরিষেবা|সেবা|খোঁজ|सेवा|योजना|खोज|service|scheme)/i]
];

const supportedLanguages = new Set<OfflineAssistantLanguage>(["English", "বাংলা", "Banglish", "हिन्दी", "Hinglish"]);

export function resolveOfflineAssistantReply(query: string, language: OfflineAssistantLanguage): string {
  if (typeof query !== "string") throw new Error("Offline assistant query must be text.");
  if (!supportedLanguages.has(language)) throw new Error("Unsupported offline assistant language.");
  const normalized = query.normalize("NFC").trim();
  if (/[\\p{Cc}\\p{Cs}]/u.test(normalized)
    || /\\p{Cf}/u.test(normalized.replace(/[\\u200c\\u200d]/gu, ""))) {
    throw new Error("Offline assistant query contains unsupported control characters.");
  }
  if (Array.from(normalized).length > 500) throw new Error("Offline assistant query is too long.");
  const intent = patterns.find(([, pattern]) => pattern.test(normalized))?.[0] ?? "unknown";
  return replies[language][intent];
}
