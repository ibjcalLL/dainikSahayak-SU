from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_initial_sr04_module_slices_are_mounted_in_the_unified_api():
    with TestClient(app) as client:
        paths = client.get("/openapi.json").json()["paths"]

    assert "/api/v1/modules/mod_03/prepare" in paths
    assert "/api/v1/modules/mod_04/draft" in paths
    assert "/api/v1/modules/mod_05/draft" in paths
    assert "/api/v1/modules/mod_07/preview" in paths
    assert "/api/v1/modules/mod_08/preview" in paths


def test_mounted_module_workflows_keep_non_provider_and_non_persistent_boundaries():
    with TestClient(app) as client:
        mod03 = client.post("/api/v1/modules/mod_03/prepare", json={"incident_kind": "lost_card"})
        mod04 = client.post("/api/v1/modules/mod_04/draft", json={
            "agreement_kind": "residential", "landlord_name": "Asha Das",
            "tenant_name": "Ravi Sen", "property_description": "Flat 2B, Example Road",
            "start_date": "2027-01-01", "end_date": "2027-12-31",
            "monthly_rent_inr": "12500.00", "security_deposit_inr": "25000.00",
            "notice_period_days": 30,
        })
        mod05 = client.post("/api/v1/modules/mod_05/draft", json={
            "incident_type": "document", "item_description": "Identity card",
        })
        mod07 = client.post("/api/v1/modules/mod_07/preview", json={
            "seller_name": "Example Store",
            "lines": [{"description": "Rice", "quantity": "2", "unit_price_inr": "45.25"}],
        })
        mod08 = client.post("/api/v1/modules/mod_08/preview", json={
            "customer_alias": "Customer A",
            "entries": [{"entry_type": "credit", "amount_inr": "100.00", "entry_date": "2026-12-01"}],
        })

    assert all(response.status_code == 200 for response in (mod03, mod04, mod05, mod07, mod08))
    assert mod03.json()["official_status"] == "not_verified"
    assert mod04.json()["document_status"] == "editable_draft"
    assert mod05.json()["submission_status"] == "not_submitted"
    assert mod07.json()["tax_status"] == "not_calculated"
    assert mod08.json()["persistence"] == "not_saved"
