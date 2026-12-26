from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def test_offer_draft_returns_editable_copy_without_saving():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_34/draft",
            json={
                "shop_name": "Sample Store",
                "offer_title": "Winter sale",
                "offer_description": "Selected household items on offer",
                "price_text": "INR 499",
                "valid_from": "2026-12-26",
                "valid_until": "2026-12-31",
                "terms": "While stocks last",
            },
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["module_code"] == "mod_34"
    assert "Sample Store" in payload["editable_copy"]
    assert "INR 499" in payload["editable_copy"]
    assert payload["persistence"] == "not_saved"
    assert "No banner image is generated" in payload["notice"]


def test_offer_draft_rejects_end_date_before_start_date():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_34/draft",
            json={
                "shop_name": "Sample Store",
                "offer_title": "Winter sale",
                "offer_description": "Selected items",
                "price_text": "INR 499",
                "valid_from": "2026-12-31",
                "valid_until": "2026-12-26",
            },
        )

    assert response.status_code == 422


def test_offer_draft_rejects_unapproved_language():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_34/draft",
            json={
                "shop_name": "Sample Store",
                "offer_title": "Winter sale",
                "offer_description": "Selected items",
                "price_text": "INR 499",
                "valid_from": "2026-12-26",
                "valid_until": "2026-12-31",
                "language": "bn",
            },
        )

    assert response.status_code == 422
