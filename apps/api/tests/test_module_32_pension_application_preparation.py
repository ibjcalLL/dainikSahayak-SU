import pytest

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_pension_preparation_returns_user_reviewed_checklist_without_eligibility_claims():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_32/prepare",
            json={
                "jurisdiction": "West Bengal, India",
                "scheme_label": "User-selected pension scheme",
                "applicant_display_name": "পরীক্ষার নাম",
                "document_labels": ["Address proof", "Bank passbook copy"],
                "workflow_stage": "documents_gathered",
            },
        )
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_32"
    assert result["applicant_display_name_user_entered"] == "পরীক্ষার নাম"
    assert result["document_labels_user_reported"] == ["Address proof", "Bank passbook copy"]
    assert result["eligibility_assessed"] is False
    assert result["pension_approved"] is False
    assert result["application_submitted"] is False
    assert result["provider_status"] == "not_connected"
    assert result["persistence"] == "not_saved"
    assert "does not determine eligibility" in result["notice"]


def test_pension_preparation_preserves_indic_join_controls_and_normalizes_unicode():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_32/prepare",
            json={
                "jurisdiction": "West Bengal",
                "scheme_label": "বাংলা পেনশন",
                "applicant_display_name": "কর্মী\u200dপরীক্ষা",
            },
        )
    assert response.status_code == 200
    assert response.json()["applicant_display_name_user_entered"] == "কর্মী\u200dপরীক্ষা"


def test_pension_preparation_rejects_bidi_controls_and_unknown_sensitive_fields():
    with TestClient(app) as client:
        unsafe = client.post(
            "/api/v1/modules/mod_32/prepare",
            json={
                "jurisdiction": "West Bengal",
                "scheme_label": "Pension",
                "applicant_display_name": "Name\u202e",
            },
        )
        extra = client.post(
            "/api/v1/modules/mod_32/prepare",
            json={
                "jurisdiction": "West Bengal",
                "scheme_label": "Pension",
                "aadhaar_number": "000000000000",
            },
        )
    assert unsafe.status_code == 422
    assert extra.status_code == 422


def test_pension_preparation_rejects_duplicate_or_oversized_document_labels():
    with TestClient(app) as client:
        duplicate = client.post(
            "/api/v1/modules/mod_32/prepare",
            json={
                "jurisdiction": "West Bengal",
                "scheme_label": "Pension",
                "document_labels": ["Address proof", "address proof"],
            },
        )
        oversized = client.post(
            "/api/v1/modules/mod_32/prepare",
            json={
                "jurisdiction": "West Bengal",
                "scheme_label": "Pension",
                "document_labels": ["D" * 81],
            },
        )
    assert duplicate.status_code == 422
    assert oversized.status_code == 422


def test_pension_preparation_exposes_document_count_and_notes_presence():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_32/prepare",
            json={"jurisdiction": "West Bengal", "scheme_label": "Pension",
                  "document_labels": ["Address proof", "Bank passbook"], "user_notes": "Review branch details"},
        )
    assert response.status_code == 200
    assert response.json()["document_label_count"] == "2"
    assert response.json()["user_notes_provided"] is True


def test_pension_preparation_rejects_blank_document_labels():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_32/prepare", json={"jurisdiction": "West Bengal", "scheme_label": "Pension", "document_labels": ["   "]})
    assert response.status_code == 422


@pytest.mark.parametrize("label", [123, True, None])
def test_pension_preparation_rejects_non_string_document_labels(label):
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_32/prepare", json={
            "jurisdiction": "West Bengal", "scheme_label": "Pension", "document_labels": [label],
        })
    assert response.status_code == 422
