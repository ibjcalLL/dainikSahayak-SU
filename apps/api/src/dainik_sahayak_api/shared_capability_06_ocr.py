import unicodedata


def validate_ocr_result(text: str, confidence: float, *, source_kind: str) -> dict:
    """Validate untrusted OCR-provider output; this function does not perform OCR."""
    if not isinstance(text, str):
        raise ValueError("OCR text must be a string.")
    if not isinstance(confidence, (int, float)) or isinstance(confidence, bool):
        raise ValueError("Confidence must be numeric.")
    if not 0 <= confidence <= 1:
        raise ValueError("Confidence must be between 0 and 1.")
    if source_kind not in {"camera_capture", "uploaded_image", "scanned_pdf"}:
        raise ValueError("Unsupported OCR source kind.")
    cleaned = unicodedata.normalize("NFC", text)
    if len(cleaned) > 50_000:
        raise ValueError("OCR text exceeds the review limit.")
    if any(unicodedata.category(ch) in {"Cc", "Cs"} and ch not in "\n\t\r" for ch in cleaned):
        raise ValueError("OCR text contains unsupported control characters.")
    return {
        "text": cleaned,
        "confidence": float(confidence),
        "source_kind": source_kind,
        "provenance": "untrusted_ocr_provider_output",
        "human_review_required": True,
        "identity_verified": False,
        "document_authenticity_verified": False,
        "persisted": False,
    }
