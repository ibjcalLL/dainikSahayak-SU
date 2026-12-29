from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def _valid_resume(**overrides):
    payload = {
        "full_name": "Asha Das",
        "contact_details": "asha@example.test | +91 90000 00000",
        "professional_summary": "Entry-level office assistant with strong organisation skills.",
        "skills": "Communication; spreadsheets; customer support",
        "education": "B.A., Example College, 2024",
        "experience": "Intern, Example Office, 2023",
    }
    payload.update(overrides)
    return payload


def test_resume_draft_returns_editable_text_and_does_not_save():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_06/draft", json=_valid_resume())

    assert response.status_code == 200
    payload = response.json()
    assert payload["module_code"] == "mod_06"
    assert payload["module_name"] == "Job Biodata / Resume Builder"
    assert payload["language"] == "en"
    assert payload["editable_resume"].splitlines() == [
        "Asha Das",
        "asha@example.test | +91 90000 00000",
        "",
        "PROFESSIONAL SUMMARY",
        "Entry-level office assistant with strong organisation skills.",
        "",
        "KEY SKILLS",
        "Communication; spreadsheets; customer support",
        "",
        "EDUCATION",
        "B.A., Example College, 2024",
        "",
        "WORK EXPERIENCE",
        "Intern, Example Office, 2023",
    ]
    assert payload["persistence"] == "not_saved"
    assert "no PDF file is generated" in payload["notice"]


def test_resume_draft_rejects_whitespace_only_required_fields():
    for field in ("full_name", "contact_details", "professional_summary", "skills", "education"):
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/modules/mod_06/draft",
                json=_valid_resume(**{field: "   "}),
            )
        assert response.status_code == 422, field


def test_resume_draft_trims_required_and_optional_fields():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_06/draft",
            json=_valid_resume(
                full_name="  Asha Das  ",
                contact_details="  asha@example.test  ",
                professional_summary="  Organised and reliable office assistant.  ",
                skills="  Communication; spreadsheets  ",
                education="  B.A., Example College  ",
                experience="  Office intern  ",
            ),
        )

    assert response.status_code == 200
    draft = response.json()["editable_resume"]
    assert draft.startswith("Asha Das\nasha@example.test\n")
    assert "Organised and reliable office assistant." in draft
    assert "Office intern" in draft


def test_resume_draft_omits_empty_optional_experience():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_06/draft",
            json=_valid_resume(experience="   "),
        )

    assert response.status_code == 200
    draft = response.json()["editable_resume"]
    assert "WORK EXPERIENCE" not in draft


def test_resume_draft_omits_absent_optional_experience():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_06/draft", json=_valid_resume(experience=None))
    assert response.status_code == 200
    draft = response.json()["editable_resume"]
    assert "WORK EXPERIENCE" not in draft
    assert draft.endswith("B.A., Example College, 2024")

 
def test_resume_draft_rejects_null_and_bidi_override_characters():
    for field, value in (
        ("full_name", "Asha\\u0000Das"),
        ("professional_summary", "Reliable\\u202e assistant"),
        ("skills", "Hindi\\u2066; English\\u2069"),
    ):
        with TestClient(app) as client:
            response = client.post("/api/v1/modules/mod_06/draft", json=_valid_resume(**{field: value}))
        assert response.status_code == 422, field


def test_resume_draft_normalizes_unicode_and_preserves_indic_joiners():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_06/draft", json=_valid_resume(
            full_name="Cafe\\u0301 Das",
            skills="বাংলা\\u200d ভাষা; हिंदी\\u200c पाठ",
        ))
    assert response.status_code == 200
    result = response.json()["editable_resume"]
    assert "Café Das" in result
    assert "বাংলা\\u200d ভাষা" in result
    assert "हिंदी\\u200c पाठ" in result
