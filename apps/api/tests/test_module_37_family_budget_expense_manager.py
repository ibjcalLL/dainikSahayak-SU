import pytest
from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "currency": "INR",
    "period_start": "2026-04-01",
    "period_end": "2027-03-31",
    "category_budgets": [
        {"category": "Food", "limit": "10000.00"},
        {"category": "Travel", "limit": "5000.00"},
    ],
    "entries": [
        {
            "entry_id": "c0f3d7b2-5f1e-4f21-8a2d-73f2d0d7a001",
            "entry_type": "income",
            "amount": "25000.00",
            "transaction_date": "2026-04-02",
            "category": "Food",
            "source_type": "user_entered",
            "description": "Monthly income",
        },
        {
            "entry_id": "c0f3d7b2-5f1e-4f21-8a2d-73f2d0d7a002",
            "entry_type": "expense",
            "amount": "12000.00",
            "transaction_date": "2026-04-03",
            "category": "Food",
            "source_type": "imported",
        },
    ],
}


def test_family_budget_preview_calculates_decimal_totals_and_variance():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_37/preview", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_37"
    assert result["currency"] == "INR"
    assert result["summary"] == {
        "income_total": "25000.00",
        "expense_total": "12000.00",
        "net_total": "13000.00",
        "entry_count": 2,
        "imported_entry_count": 1,
    }
    food = next(item for item in result["category_summaries"] if item["category"] == "Food")
    assert food["remaining"] == "-2000.00"
    assert food["over_budget"] is True
    assert result["persistence"] == "not_saved"
    assert result["provenance"]["imported_entries_independently_verified"] is False


def test_family_budget_preview_rejects_duplicate_entry_ids_and_categories():
    duplicate_id = {**BASE, "entries": [BASE["entries"][0], {**BASE["entries"][1], "entry_id": BASE["entries"][0]["entry_id"]}]}
    duplicate_category = {**BASE, "category_budgets": [
        {"category": "Food", "limit": "100.00"},
        {"category": "food", "limit": "200.00"},
    ]}
    with TestClient(app) as client:
        id_response = client.post("/api/v1/modules/mod_37/preview", json=duplicate_id)
        category_response = client.post("/api/v1/modules/mod_37/preview", json=duplicate_category)
    assert id_response.status_code == 422
    assert category_response.status_code == 422


def test_family_budget_preview_rejects_period_and_category_mismatch():
    bad_period = {**BASE, "period_end": "2026-03-31"}
    bad_category = {**BASE, "entries": [{**BASE["entries"][0], "category": "Unbudgeted"}]}
    with TestClient(app) as client:
        period_response = client.post("/api/v1/modules/mod_37/preview", json=bad_period)
        category_response = client.post("/api/v1/modules/mod_37/preview", json=bad_category)
    assert period_response.status_code == 422
    assert category_response.status_code == 422


def test_family_budget_preview_rejects_unknown_fields_and_invalid_currency():
    with TestClient(app) as client:
        extra = client.post("/api/v1/modules/mod_37/preview", json={**BASE, "bank_account_number": "123"})
        currency = client.post("/api/v1/modules/mod_37/preview", json={**BASE, "currency": "inr"})
    assert extra.status_code == 422
    assert currency.status_code == 422


def test_family_budget_preview_rejects_non_positive_amount_and_unsafe_text():
    bad_amount = {**BASE, "entries": [{**BASE["entries"][0], "amount": "0"}]}
    unsafe = {**BASE, "category_budgets": [{"category": "Food\u0000", "limit": "100.00"}]}
    with TestClient(app) as client:
        amount_response = client.post("/api/v1/modules/mod_37/preview", json=bad_amount)
        unsafe_response = client.post("/api/v1/modules/mod_37/preview", json=unsafe)
    assert amount_response.status_code == 422
    assert unsafe_response.status_code == 422


def test_family_budget_preview_rejects_duplicate_extra_sensitive_fields():
    secret = "987654321098"
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_37/preview", json={**BASE, "aadhaar_number": secret})
    assert response.status_code == 422
    assert secret not in response.text


def test_family_budget_preview_handles_empty_period_without_inventing_activity():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_37/preview",
            json={**BASE, "entries": []},
        )
    assert response.status_code == 200
    result = response.json()
    assert result["summary"]["income_total"] == "0.00"
    assert result["summary"]["expense_total"] == "0.00"
    assert result["summary"]["net_total"] == "0.00"
    assert result["summary"]["entry_count"] == 0
    assert result["summary"]["imported_entry_count"] == 0
    assert result["persistence"] == "not_saved"


@pytest.mark.parametrize("value", [100.0, True])
def test_family_budget_rejects_non_string_category_limits(value):
    budgets = [{**BASE["category_budgets"][0], "limit": value}, BASE["category_budgets"][1]]
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_37/preview", json={**BASE, "category_budgets": budgets})
    assert response.status_code == 422


@pytest.mark.parametrize("value", [12000, 12000.5, True])
def test_family_budget_rejects_non_string_entry_amounts(value):
    entries = [{**BASE["entries"][0]}, {**BASE["entries"][1], "amount": value}]
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_37/preview", json={**BASE, "entries": entries})
    assert response.status_code == 422
