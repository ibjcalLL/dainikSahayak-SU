from datetime import date

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "adult_confirmed": True,
    "full_name": "Ananya Sen",
    "preferred_language": "বাংলা",
    "education_summary": "Bachelor's degree, as reported by the profile owner.",
    "work_summary": None,
    "interests": "Reading and gardening",
    "family_details": None,
    "contact_details": None,
}


def test_biodata_draft_contains_only_user_supplied_optional_fields_and_private_status():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_27/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_27"
    assert result["generated_on"] == date.today().isoformat()
    assert "Name: Ananya Sen" in result["draft"]
    assert "Education: Bachelor's degree" in result["draft"]
    assert "Interests: Reading and gardening" in result["draft"]
    assert "Work:" not in result["draft"]
    assert "Family details" not in result["draft"]
    assert result["data_provenance"] == "user_reported_unverified"
    assert result["persistence"] == "not_saved"
    assert result["sharing"] == "not_performed"


def test_biodata_requires_adult_confirmation_and_rejects_unknown_fields():
    with TestClient(app) as client:
        underage = client.post("/api/v1/modules/mod_27/draft", json={**BASE, "adult_confirmed": False})
        unknown = client.post("/api/v1/modules/mod_27/draft", json={**BASE, "compatibility_score": 99})
    assert underage.status_code == 422
    assert unknown.status_code == 422


def test_biodata_rejects_unsafe_format_controls_but_preserves_indic_joiners():
    with TestClient(app) as client:
        unsafe = client.post("/api/v1/modules/mod_27/draft", json={**BASE, "full_name": "Ananya\u202eSen"})
        valid_joiner = client.post("/api/v1/modules/mod_27/draft", json={**BASE, "full_name": "ক্‌ষ"})
    assert unsafe.status_code == 422
    assert valid_joiner.status_code == 200


def test_biodata_draft_disclaims_verification_and_forbids_sensitive_trait_scoring():
    with TestClient(app) as client:
        result = client.post("/api/v1/modules/mod_27/draft", json=BASE).json()
    assert "none have been independently verified" in result["draft"]
    assert "does not assess compatibility" in result["draft"]
    assert "sensitive-trait inference" in result["draft"]


def test_biodata_requires_an_actual_boolean_adult_confirmation():
    with TestClient(app) as client:
        responses = [
            client.post("/api/v1/modules/mod_27/draft", json={**BASE, "adult_confirmed": value})
            for value in ("true", "false", 1, 0)
        ]
    assert all(response.status_code == 422 for response in responses)


def test_module_exposes_reviewable_assumption_metadata():
    with TestClient(app) as client:
        result = client.post("/api/v1/modules/mod_27/draft", json=BASE).json()
    assert result["module_code"] == "mod_27"
    assert result["included_sections"] == ["education", "interests"]
    assert result["optional_section_count"] == "2"
