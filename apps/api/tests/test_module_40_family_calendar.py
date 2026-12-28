from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.modules.family_calendar import router

app = FastAPI()
app.include_router(router)


def test_family_calendar_preview_defaults_private_and_does_not_schedule():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_40/event/preview", json={
            "title": "Family meeting", "starts_at": "2027-01-02T10:00:00+05:30",
            "ends_at": "2027-01-02T11:00:00+05:30", "timezone_name": "Asia/Kolkata",
        })
    assert response.status_code == 200
    assert response.json()["visibility"] == "private"
    assert response.json()["notification_status"] == "not_scheduled"
    assert response.json()["persisted"] is False


def test_family_calendar_rejects_naive_time_and_implicit_sharing():
    with TestClient(app) as client:
        naive = client.post("/api/v1/modules/mod_40/event/preview", json={
            "title": "Meeting", "starts_at": "2027-01-02T10:00:00",
            "ends_at": "2027-01-02T11:00:00", "timezone_name": "Asia/Kolkata",
        })
        implicit = client.post("/api/v1/modules/mod_40/event/preview", json={
            "title": "Meeting", "starts_at": "2027-01-02T10:00:00+05:30",
            "ends_at": "2027-01-02T11:00:00+05:30", "timezone_name": "Asia/Kolkata",
            "visibility": "selected_members",
        })
    assert naive.status_code == 422
    assert implicit.status_code == 422
