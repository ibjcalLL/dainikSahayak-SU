import unicodedata
from datetime import datetime, timezone


def _clean_text(value: str, *, maximum: int) -> str:
    if not isinstance(value, str):
        raise ValueError("Text values must be strings.")
    value = unicodedata.normalize("NFC", value).strip()
    if not value or len(value) > maximum:
        raise ValueError("Text is blank or exceeds the allowed length.")
    if any(unicodedata.category(ch) in {"Cc", "Cs"} for ch in value):
        raise ValueError("Control characters are not allowed.")
    return value


def prepare_document_export(title: str, body: str, *, locale: str = "en") -> dict:
    """Prepare a reviewable UTF-8 text export descriptor; does not claim PDF output."""
    clean_title = _clean_text(title, maximum=160)
    clean_body = _clean_text(body, maximum=100_000)
    clean_locale = _clean_text(locale, maximum=20)
    return {
        "title": clean_title,
        "body": clean_body,
        "locale": clean_locale,
        "encoding": "UTF-8",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "format_available": "plain_text",
        "pdf_export": "not_available",
        "review_required": True,
        "persisted": False,
        "notice": "Preparation only. Review the content before saving, printing or sharing.",
    }
