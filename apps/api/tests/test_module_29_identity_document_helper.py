from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_identity_document_guide_returns_general_checklist_without_collecting_identity_data():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_29/guide",
            json={
                "document_type": "aadhaar",
                "task": "update_contact",
                "language": "en",
                "applicant_is_adult": True,
            },
        )
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_29"
    assert result["issuing_authority"] == "UIDAI"
    assert result["personal_data_collected"] is False
    assert result["application_submitted"] is False
    assert result["document_verified"] is False
    assert len(result["checklist"]) == 3
    assert "Never enter Aadhaar, PAN or voter ID numbers" in result["notice"]


def test_identity_document_guide_supports_each_document_and_task():
    with TestClient(app) as client:
        for document_type in ("aadhaar", "pan", "voter_id"):
            for task in (
                "update_contact",
                "correct_details",
                "download_or_reprint",
                "check_application",
            ):
                response = client.post(
                    "/api/v1/modules/mod_29/guide",
                    json={
                        "document_type": document_type,
                        "task": task,
                        "language": "bn",
                        "applicant_is_adult": True,
                    },
                )
                assert response.status_code == 200
                assert response.json()["checklist"]


def test_identity_document_guide_requires_adult_confirmation():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_29/guide",
            json={
                "document_type": "pan",
                "task": "check_application",
                "applicant_is_adult": False,
            },
        )
    assert response.status_code == 200
    assert response.json()["guide_available"] is False
    assert response.json()["personal_data_collected"] is False


def test_identity_document_guide_rejects_identifiers_and_unknown_fields():
    with TestClient(app) as client:
        identifier = client.post(
            "/api/v1/modules/mod_29/guide",
            json={
                "document_type": "aadhaar",
                "task": "correct_details",
                "applicant_is_adult": True,
                "aadhaar_number": "123456789012",
            },
        )
        invalid = client.post(
            "/api/v1/modules/mod_29/guide",
            json={
                "document_type": "passport",
                "task": "correct_details",
                "applicant_is_adult": True,
            },
        )
    assert identifier.status_code == 422
    assert invalid.status_code == 422


def test_identity_document_guide_requires_json_boolean_for_adult_confirmation():
    for value in ("true", "false", 1, 0):
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/modules/mod_29/guide",
                json={
                    "document_type": "aadhaar",
                    "task": "update_contact",
                    "applicant_is_adult": value,
                },
            )
        assert response.status_code == 422, repr(value)


def test_module_exposes_reviewable_assumption_metadata():
    payload = {
        "document_type": "aadhaar",
        "task": "update_contact",
        "language": "en",
        "applicant_is_adult": True,
    }
    with TestClient(app) as client:
        result = client.post("/api/v1/modules/mod_29/guide", json=payload).json()
    assert result["module_code"] == "mod_29"
    assert result["adult_confirmation"] == "confirmed"
    assert result["guidance_scope"] == "general_preparation_checklist"
    assert result["issuer_status_checked"] is False
