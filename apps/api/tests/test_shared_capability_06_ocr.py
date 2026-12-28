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
        validate_ocr_result("bad\x00text", 0.5, source_kind="scanned_pdf")
