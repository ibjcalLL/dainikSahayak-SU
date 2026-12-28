from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def _valid_offer(**overrides):
    payload = {
        "shop_name": "Sample Store",
        "offer_title": "Winter sale",
        "offer_description": "Selected household items on offer",
        "price_text": "INR 499",
        "valid_from": "2026-12-26",
        "valid_until": "2026-12-31",
        "terms": "While stocks last",
    }
    payload.update(overrides)
    return payload


def test_offer_draft_returns_multiline_editable_copy_without_saving():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_34/draft",
            json=_valid_offer(),
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["module_code"] == "mod_34"
    assert payload["editable_copy"].splitlines() == [
        "Sample Store",
        "Winter sale",
        "",
        "Selected household items on offer",
        "Price: INR 499",
        "Valid: 2026-12-26 to 2026-12-31",
        "Terms: While stocks last",
    ]
    assert payload["persistence"] == "not_saved"
    assert "No banner image is generated" in payload["notice"]


def test_offer_draft_rejects_end_date_before_start_date():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_34/draft",
            json=_valid_offer(valid_from="2026-12-31", valid_until="2026-12-26"),
        )

    assert response.status_code == 422


def test_offer_draft_rejects_unapproved_language():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_34/draft",
            json=_valid_offer(language="bn"),
        )

    assert response.status_code == 422


def test_offer_draft_rejects_whitespace_only_required_fields():
    for field in ("shop_name", "offer_title", "offer_description", "price_text"):
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/modules/mod_34/draft",
                json=_valid_offer(**{field: "   "}),
            )
        assert response.status_code == 422, field


def test_offer_draft_strips_user_text_and_optional_terms():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_34/draft",
            json=_valid_offer(
                shop_name="  Sample Store  ",
                offer_title="  Winter sale  ",
                offer_description="  Selected items  ",
                price_text="  INR 499  ",
                terms="  While stocks last  ",
            ),
        )

    assert response.status_code == 200
    assert response.json()["editable_copy"].startswith(
        "Sample Store\nWinter sale\n\nSelected items\nPrice: INR 499\n"
    )


def test_offer_draft_rejects_control_characters_in_copy_fields():
    unsafe_cases = [
        {"shop_name": "Sample\nStore"},
        {"offer_title": "Winter\x00sale"},
        {"offer_description": "Selected\titems"},
        {"price_text": "INR\n499"},
        {"terms": "While\x00stocks last"},
    ]
    with TestClient(app) as client:
        for override in unsafe_cases:
            response = client.post(
                "/api/v1/modules/mod_34/draft",
                json=_valid_offer(**override),
            )
            assert response.status_code == 422, next(iter(override))



def test_offer_draft_rejects_c1_unicode_control_characters():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_34/draft",
            json=_valid_offer(offer_description="Selected\u0085items"),
        )

    assert response.status_code == 422
    assert "Selected" not in response.text



def test_offer_draft_rejects_c1_unicode_controls_in_optional_terms():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_34/draft",
            json=_valid_offer(terms="Keep receipt\u0085required"),
        )
    assert response.status_code == 422
    assert "Keep receipt" not in response.text


def test_offer_draft_rejects_invisible_unicode_formatting_in_copy_fields():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_34/draft",
            json=_valid_offer(offer_title="Winter" + chr(0x202E) + " sale"),
        )
    assert response.status_code == 422
    assert "Winter" not in response.text


def test_offer_draft_normalizes_decomposed_unicode_in_copy_fields():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_34/draft",
            json=_valid_offer(shop_name="Cafe\u0301 Store", terms="Re\u0301serve stock"),
        )
    assert response.status_code == 200
    assert response.json()["editable_copy"].startswith("Café Store\n")
    assert "Terms: Réserve stock" in response.json()["editable_copy"]


def test_offer_draft_rejects_boolean_date_values():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_34/draft", json=_valid_offer(valid_from=True))
    assert response.status_code == 422



def test_offer_draft_rejects_undeclared_sensitive_fields():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_34/draft", json={
            **_valid_offer(), "bank_account_number": "1234567890",
        })
    assert response.status_code == 422
    assert "1234567890" not in response.text
