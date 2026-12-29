import pytest

from dainik_sahayak_api.shared_capability_06_ocr import validate_ocr_result


def test_ocr_output_is_untrusted_and_requires_review():
    result = validate_ocr_result("नाम: বাংলা", 0.98, source_kind="camera_capture")
    assert result["human_review_required"] is True
    assert result["identity_verified"] is False
    assert result["document_authenticity_verified"] is False
    assert result["persisted"] is False


@pytest.mark.parametrize("confidence", [-0.1, 1.1, True, "0.8"])
def test_ocr_confidence_must_be_a_real_number_in_range(confidence):
    with pytest.raises(ValueError):
        validate_ocr_result("text", confidence, source_kind="uploaded_image")


def test_ocr_rejects_unknown_source_and_control_characters():
    with pytest.raises(ValueError):
        validate_ocr_result("text", 0.5, source_kind="unknown")
    with pytest.raises(ValueError):
        validate_ocr_result("bad\\x00text", 0.5, source_kind="scanned_pdf")


@pytest.mark.parametrize(
    ("language", "script", "engine_code", "sample"),
    [
        ("bn", "Bengali", "ben", "বাংলা ভাষা"),
        ("as", "Bengali", "asm", "অসমীয়া ভাষা"),
        ("hi", "Devanagari", "hin", "हिन्दी भाषा"),
        ("gu", "Gujarati", "guj", "ગુજરાતી ભાષા"),
        ("or", "Odia", "ori", "ଓଡ଼ିଆ ଭାଷା"),
        ("pa", "Gurmukhi", "pan", "ਪੰਜਾਬੀ ਭਾਸ਼ਾ"),
        ("ta", "Tamil", "tam", "தமிழ் மொழி"),
        ("te", "Telugu", "tel", "తెలుగు భాష"),
        ("kn", "Kannada", "kan", "ಕನ್ನಡ ಭಾಷೆ"),
        ("ml", "Malayalam", "mal", "മലയാളം ഭാഷ"),
    ],
)
def test_indic_language_hints_preserve_script_and_engine_metadata(language, script, engine_code, sample):
    result = validate_ocr_result(sample, 0.9, source_kind="uploaded_image", language_hint=language)
    assert result["text"] == sample
    assert result["script_hint"] == script
    assert result["engine_language_code"] == engine_code
    assert result["engine_available"] is False
    assert result["ocr_engine_invoked"] is False
    assert result["human_review_required"] is True


def test_explicit_script_hint_can_be_used_without_language_detection():
    result = validate_ocr_result(
        "ꯃꯤꯇꯩꯂꯣꯟ", 0.8, source_kind="camera_capture", script_hint="Meetei_Mayek"
    )
    assert result["script_hint"] == "Meetei_Mayek"
    assert result["language_hint"] is None
    assert result["engine_language_code"] is None


def test_mixed_script_text_is_preserved_without_forced_transliteration():
    text = "বাংলা text અને English"
    result = validate_ocr_result(text, 0.7, source_kind="scanned_pdf", language_hint="bn")
    assert result["text"] == text
    assert result["script_hint"] == "Bengali"


def test_unsupported_or_conflicting_script_hints_are_rejected():
    with pytest.raises(ValueError):
        validate_ocr_result("text", 0.8, source_kind="uploaded_image", language_hint="xx")
    with pytest.raises(ValueError):
        validate_ocr_result("text", 0.8, source_kind="uploaded_image", script_hint="Unknown")
    with pytest.raises(ValueError):
        validate_ocr_result("বাংলা", 0.8, source_kind="uploaded_image", language_hint="bn", script_hint="Devanagari")
