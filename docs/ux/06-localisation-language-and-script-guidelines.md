# Localisation, Language and Script Guidelines

- Status: Proposed language and script requirements

## 1. Supported languages and input styles

The product planning baseline includes Bengali, Banglish, Hindi, Hinglish and English. Banglish and Hinglish are common user input styles, not separate official UI scripts. The interface should preserve the user's chosen display language while understanding supported mixed-language queries.

## 2. Translation quality

- Translate interface labels, onboarding, help, validation and safety messages.
- Use human-reviewed translations for sensitive, legal, financial and consent text.
- Maintain a glossary for recurring service terms.
- Avoid machine-only translation for high-impact instructions without review.
- Keep meaning consistent across Android, web, notifications and AI Mitra.

## 3. Script and typography

- Bengali uses Eastern Nagari script; Hindi uses Devanagari.
- Verify conjunct shaping, vowel signs, reph, punctuation, numerals and mixed-script runs.
- Do not split grapheme clusters during truncation or cursor operations.
- Use fonts with appropriate script coverage and fallback.
- Test on low-cost Android devices, common browsers and assistive technologies.

## 4. Locale-sensitive data

Use locale-aware formatting for dates, numbers, currency, addresses and measurement units. Store canonical machine-readable values and render them according to user locale. Avoid ambiguous date formats in confirmations; spell out dates and currency in consequential reviews.

## 5. Input and search

Support native keyboards, transliteration input and mixed-script queries. Preserve original text when storing user content. Search normalisation must not alter stored records or conflate distinct names.

## 6. Language selection

Offer language choice during onboarding and in settings. Provide a visible way to change language at any time. Do not infer language solely from location or identity. Remember the selected preference across clients when the user chooses account sync.

## 7. Quality assurance

Use native-speaker review, terminology review, pseudo-localisation, layout expansion tests, screen-reader checks and end-to-end tests for each supported language. Maintain a process for reporting translation errors.
