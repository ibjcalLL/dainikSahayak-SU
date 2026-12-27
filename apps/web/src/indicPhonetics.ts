import { segmentGraphemes } from "./indicSpeech.ts";

export type IndicScript = "Bengali" | "Devanagari" | "Gujarati" | "Gurmukhi" | "Odia" | "Tamil" | "Telugu" | "Kannada" | "Malayalam" | "Meetei Mayek" | "Ol Chiki" | "Sinhala" | "Latin" | "Unknown";

const ranges: Array<[number, number, IndicScript]> = [
  [0x0980,0x09ff,"Bengali"],[0x0900,0x097f,"Devanagari"],[0x0a80,0x0aff,"Gujarati"],
  [0x0a00,0x0a7f,"Gurmukhi"],[0x0b00,0x0b7f,"Odia"],[0x0b80,0x0bff,"Tamil"],
  [0x0c00,0x0c7f,"Telugu"],[0x0c80,0x0cff,"Kannada"],[0x0d00,0x0d7f,"Malayalam"],
  [0xabc0,0xabff,"Meetei Mayek"],[0x1c50,0x1c7f,"Ol Chiki"],[0x0d80,0x0dff,"Sinhala"],
  [0x0041,0x024f,"Latin"]
];

export function detectIndicScript(value: string): IndicScript {
  const counts = new Map<IndicScript, number>();
  for (const char of value.normalize("NFC")) {
    const point = char.codePointAt(0) ?? 0;
    const match = ranges.find(([start,end]) => point >= start && point <= end);
    if (match) counts.set(match[2], (counts.get(match[2]) ?? 0) + 1);
  }
  return [...counts.entries()].sort((a,b) => b[1]-a[1])[0]?.[0] ?? "Unknown";
}

