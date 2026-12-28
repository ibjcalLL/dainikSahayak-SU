export type IndicLanguage =
  | "en" | "bn" | "hi" | "as" | "gu" | "pa" | "or" | "ta"
  | "te" | "kn" | "ml" | "si" | "mr" | "ne" | "mni" | "sat";

export const INDIC_FONT_STACK = [
  '"Noto Sans"', '"Noto Sans Bengali"', '"Noto Sans Devanagari"',
  '"Noto Sans Gujarati"', '"Noto Sans Gurmukhi"', '"Noto Sans Oriya"',
  '"Noto Sans Tamil"', '"Noto Sans Telugu"', '"Noto Sans Kannada"',
  '"Noto Sans Malayalam"', '"Noto Sans Sinhala"', '"Noto Sans Meetei Mayek"',
  '"Noto Sans Ol Chiki"', '"Noto Sans Tibetan"', '"Noto Sans Myanmar"',
  '"Noto Sans Arabic"', '"Nirmala UI"', '"Kohinoor Devanagari"',
  '"Kohinoor Bengali"', '"Lohit Bengali"', '"Lohit Devanagari"',
  'system-ui', 'sans-serif'
].join(", ");

export const SPEECH_LOCALES: Record<IndicLanguage, string> = {
  en: "en-IN", bn: "bn-IN", hi: "hi-IN", as: "as-IN", gu: "gu-IN",
  pa: "pa-IN", or: "or-IN", ta: "ta-IN", te: "te-IN", kn: "kn-IN",
  ml: "ml-IN", si: "si-LK", mr: "mr-IN", ne: "ne-NP",
  mni: "mni-IN", sat: "sat-IN"
};

const SCRIPT_RANGES: Array<{ language: IndicLanguage; start: number; end: number }> = [
  { language: "bn", start: 0x0980, end: 0x09ff },
  { language: "hi", start: 0x0900, end: 0x097f },
  { language: "gu", start: 0x0a80, end: 0x0aff },
  { language: "pa", start: 0x0a00, end: 0x0a7f },
  { language: "or", start: 0x0b00, end: 0x0b7f },
  { language: "ta", start: 0x0b80, end: 0x0bff },
  { language: "te", start: 0x0c00, end: 0x0c7f },
  { language: "kn", start: 0x0c80, end: 0x0cff },
  { language: "ml", start: 0x0d00, end: 0x0d7f },
  { language: "si", start: 0x0d80, end: 0x0dff },
  { language: "mni", start: 0xabc0, end: 0xabff },
  { language: "sat", start: 0x1c50, end: 0x1c7f }
];

export function detectIndicLanguage(text: string): IndicLanguage {
  const counts = new Map<IndicLanguage, number>();
  for (const character of text) {
    const codePoint = character.codePointAt(0) ?? 0;
    const match = SCRIPT_RANGES.find(range => codePoint >= range.start && codePoint <= range.end);
    if (match) counts.set(match.language, (counts.get(match.language) ?? 0) + 1);
  }
  let winner: IndicLanguage = "en";
  let maximum = 0;
  for (const [language, count] of counts) {
    if (count > maximum) { winner = language; maximum = count; }
  }
  return winner;
}

export function segmentGraphemes(text: string): string[] {
  if (typeof Intl.Segmenter !== "undefined") {
    return Array.from(new Intl.Segmenter("und", { granularity: "grapheme" }).segment(text), item => item.segment);
  }

  // Conservative fallback for older embedded WebViews. This covers the
  // combining/virama/joiner cases needed by Indic scripts plus common emoji
  // sequences; it is not a complete replacement for UAX #29 segmentation.
  const clusters: string[] = [];
  const isExtend = (character: string) => {
    const point = character.codePointAt(0) ?? 0;
    return /\p{Mark}/u.test(character)
      || (point >= 0xfe00 && point <= 0xfe0f)
      || (point >= 0xe0100 && point <= 0xe01ef)
      || (point >= 0x1f3fb && point <= 0x1f3ff)
      || (point >= 0xe0020 && point <= 0xe007f);
  };
  const isRegionalIndicator = (point: number) => point >= 0x1f1e6 && point <= 0x1f1ff;
  const isVirama = (point: number) => [
    0x094d,0x09cd,0x0a4d,0x0acd,0x0b4d,0x0bcd,0x0c4d,0x0ccd,
    0x0d3b,0x0d3c,0x0d4d,0x0dca,0x1039,0x17d2,0xa806,0xa8c4
  ].includes(point);
  let previousPoint = -1;
  let regionalIndicatorRun = 0;
  for (const character of text) {
    const point = character.codePointAt(0) ?? 0;
    const joinsPrevious = clusters.length > 0 && (
      isExtend(character)
      || character === "\u200d"
      || previousPoint === 0x200d
      || isVirama(previousPoint)
      || (previousPoint === 0x000d && point === 0x000a)
      || (isRegionalIndicator(point) && isRegionalIndicator(previousPoint) && regionalIndicatorRun % 2 === 1)
    );
    if (joinsPrevious) clusters[clusters.length - 1] += character;
    else clusters.push(character);
    if (isRegionalIndicator(point)) regionalIndicatorRun = isRegionalIndicator(previousPoint) ? regionalIndicatorRun + 1 : 1;
    else if (!isExtend(character)) regionalIndicatorRun = 0;
    previousPoint = point;
  }
  return clusters;
}

