from datetime import datetime, timedelta, timezone

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def _payload():
    now = datetime(2026, 12, 29, 10, 0, tzinfo=timezone.utc)
    return {
        "now": now.isoformat(),
        "tasks": [
            {"task_id": 1, "title": "Submit draft", "due_at": (now + timedelta(minutes=30)).isoformat()},
            {"task_id": 2, "title": "Completed task", "due_at": (now + timedelta(minutes=10)).isoformat(), "completed": True},
            {"task_id": 3, "title": "Outside window", "due_at": (now + timedelta(hours=3)).isoformat()},
        ],
        "rules": [{"rule_id": "remind-60", "window_minutes": 60}],
    }


def test_task_automation_returns_preview_proposals_only():
    with TestClient(app) as client:
        response = client.post("/api/v1/platform/task-automation/preview", json=_payload())
    assert response.status_code == 200
    result = response.json()
    assert result["capability_id"] == "SR03-20"
    assert result["proposal_count"] == 1
    assert result["proposals"][0]["task_id"] == 1
    assert result["execution"] == "not_executed"
    assert result["scheduling"] == "not_configured"
    assert result["persistence"] == "not_saved"


def test_task_automation_rejects_duplicate_ids_unknown_actions_and_naive_dates():
    payload = _payload()
    payload["tasks"].append(payload["tasks"][0])
    with TestClient(app) as client:
        duplicate = client.post("/api/v1/platform/task-automation/preview", json=payload)
    assert duplicate.status_code == 422

    payload = _payload()
    payload["rules"][0]["action"] = "send_payment"
    with TestClient(app) as client:
        unsafe_action = client.post("/api/v1/platform/task-automation/preview", json=payload)
    assert unsafe_action.status_code == 422

    payload = _payload()
    payload["tasks"][0]["due_at"] = "2026-12-29T10:30:00"
    with TestClient(app) as client:
        naive_time = client.post("/api/v1/platform/task-automation/preview", json=payload)
    assert naive_time.status_code == 422


def test_task_automation_rejects_extra_fields_and_bounded_overflow():
    payload = _payload()
    payload["rules"][0]["user_id"] = "another-account"
    with TestClient(app) as client:
        response = client.post("/api/v1/platform/task-automation/preview", json=payload)
    assert response.status_code == 422

    payload = _payload()
    payload["rules"][0]["window_minutes"] = 10081
    with TestClient(app) as client:
        response = client.post("/api/v1/platform/task-automation/preview", json=payload)
    assert response.status_code == 422