const tables: Partial<Record<IndicScript, Record<string,string>>> = {
  Bengali: {"অ":"ɔ","আ":"a","ই":"i","ঈ":"iː","উ":"u","ঊ":"uː","ঋ":"ri","এ":"e","ঐ":"oi","ও":"o","ঔ":"ou","ক":"k","খ":"kʰ","গ":"ɡ","ঘ":"ɡʰ","ঙ":"ŋ","চ":"tʃ","ছ":"tʃʰ","জ":"dʒ","ঝ":"dʒʰ","ঞ":"ɲ","ট":"ʈ","ঠ":"ʈʰ","ড":"ɖ","ঢ":"ɖʰ","ণ":"ɳ","ত":"t̪","থ":"t̪ʰ","দ":"d̪","ধ":"d̪ʰ","ন":"n","প":"p","ফ":"pʰ","ব":"b","ভ":"bʰ","ম":"m","য":"dʒ","র":"r","ল":"l","শ":"ʃ","ষ":"ʂ","স":"ʃ","হ":"ɦ","া":"a","ি":"i","ী":"iː","ু":"u","ূ":"uː","ৃ":"ri","ে":"e","ৈ":"oi","ো":"o","ৌ":"ou","্":"","ং":"ŋ","ঃ":"h","ঁ":"̃"},
  Devanagari: {"अ":"ə","आ":"aː","इ":"ɪ","ई":"iː","उ":"ʊ","ऊ":"uː","ऋ":"r̩","ए":"eː","ऐ":"əi","ओ":"oː","औ":"əu","क":"k","ख":"kʰ","ग":"ɡ","घ":"ɡʰ","ङ":"ŋ","च":"tʃ","छ":"tʃʰ","ज":"dʒ","झ":"dʒʰ","ञ":"ɲ","ट":"ʈ","ठ":"ʈʰ","ड":"ɖ","ढ":"ɖʰ","ण":"ɳ","त":"t̪","थ":"t̪ʰ","द":"d̪","ध":"d̪ʰ","न":"n","प":"p","फ":"pʰ","ब":"b","भ":"bʰ","म":"m","य":"j","र":"r","ल":"l","व":"ʋ","श":"ʃ","ष":"ʂ","स":"s","ह":"ɦ","ा":"aː","ि":"ɪ","ी":"iː","ु":"ʊ","ू":"uː","ृ":"r̩","े":"eː","ै":"əi","ो":"oː","ौ":"əu","्":"","ं":"ŋ","ः":"h","ँ":"̃"},
  Gujarati: {"અ":"ə","આ":"aː","ઇ":"ɪ","ઈ":"iː","ઉ":"ʊ","ઊ":"uː","એ":"eː","ઐ":"əi","ઓ":"oː","ઔ":"əu","ક":"k","ખ":"kʰ","ગ":"ɡ","ઘ":"ɡʰ","ચ":"tʃ","છ":"tʃʰ","જ":"dʒ","ઝ":"dʒʰ","ટ":"ʈ","ઠ":"ʈʰ","ડ":"ɖ","ઢ":"ɖʰ","ણ":"ɳ","ત":"t̪","થ":"t̪ʰ","દ":"d̪","ધ":"d̪ʰ","ન":"n","પ":"p","ફ":"pʰ","બ":"b","ભ":"bʰ","મ":"m","ય":"j","ર":"r","લ":"l","વ":"ʋ","શ":"ʃ","ષ":"ʂ","સ":"s","હ":"ɦ","ા":"aː","િ":"ɪ","ી":"iː","ુ":"ʊ","ૂ":"uː","ે":"eː","ૈ":"əi","ો":"oː","ૌ":"əu","્":"","ં":"ŋ"},
  Gurmukhi: {"ਅ":"ə","ਆ":"aː","ਇ":"ɪ","ਈ":"iː","ਉ":"ʊ","ਊ":"uː","ਏ":"eː","ਐ":"əi","ਓ":"oː","ਔ":"əu","ਕ":"k","ਖ":"kʰ","ਗ":"ɡ","ਘ":"ɡʰ","ਚ":"tʃ","ਛ":"tʃʰ","ਜ":"dʒ","ਝ":"dʒʰ","ਟ":"ʈ","ਠ":"ʈʰ","ਡ":"ɖ","ਢ":"ɖʰ","ਣ":"ɳ","ਤ":"t̪","ਥ":"t̪ʰ","ਦ":"d̪","ਧ":"d̪ʰ","ਨ":"n","ਪ":"p","ਫ":"pʰ","ਬ":"b","ਭ":"bʰ","ਮ":"m","ਯ":"j","ਰ":"r","ਲ":"l","ਵ":"ʋ","ਸ":"s","ਹ":"ɦ","ਾ":"aː","ਿ":"ɪ","ੀ":"iː","ੁ":"ʊ","ੂ":"uː","ੇ":"eː","ੈ":"əi","ੋ":"oː","ੌ":"əu","੍":"","ਂ":"ŋ","ੰ":"ŋ"},
  Odia: {"ଅ":"ɔ","ଆ":"aː","ଇ":"i","ଈ":"iː","ଉ":"u","ଊ":"uː","ଏ":"e","ଐ":"oi","ଓ":"o","ଔ":"ou","କ":"k","ଖ":"kʰ","ଗ":"ɡ","ଘ":"ɡʰ","ଚ":"tʃ","ଛ":"tʃʰ","ଜ":"dʒ","ଝ":"dʒʰ","ଟ":"ʈ","ଠ":"ʈʰ","ଡ":"ɖ","ଢ":"ɖʰ","ଣ":"ɳ","ତ":"t̪","ଥ":"t̪ʰ","ଦ":"d̪","ଧ":"d̪ʰ","ନ":"n","ପ":"p","ଫ":"pʰ","ବ":"b","ଭ":"bʰ","ମ":"m","ଯ":"dʒ","ର":"r","ଲ":"l","ଶ":"ʃ","ଷ":"ʂ","ସ":"s","ହ":"ɦ","ା":"aː","ି":"i","ୀ":"iː","ୁ":"u","ୂ":"uː","େ":"e","ୈ":"oi","ୋ":"o","ୌ":"ou","୍":"","ଂ":"ŋ"},
  Tamil: {"அ":"a","ஆ":"aː","இ":"i","ஈ":"iː","உ":"u","ஊ":"uː","எ":"e","ஏ":"eː","ஐ":"ai","ஒ":"o","ஓ":"oː","ஔ":"au","க":"k","ங":"ŋ","ச":"tʃ","ஞ":"ɲ","ட":"ʈ","ண":"ɳ","த":"t̪","ந":"n","ப":"p","ம":"m","ய":"j","ர":"r","ல":"l","வ":"ʋ","ழ":"ɻ","ள":"ɭ","ற":"r","ன":"n","ஜ":"dʒ","ஷ":"ʃ","ஸ":"s","ஹ":"ɦ","ா":"aː","ி":"i","ீ":"iː","ு":"u","ூ":"uː","ெ":"e","ே":"eː","ை":"ai","ொ":"o","ோ":"oː","ௌ":"au","்":""},
  Telugu: {"అ":"a","ఆ":"aː","ఇ":"i","ఈ":"iː","ఉ":"u","ఊ":"uː","ఋ":"r̩","ఎ":"e","ఏ":"eː","ఐ":"ai","ఒ":"o","ఓ":"oː","ఔ":"au","క":"k","ఖ":"kʰ","గ":"ɡ","ఘ":"ɡʰ","చ":"tʃ","జ":"dʒ","ట":"ʈ","డ":"ɖ","ణ":"ɳ","త":"t̪","ద":"d̪","న":"n","ప":"p","ఫ":"pʰ","బ":"b","భ":"bʰ","మ":"m","య":"j","ర":"r","ల":"l","వ":"ʋ","శ":"ʃ","ష":"ʂ","స":"s","హ":"ɦ","ా":"aː","ి":"i","ీ":"iː","ు":"u","ూ":"uː","ె":"e","ే":"eː","ై":"ai","ొ":"o","ో":"oː","ౌ":"au","్":""},
  Kannada: {"ಅ":"a","ಆ":"aː","ಇ":"i","ಈ":"iː","ಉ":"u","ಊ":"uː","ಋ":"r̩","ಎ":"e","ಏ":"eː","ಐ":"ai","ಒ":"o","ಓ":"oː","ಔ":"au","ಕ":"k","ಖ":"kʰ","ಗ":"ɡ","ಘ":"ɡʰ","ಚ":"tʃ","ಜ":"dʒ","ಟ":"ʈ","ಡ":"ɖ","ಣ":"ɳ","ತ":"t̪","ದ":"d̪","ನ":"n","ಪ":"p","ಫ":"pʰ","ಬ":"b","ಭ":"bʰ","ಮ":"m","ಯ":"j","ರ":"r","ಲ":"l","ವ":"ʋ","ಶ":"ʃ","ಷ":"ʂ","ಸ":"s","ಹ":"ɦ","ಾ":"aː","ಿ":"i","ೀ":"iː","ು":"u","ೂ":"uː","ೆ":"e","ೇ":"eː","ೈ":"ai","ೊ":"o","ೋ":"oː","ೌ":"au","್":""},
  Malayalam: {"അ":"a","ആ":"aː","ഇ":"i","ഈ":"iː","ഉ":"u","ഊ":"uː","ഋ":"r̩","എ":"e","ഏ":"eː","ഐ":"ai","ഒ":"o","ഓ":"oː","ഔ":"au","ക":"k","ഖ":"kʰ","ഗ":"ɡ","ഘ":"ɡʰ","ച":"tʃ","ജ":"dʒ","ട":"ʈ","ഡ":"ɖ","ണ":"ɳ","ത":"t̪","ദ":"d̪","ന":"n","പ":"p","ഫ":"pʰ","ബ":"b","ഭ":"bʰ","മ":"m","യ":"j","ര":"r","ല":"l","വ":"ʋ","ശ":"ʃ","ഷ":"ʂ","സ":"s","ഹ":"ɦ","ാ":"aː","ി":"i","ീ":"iː","ു":"u","ൂ":"uː","െ":"e","േ":"eː","ൈ":"ai","ൊ":"o","ോ":"oː","ൗ":"au","്":""}
};