const BENGALI: Record<number, string> = {
  0x0985:"ɔ",0x0986:"a",0x0987:"i",0x0988:"iː",0x0989:"u",0x098a:"uː",0x098f:"e",0x0990:"oi",0x0993:"o",0x0994:"ou",
  0x0995:"k",0x0996:"kʰ",0x0997:"ɡ",0x0998:"ɡʱ",0x0999:"ŋ",0x099a:"tʃ",0x099b:"tʃʰ",0x099c:"dʒ",0x099d:"dʒʱ",0x099e:"ɲ",
  0x099f:"ʈ",0x09a0:"ʈʰ",0x09a1:"ɖ",0x09a2:"ɖʱ",0x09a3:"ɳ",0x09a4:"t̪",0x09a5:"t̪ʰ",0x09a6:"d̪",0x09a7:"d̪ʱ",0x09a8:"n",
  0x09aa:"p",0x09ab:"pʰ",0x09ac:"b",0x09ad:"bʱ",0x09ae:"m",0x09af:"dʒ",0x09b0:"r",0x09b2:"l",0x09b6:"ʃ",0x09b7:"ʂ",0x09b8:"ʃ",0x09b9:"ɦ",
  0x09dc:"ɽ",0x09dd:"ɽʱ",0x09df:"ɽ",0x09ce:"t̪",
  0x09be:"a",0x09bf:"i",0x09c0:"iː",0x09c1:"u",0x09c2:"uː",0x09c7:"e",0x09c8:"oi",0x09cb:"o",0x09cc:"ou",
  0x0982:"ŋ",0x0983:"h",0x0981:"̃",0x09cd:"",0x09bc:""
};

const DEVANAGARI: Record<number, string> = {
  0x0905:"ə",0x0906:"aː",0x0907:"ɪ",0x0908:"iː",0x0909:"ʊ",0x090a:"uː",0x090f:"eː",0x0910:"əi",0x0913:"oː",0x0914:"əu",
  0x0915:"k",0x0916:"kʰ",0x0917:"ɡ",0x0918:"ɡʱ",0x0919:"ŋ",0x091a:"tʃ",0x091b:"tʃʰ",0x091c:"dʒ",0x091d:"dʒʱ",0x091e:"ɲ",
  0x091f:"ʈ",0x0920:"ʈʰ",0x0921:"ɖ",0x0922:"ɖʱ",0x0923:"ɳ",0x0924:"t̪",0x0925:"t̪ʰ",0x0926:"d̪",0x0927:"d̪ʱ",0x0928:"n",
  0x092a:"p",0x092b:"pʰ",0x092c:"b",0x092d:"bʱ",0x092e:"m",0x092f:"j",0x0930:"r",0x0932:"l",0x0935:"ʋ",0x0936:"ʃ",0x0937:"ʂ",0x0938:"s",0x0939:"ɦ",
  0x093e:"aː",0x093f:"ɪ",0x0940:"iː",0x0941:"ʊ",0x0942:"uː",0x0947:"eː",0x0948:"əi",0x094b:"oː",0x094c:"əu",
  0x0902:"̃",0x0903:"h",0x0901:"̃",0x094d:"",0x093c:""
};

export type PhonemePreview = { language: "bn" | "hi"; ipa: string; note: string };

/**
 * Conservative orthographic phoneme preview, not a full dictionary G2P engine.
 * It preserves unknown graphemes visibly and deliberately avoids guessing
 * lexical schwa deletion, dialect, loanword, or proper-name pronunciation.
 */
export function toIndicPhonemePreview(text: string): PhonemePreview | null {
  const language = detectIndicLanguage(text);
  if (language !== "bn" && language !== "hi") return null;
  const table = language === "bn" ? BENGALI : DEVANAGARI;
  const virama = language === "bn" ? 0x09cd : 0x094d;
  const mapped: string[] = [];
  const points = Array.from(text.normalize("NFC"));
  for (let index = 0; index < points.length; index += 1) {
    const character = points[index];
    const point = character.codePointAt(0) ?? 0;
    const phoneme = table[point];
    if (phoneme !== undefined) {
      mapped.push(phoneme);
      continue;
    }
    if (point >= 0x09c0 && point <= 0x09ff || point >= 0x0940 && point <= 0x097f) {
      mapped.push(character);
      continue;
    }
    if (point === virama) continue;
    mapped.push(character);
  }
  return {
    language,
    ipa: mapped.join("").replace(/\s+/g, " ").trim(),
    note: language === "bn"
      ? "Approximate Bengali grapheme-to-phoneme preview; dialect, conjuncts and lexical pronunciation may differ."
      : "Approximate Hindi grapheme-to-phoneme preview; schwa deletion, conjuncts, dialect and loanwords require lexical rules."
  };
}
