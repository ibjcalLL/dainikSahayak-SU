import pytest
from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "medicine_label": "Medicine entered by user",
    "schedule_text": "Use only the schedule confirmed by my clinician",
    "start_date": "2026-12-28",
    "end_date": "2027-01-10",
    "reminder_time": "08:30",
    "timezone_name": "Asia/Kolkata",
    "repeat_rule": "daily",
    "weekdays": [],
    "user_confirms_transcription": True,
}


def test_medicine_reminder_returns_review_only_preview_without_claiming_schedule():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_38/prepare", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_38"
    assert result["preview"]["timezone"] == "Asia/Kolkata"
    assert result["preview"]["local_time"] == "08:30"
    assert result["provenance"] == "user_entered_or_user_transcribed; not clinically verified"
    assert result["review_required"] is True
    assert result["record_saved"] is False
    assert result["notification_scheduled"] is False
    assert result["dose_event_logging"] == "not_available"
    assert "does not interpret instructions" in result["notice"]


def test_medicine_reminder_requires_user_confirmation_and_valid_timezone():
    with TestClient(app) as client:
        unconfirmed = client.post("/api/v1/modules/mod_38/prepare", json={**BASE, "user_confirms_transcription": False})
        invalid_zone = client.post("/api/v1/modules/mod_38/prepare", json={**BASE, "timezone_name": "Not/A_Real_Zone"})
    assert unconfirmed.status_code == 422
    assert invalid_zone.status_code == 422


def test_medicine_reminder_validates_weekday_rules_and_dates():
    weekly_without_days = {**BASE, "repeat_rule": "weekly"}
    invalid_weekday = {**BASE, "repeat_rule": "weekly", "weekdays": [0, 0]}
    bad_date = {**BASE, "end_date": "2026-01-01"}
    with TestClient(app) as client:
        a = client.post("/api/v1/modules/mod_38/prepare", json=weekly_without_days)
        b = client.post("/api/v1/modules/mod_38/prepare", json=invalid_weekday)
        c = client.post("/api/v1/modules/mod_38/prepare", json=bad_date)
    assert a.status_code == 422
    assert b.status_code == 422
    assert c.status_code == 422


def test_medicine_reminder_rejects_extra_sensitive_fields_and_control_text():
    secret = "999988887777"
    with TestClient(app) as client:
        extra = client.post("/api/v1/modules/mod_38/prepare", json={**BASE, "aadhaar_number": secret})
        unsafe = client.post("/api/v1/modules/mod_38/prepare", json={**BASE, "medicine_label": "Drug\u0000name"})
    assert extra.status_code == 422
    assert secret not in extra.text
    assert unsafe.status_code == 422


def test_medicine_reminder_rejects_weekdays_for_non_weekly_rule():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_38/prepare", json={**BASE, "weekdays": [0]})
    assert response.status_code == 422


@pytest.mark.parametrize("weekdays", [[True], [False], [1.5], ["2"]])
def test_medicine_reminder_rejects_coerced_non_integer_weekday_values(weekdays):
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_38/prepare",
            json={**BASE, "repeat_rule": "weekly", "weekdays": weekdays},
        )
    assert response.status_code == 422


@pytest.mark.parametrize("value", ["true", "false", 1, 0])
def test_medicine_reminder_rejects_coerced_transcription_confirmation(value):
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_38/prepare", json={**BASE, "user_confirms_transcription": value})
    assert response.status_code == 422