const reverseTables = new Map<IndicScript, Map<string,string>>();
for (const [script, table] of Object.entries(tables) as Array<[IndicScript,Record<string,string>]>) {
  const reverse = new Map<string,string>();
  for (const [grapheme,phoneme] of Object.entries(table)) if (phoneme && !reverse.has(phoneme)) reverse.set(phoneme,grapheme);
  reverseTables.set(script,reverse);
}

export function graphemeToPhoneme(value: string, script = detectIndicScript(value)): string {
  const table = tables[script];
  if (!table) return value.normalize("NFC");
  const segments = segmentGraphemes(value.normalize("NFC"));
  return segments.map(segment => {
    const chars = [...segment];
    return chars.map((char,index) => {
      const phoneme = table[char];
      if (phoneme !== undefined) return phoneme;
      if (/[\u0900-\u0dff]/u.test(char) && /[\u0915-\u0d7f]/u.test(char) && index === chars.length-1) return "ə";
      return char;
    }).join("");
  }).join(" ").replace(/\s+/g," ").trim();
}

export function phonemeToGrapheme(value: string, script: IndicScript): string {
  const reverse = reverseTables.get(script);
  if (!reverse) return value;
  const tokens = value.trim().split(/\s+/u).filter(Boolean);
  return tokens.map(token => reverse.get(token) ?? token).join("");
}
