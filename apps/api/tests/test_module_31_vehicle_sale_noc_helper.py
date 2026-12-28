import pytest

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_vehicle_sale_draft_is_private_and_does_not_claim_official_status():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_31/draft",
            json={
                "seller_name": "A Seller",
                "buyer_name": "B Buyer",
                "vehicle_description": "Blue hatchback",
                "sale_date": "2026-12-27",
                "consideration_amount": "250000.00",
                "finance_status": "unknown",
            },
        )
    assert response.status_code == 200
    result = response.json()
    assert result["document_type"] == "private_draft_not_statutory_noc"
    assert "A Seller" in result["draft"]
    assert result["consideration_amount_user_entered"] == "250000.00"
    assert result["signature_applied"] is False
    assert result["ownership_verified"] is False
    assert result["loan_cleared"] is False
    assert result["rc_transferred"] is False
    assert result["application_submitted"] is False
    assert result["persistence"] == "not_saved"


def test_vehicle_sale_draft_allows_optional_consideration_and_indic_text():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_31/draft",
            json={
                "seller_name": "বিক্রেতা",
                "buyer_name": "खरीदार",
                "vehicle_description": "ব্যক্তিগত গাড়ি",
                "sale_date": "2026-12-27",
            },
        )
    assert response.status_code == 200
    assert response.json()["consideration_amount_user_entered"] is None


def test_vehicle_transfer_checklist_distinguishes_finance_status():
    with TestClient(app) as client:
        financed = client.post(
            "/api/v1/modules/mod_31/transfer-checklist",
            json={"finance_status": "financed", "jurisdiction": "West Bengal, India"},
        )
        unknown = client.post(
            "/api/v1/modules/mod_31/transfer-checklist",
            json={"finance_status": "unknown", "jurisdiction": "West Bengal, India"},
        )
    assert financed.status_code == 200
    assert unknown.status_code == 200
    assert any("lender" in item.lower() for item in financed.json()["checklist"])
    assert any("Confirm directly" in item for item in unknown.json()["checklist"])
    assert financed.json()["rto_noc_issued"] is False
    assert financed.json()["rc_transferred"] is False


def test_vehicle_module_rejects_identifiers_unknown_fields_and_unsafe_text():
    with TestClient(app) as client:
        identifier = client.post(
            "/api/v1/modules/mod_31/draft",
            json={
                "seller_name": "A Seller",
                "buyer_name": "B Buyer",
                "vehicle_description": "Car",
                "sale_date": "2026-12-27",
                "registration_number": "WB00AB1234",
            },
        )
        unsafe = client.post(
            "/api/v1/modules/mod_31/draft",
            json={
                "seller_name": "A\u202eSeller",
                "buyer_name": "B Buyer",
                "vehicle_description": "Car",
                "sale_date": "2026-12-27",
            },
        )
        bad_amount = client.post(
            "/api/v1/modules/mod_31/draft",
            json={
                "seller_name": "A Seller",
                "buyer_name": "B Buyer",
                "vehicle_description": "Car",
                "sale_date": "2026-12-27",
                "consideration_amount": "NaN",
            },
        )
    assert identifier.status_code == 422
    assert unsafe.status_code == 422
    assert bad_amount.status_code == 422


def test_vehicle_sale_draft_preserves_indic_join_controls_and_normalizes_unicode():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_31/draft",
            json={
                "seller_name": "কর্মী\u200dপরীক্ষা",
                "buyer_name": "खरीदार",
                "vehicle_description": "ব্যক্তিগত গাড়ি",
                "sale_date": "2026-12-27",
            },
        )
    assert response.status_code == 200
    assert response.json()["seller_name_user_entered"] == "কর্মী\u200dপরীক্ষা"


def test_vehicle_sale_consideration_requires_string_decimal_input():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_31/draft",
            json={
                "seller_name": "A Seller",
                "buyer_name": "B Buyer",
                "vehicle_description": "Blue hatchback",
                "sale_date": "2026-12-27",
                "consideration_amount": 250000.50,
            },
        )
    assert response.status_code == 422


def test_vehicle_finance_status_is_never_presented_as_verified():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_31/transfer-checklist",
            json={"finance_status": "no_known_finance", "jurisdiction": "West Bengal"},
        )
    assert response.status_code == 200
    assert response.json()["finance_status_verified"] is False
    assert response.json()["finance_status_confirmation_required"] is False


def test_vehicle_sale_rejects_boolean_consideration_amount():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_31/draft", json={"seller_name": "A Seller", "buyer_name": "B Buyer", "vehicle_description": "Car", "sale_date": "2026-12-27", "consideration_amount": True})
    assert response.status_code == 422


@pytest.mark.parametrize("sale_date", [True, False, 20261228])
def test_vehicle_sale_draft_rejects_non_string_sale_dates(sale_date):
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_31/draft", json={
            "seller_name": "Seller Name", "buyer_name": "Buyer Name",
            "vehicle_description": "Passenger vehicle", "sale_date": sale_date,
        })
    assert response.status_code == 422
