import unicodedata

# Language tags and script hints are metadata for a future OCR adapter. They do
# not imply that an OCR engine or trained language data is installed.
_LANGUAGE_PROFILES = {
    "as": {"script": "Bengali", "engine_code": "asm"},
    "bn": {"script": "Bengali", "engine_code": "ben"},
    "en": {"script": "Latin", "engine_code": "eng"},
    "gu": {"script": "Gujarati", "engine_code": "guj"},
    "hi": {"script": "Devanagari", "engine_code": "hin"},
    "kn": {"script": "Kannada", "engine_code": "kan"},
    "ml": {"script": "Malayalam", "engine_code": "mal"},
    "mr": {"script": "Devanagari", "engine_code": "mar"},
    "ne": {"script": "Devanagari", "engine_code": "nep"},
    "or": {"script": "Odia", "engine_code": "ori"},
    "pa": {"script": "Gurmukhi", "engine_code": "pan"},
    "sa": {"script": "Devanagari", "engine_code": "san"},
    "ta": {"script": "Tamil", "engine_code": "tam"},
    "te": {"script": "Telugu", "engine_code": "tel"},
    "ur": {"script": "Arabic", "engine_code": "urd"},
}
_SUPPORTED_SCRIPTS = {
    "Arabic", "Bengali", "Devanagari", "Gujarati", "Gurmukhi",
    "Kannada", "Latin", "Malayalam", "Meetei_Mayek", "Odia",
    "Ol_Chiki", "Tamil", "Telugu",
}


def validate_ocr_result(
    text: str,
    confidence: float,
    *,
    source_kind: str,
    language_hint: str | None = None,
    script_hint: str | None = None,
) -> dict:
    """Validate untrusted OCR output and preserve optional Indic language metadata.

    This function does not perform OCR, detect a language, download language
    packs, or claim that a provider supports the selected script.
    """
    if not isinstance(text, str):
        raise ValueError("OCR text must be a string.")
    if not isinstance(confidence, (int, float)) or isinstance(confidence, bool):
        raise ValueError("Confidence must be numeric.")
    if not 0 <= confidence <= 1:
        raise ValueError("Confidence must be between 0 and 1.")
    if source_kind not in {"camera_capture", "uploaded_image", "scanned_pdf"}:
        raise ValueError("Unsupported OCR source kind.")
    if language_hint is not None and language_hint not in _LANGUAGE_PROFILES:
        raise ValueError("Unsupported OCR language hint.")
    if script_hint is not None and script_hint not in _SUPPORTED_SCRIPTS:
        raise ValueError("Unsupported OCR script hint.")

    profile = _LANGUAGE_PROFILES.get(language_hint) if language_hint else None
    resolved_script = script_hint or (profile["script"] if profile else None)
    if profile and script_hint and script_hint != profile["script"]:
        raise ValueError("Language and script hints do not match.")

    cleaned = unicodedata.normalize("NFC", text)
    if len(cleaned) > 50_000:
        raise ValueError("OCR text exceeds the review limit.")
    if any(unicodedata.category(ch) in {"Cc", "Cs"} and ch not in "\n\t\r" for ch in cleaned):
        raise ValueError("OCR text contains unsupported control characters.")
    return {
        "text": cleaned,
        "confidence": float(confidence),
        "source_kind": source_kind,
        "language_hint": language_hint,
        "script_hint": resolved_script,
        "script_hint_source": "user_selected" if (language_hint or script_hint) else "not_supplied",
        "engine_language_code": profile["engine_code"] if profile else None,
        "engine_available": False,
        "ocr_engine_invoked": False,
        "provenance": "untrusted_ocr_provider_output",
        "human_review_required": True,
        "identity_verified": False,
        "document_authenticity_verified": False,
        "persisted": False,
    }
