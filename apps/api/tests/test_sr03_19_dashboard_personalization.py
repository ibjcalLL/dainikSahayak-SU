from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_dashboard_layout_accepts_user_selected_widgets_without_claiming_persistence():
    with TestClient(app) as client:
        response = client.post("/api/v1/platform/dashboard/layout/validate", json={
            "widgets": ["tasks", "reminders", "service_shortcuts"],
            "hidden_widgets": ["weather_summary"],
            "compact_mode": True,
        })
    assert response.status_code == 200
    result = response.json()
    assert result["capability_id"] == "SR03-19"
    assert result["personalisation"] == "user_selected"
    assert result["persistence"] == "not_saved"
    assert result["layout"]["widgets"] == ["tasks", "reminders", "service_shortcuts"]


def test_dashboard_layout_rejects_unknown_widgets_and_extra_fields():
    with TestClient(app) as client:
        unknown = client.post("/api/v1/platform/dashboard/layout/validate", json={
            "widgets": ["private_messages"],
        })
        extra = client.post("/api/v1/platform/dashboard/layout/validate", json={
            "widgets": ["tasks"], "user_id": "other-account",
        })
    assert unknown.status_code == 422
    assert extra.status_code == 422


def test_dashboard_layout_rejects_duplicate_and_overlapping_widgets():
    with TestClient(app) as client:
        duplicate = client.post("/api/v1/platform/dashboard/layout/validate", json={
            "widgets": ["tasks", "tasks"],
        })
        overlap = client.post("/api/v1/platform/dashboard/layout/validate", json={
            "widgets": ["tasks"], "hidden_widgets": ["tasks"],
        })
    assert duplicate.status_code == 422
    assert overlap.status_code == 422
