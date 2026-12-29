# Indic OCR script support — implementation boundary

Date: 2026-12-29

## Repository finding
The existing shared OCR capability validates untrusted provider-returned text only. It does not invoke an OCR engine, and the previous contract had no explicit language or script hints. Existing Indic font CSS and Unicode smoke fixtures concern rendering, not image-to-text extraction.

## Change
The OCR result validator now accepts explicit language hints for Assamese, Bengali, English, Gujarati, Hindi, Kannada, Malayalam, Marathi, Nepali, Odia, Punjabi, Sanskrit, Tamil, Telugu and Urdu, plus script-only hints for Bengali, Devanagari, Gujarati, Gurmukhi, Odia, Tamil, Telugu, Kannada, Malayalam, Meetei Mayek, Ol Chiki, Latin and Arabic. It returns a provider-neutral script label and a conventional OCR engine language code for mapped language hints. Mixed-script text is preserved; no transliteration or automatic language inference is performed.

## Important limits
- This is metadata/contract support, not OCR execution.
- No OCR engine, trained language packs, provider credentials or document-upload pipeline are installed or approved by this change.
- `engine_available` and `ocr_engine_invoked` remain false; consumers must not present this as completed extraction.
- OCR output remains untrusted, requires human review, and never verifies identity or document authenticity.
- Actual Indic OCR quality needs representative synthetic document-image fixtures, script/language-specific accuracy evaluation, and privacy/security/provider review before production claims.

## Verification
Tests cover language-to-script mappings for ten Indic languages, script-only hints for Meetei Mayek, mixed-script preservation, unsupported/conflicting hints and existing untrusted-output boundaries. CI evidence is pending.
