from datetime import date

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "sender_name": "Arun Sen",
    "recipient_name": "Mita Das",
    "amount_inr": "12500.50",
    "due_date": "2026-12-20",
    "payment_purpose": "Invoice INV-2026-041",
    "reference_note": "INV-2026-041",
    "additional_message": None,
}


def test_payment_reminder_is_neutral_and_discloses_unverified_status():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_28/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_28"
    assert result["generated_on"] == date.today().isoformat()
    assert result["amount_inr_user_reported"] == "12500.50"
    assert result["payment_status"] == "not_verified"
    assert result["legal_status"] == "not_assessed"
    assert result["submission"] == "not_sent"
    assert "INR 12,500.50" in result["draft"]
    assert "not a statutory demand" in result["notice"]


def test_payment_reminder_handles_optional_fields_without_inventing_details():
    payload = {**BASE, "reference_note": None, "additional_message": None}
    with TestClient(app) as client:
        result = client.post("/api/v1/modules/mod_28/draft", json=payload).json()
    assert "Reference supplied by me:" not in result["draft"]
    assert "additional" not in result["draft"].lower()


def test_payment_reminder_preserves_indic_joiners_and_rejects_bidi_controls():
    with TestClient(app) as client:
        valid = client.post(
            "/api/v1/modules/mod_28/draft",
            json={**BASE, "payment_purpose": "পরিশোধের অনুরোধ"},
        )
        invalid = client.post(
            "/api/v1/modules/mod_28/draft",
            json={**BASE, "recipient_name": "Mita\u202eDas"},
        )
    assert valid.status_code == 200
    assert "পরিশোধের অনুরোধ" in valid.json()["draft"]
    assert invalid.status_code == 422


def test_payment_reminder_rejects_invalid_amounts_and_unknown_fields():
    cases = [
        {**BASE, "amount_inr": "0"},
        {**BASE, "amount_inr": "-1"},
        {**BASE, "amount_inr": "1.999"},
        {**BASE, "bank_account_number": "123456789"},
    ]
    with TestClient(app) as client:
        for payload in cases:
            assert client.post("/api/v1/modules/mod_28/draft", json=payload).status_code == 422


def test_payment_reminder_rejects_blank_and_overlong_fields():
    cases = [
        {**BASE, "sender_name": " "},
        {**BASE, "payment_purpose": "x" * 181},
        {**BASE, "additional_message": "x" * 301},
    ]
    with TestClient(app) as client:
        for payload in cases:
            assert client.post("/api/v1/modules/mod_28/draft", json=payload).status_code == 422


def test_payment_reminder_requires_string_decimal_amount_input():
    with TestClient(app) as client:
        numeric = client.post(
            "/api/v1/modules/mod_28/draft",
            json={**BASE, "amount_inr": 12500.50},
        )
    assert numeric.status_code == 422


def test_module_exposes_reviewable_assumption_metadata():
    with TestClient(app) as client:
        result = client.post("/api/v1/modules/mod_28/draft", json=BASE).json()
    assert result["module_code"] == "mod_28"
    assert result["payment_purpose_user_reported"] == BASE["payment_purpose"]
    assert result["reference_note_provided"] == "true"
