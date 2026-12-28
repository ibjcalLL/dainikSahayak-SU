import pytest

from dainik_sahayak_api.shared_capability_05_documents import prepare_document_export


def test_document_export_preparation_is_utf8_review_only():
    result = prepare_document_export("বাংলা আবেদন", "নমস্কার", locale="bn-IN")
    assert result["encoding"] == "UTF-8"
    assert result["format_available"] == "plain_text"
    assert result["pdf_export"] == "not_available"
    assert result["persisted"] is False
    assert result["review_required"] is True


@pytest.mark.parametrize("title,body", [("", "body"), ("title", ""), ("x" * 161, "body"), ("title", "x" * 100001)])
def test_document_export_rejects_blank_or_oversized_content(title, body):
    with pytest.raises(ValueError):
        prepare_document_export(title, body)


def test_document_export_rejects_control_characters():
    with pytest.raises(ValueError):
        prepare_document_export("title", "hello\x00world")
