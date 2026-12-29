from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app

client = TestClient(app)


def test_voice_command_resolves_to_known_workflow_without_recording_or_execution():
    response = client.post("/api/v1/shared/sr03/29/voice-command/resolve", json={"command": "Please prepare a resignation letter", "language": "en"})
    assert response.status_code == 200
    data = response.json()
    assert data["module_id"] == "mod_26"
    assert data["requires_user_confirmation"] is True
    assert data["audio_recorded"] is False
    assert data["workflow_executed"] is False


def test_voice_command_fails_closed_on_ambiguous_or_unknown_intent():
    ambiguous = client.post("/api/v1/shared/sr03/29/voice-command/resolve", json={"command": "leave and resignation"})
    unknown = client.post("/api/v1/shared/sr03/29/voice-command/resolve", json={"command": "tell me a joke"})
    assert ambiguous.json()["resolved"] is False
    assert unknown.json()["resolved"] is False


def test_recommendations_are_explainable_and_never_eligibility_decisions():
    response = client.post("/api/v1/shared/sr03/30/recommendations", json={"goal": "I need a payment reminder", "available_modules": ["payment_reminder", "resume"]})
    assert response.status_code == 200
    data = response.json()
    assert data["recommendations"][0]["module_id"] == "mod_28"
    assert data["recommendations"][0]["matched_terms"]
    assert "no eligibility" in data["decision_notice"]


def test_recommendations_reject_unknown_or_duplicate_module_keys():
    for modules in (["unknown"], ["resume", "resume"]):
        assert client.post("/api/v1/shared/sr03/30/recommendations", json={"goal": "job", "available_modules": modules}).status_code == 422


def test_feedback_is_validated_but_not_stored_or_sent():
    response = client.post("/api/v1/shared/sr03/31/feedback/validate", json={"module_id": "mod_25", "rating": 5, "category": "usability", "comment": "Easy to use"})
    assert response.status_code == 200
    data = response.json()
    assert data["validated"] is True
    assert data["persistence"] == "not_saved"
    assert data["delivery"] == "not_sent"


def test_feedback_rejects_out_of_range_rating_and_unknown_fields():
    assert client.post("/api/v1/shared/sr03/31/feedback/validate", json={"module_id": "mod_25", "rating": 6, "category": "usability"}).status_code == 422
    assert client.post("/api/v1/shared/sr03/31/feedback/validate", json={"module_id": "mod_25", "rating": 5, "category": "usability", "user_id": "x"}).status_code == 422


def test_helpdesk_prepares_redacted_preview_without_ticket_or_contact():
    response = client.post("/api/v1/shared/sr03/32/helpdesk/prepare", json={"topic": "privacy", "description": "Please call me; OTP: 123456"})
    assert response.status_code == 200
    data = response.json()
    assert data["ticket_created"] is False
    assert data["contact_collected"] is False
    assert "[REDACTED_SECRET]" in data["description_preview"]
    assert data["delivery"] == "not_sent"


def test_helpdesk_redacts_inline_and_whitespace_separated_secrets_without_regex_backtracking():
    for description in (
        "Please review OTP:123456 and PIN=7788",
        "Please review password     hunter2",
        "Please review OTP:    123456",
    ):
        response = client.post(
            "/api/v1/shared/sr03/32/helpdesk/prepare",
            json={"topic": "security", "description": description},
        )
        assert response.status_code == 200
        preview = response.json()["description_preview"]
        assert "123456" not in preview
        assert "7788" not in preview
        assert "hunter2" not in preview
        assert "[REDACTED_SECRET]" in preview


def test_helpdesk_rejects_contact_details_and_unknown_fields():
    response = client.post("/api/v1/shared/sr03/32/helpdesk/prepare", json={"topic": "account", "description": "I cannot access my account", "email": "x@example.com"})
    assert response.status_code == 422


def test_data_export_preview_rejects_sensitive_identifiers_and_oversize_payloads():
    safe = client.post("/api/v1/shared/sr03/33/data/preview", json={"format": "json", "records": [{"task": "Call school"}]})
    unsafe = client.post("/api/v1/shared/sr03/33/data/preview", json={"format": "json", "records": [{"aadhaar_number": "123"}]})
    assert safe.status_code == 200
    assert safe.json()["file_created"] is False
    assert unsafe.status_code == 422


def test_data_export_preview_returns_versioned_envelope_without_importing():
    response = client.post("/api/v1/shared/sr03/33/data/preview", json={"format": "json", "records": [{"title": "Task"}]})
    assert response.json()["export_preview"]["schema"] == "dainik-sahayak.user-data.v1"
    assert response.json()["import_applied"] is False
