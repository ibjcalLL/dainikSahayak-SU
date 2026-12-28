from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_five_new_sr04_module_routes_are_registered():
    with TestClient(app) as client:
        paths = client.get("/openapi.json").json()["paths"]
    assert "/api/v1/modules/mod_09/preview" in paths
    assert "/api/v1/modules/mod_39/preview" in paths
    assert "/api/v1/modules/mod_40/event/preview" in paths
    assert "/api/v1/modules/mod_41/prepare" in paths
    assert "/api/v1/modules/mod_42/search" in paths


def test_five_new_sr04_module_workflows_are_reachable_through_unified_api():
    with TestClient(app) as client:
        responses = [
            client.post("/api/v1/modules/mod_09/preview", json={
                "employee_label": "Worker A", "pay_period_start": "2026-12-01", "pay_period_end": "2026-12-31",
                "earnings": [{"label": "Basic", "amount_inr": "20000.00"}],
                "deductions": [{"label": "Advance", "amount_inr": "1000.00"}],
            }),
            client.post("/api/v1/modules/mod_39/preview", json={
                "items": [{"item": "Rice", "quantity": "2", "unit": "kg", "estimated_unit_price_inr": "60.00"}],
            }),
            client.post("/api/v1/modules/mod_40/event/preview", json={
                "title": "Family meeting", "starts_at": "2027-01-02T10:00:00+05:30",
                "ends_at": "2027-01-02T11:00:00+05:30", "timezone_name": "Asia/Kolkata",
            }),
            client.post("/api/v1/modules/mod_41/prepare", json={
                "biller_label": "Electricity Board", "bill_category": "electricity",
                "masked_reference": "XXXX1234", "due_date": "2027-01-10",
            }),
            client.post("/api/v1/modules/mod_42/search", json={
                "query": "student", "jurisdiction": "West Bengal",
                "listings": [{"scheme_name": "Student Support Scheme", "jurisdiction": "West Bengal",
                    "category": "education", "official_source_url": "https://example.gov.in/scheme",
                    "published_or_updated": "2026-10-01"}],
            }),
        ]
    assert all(response.status_code == 200 for response in responses)
    assert responses[0].json()["payment_status"] == "not_verified"
    assert responses[1].json()["purchase_order_created"] is False
    assert responses[2].json()["notification_status"] == "not_scheduled"
    assert responses[3].json()["payment_initiated"] is False
    assert responses[4].json()["eligibility_decision"] == "not_provided"
