from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.modules.sr04_modules_57_71 import router

app = FastAPI()
app.include_router(router)
client = TestClient(app)

CASES = {
    "mod_57": {"product":"urea","market":"local market","location":"Nadia","quoted_price":300,"unit":"bag","quote_date":"2026-12-29"},
    "mod_58": {"equipment":"tractor","rental_start":"2027-01-01","rental_end":"2027-01-02","location":"Nadia"},
    "mod_59": {"species":"cattle","animal_count":2,"record_date":"2026-12-29"},
    "mod_60": {"item":"rice","seller_label":"Seller A","price":20,"location":"Nadia"},
    "mod_61": {"activity":"poultry","species":"chicken","stock_count":10,"record_date":"2026-12-29"},
    "mod_62": {"contact_label":"Trusted contact","relationship_label":"family","sharing_opt_in":True},
    "mod_63": {"document_label":"Insurance paper","document_category":"insurance","owner_label":"Self","sharing_scope":"private"},
    "mod_64": {"asset_label":"Water pump","maintenance_task":"Inspect filter","due_date":"2027-01-01"},
    "mod_65": {"item":"Refrigerator","category":"appliance","owner_label":"Self"},
    "mod_66": {"task":"Clean room","assignee_label":"Member A","due_date":"2027-01-01","priority":"normal"},
    "mod_67": {"origin":"Kolkata","destination":"Nadia","travel_date":"2027-01-01","travel_mode":"rail","traveller_count":2},
    "mod_68": {"goal":"Read regularly","habit":"Read","frequency":"daily","start_date":"2027-01-01"},
    "mod_69": {"occasion_label":"Birthday","occasion_date":"2027-01-01","calendar_system":"gregorian"},
    "mod_70": {"obligation_label":"Personal loan","principal":10000,"annual_rate_percent":8,"start_date":"2026-12-01"},
    "mod_71": {"account_label":"Savings","transaction_date":"2026-12-29","description":"Groceries","direction":"debit","amount":250,"source_type":"manual"},
}

def test_all_fifteen_module_previews_are_registered_and_fail_closed():
    for module, fields in CASES.items():
        response = client.post(f"/api/v1/modules/{module}/prepare", json={"fields":fields})
        assert response.status_code == 200, (module, response.text)
        body = response.json()
        assert body["module_code"] == module
        assert body["persisted"] is False
        assert body["provider_connected"] is False
        assert body["external_action_performed"] is False
        assert body["formal_acceptance"] == "not_accepted"

def test_unknown_fields_are_rejected():
    response = client.post("/api/v1/modules/mod_57/prepare", json={"fields":{**CASES["mod_57"],"bank_account_number":"123"}})
    assert response.status_code == 422

def test_trusted_contact_requires_explicit_opt_in():
    response = client.post("/api/v1/modules/mod_62/prepare", json={"fields":{**CASES["mod_62"],"sharing_opt_in":False}})
    assert response.status_code == 422

def test_document_vault_rejects_implicit_public_sharing():
    response = client.post("/api/v1/modules/mod_63/prepare", json={"fields":{**CASES["mod_63"],"sharing_scope":"public"}})
    assert response.status_code == 422

def test_travel_mode_and_occasion_offsets_are_bounded():
    travel = client.post("/api/v1/modules/mod_67/prepare", json={"fields":{**CASES["mod_67"],"travel_mode":"teleport"}})
    occasion = client.post("/api/v1/modules/mod_69/prepare", json={"fields":{**CASES["mod_69"],"reminder_offsets_days":[999]}})
    assert travel.status_code == 422
    assert occasion.status_code == 422

def test_rental_dates_and_financial_values_are_validated():
    rental = client.post("/api/v1/modules/mod_58/prepare", json={"fields":{**CASES["mod_58"],"rental_end":"2026-12-31"}})
    debt = client.post("/api/v1/modules/mod_70/prepare", json={"fields":{**CASES["mod_70"],"annual_rate_percent":101}})
    assert rental.status_code == 422
    assert debt.status_code == 422

def test_account_book_direction_is_constrained():
    response = client.post("/api/v1/modules/mod_71/prepare", json={"fields":{**CASES["mod_71"],"direction":"unknown"}})
    assert response.status_code == 422


def test_module_57_compares_user_quotes_by_price_per_unit_without_endorsement():
    response = client.post("/api/v1/modules/mod_57/compare-quotes", json={"quotes": [
        {"product":"Urea","market":"Local market","location":"Nadia","seller_label":"Seller A","price":"600.00","currency":"INR","quantity":"2","unit":"bag","quote_date":"2026-12-29"},
        {"product":"Urea","market":"Local market","location":"Nadia","seller_label":"Seller B","price":"250.00","currency":"INR","quantity":"1","unit":"bag","quote_date":"2026-12-28"}
    ]})
    assert response.status_code == 200
    body = response.json()
    assert [item["seller_label"] for item in body["quotes"]] == ["Seller B", "Seller A"]
    assert body["quotes"][0]["price_per_unit"] == "250.0000"
    assert body["quotes"][1]["price_per_unit"] == "300.0000"
    assert body["seller_verified"] is False
    assert body["purchase_recommended"] is False
    assert body["market_data_fetched"] is False


def test_module_57_rejects_incomparable_quotes_and_future_dates():
    base = {"product":"Urea","market":"Local market","location":"Nadia","seller_label":"Seller A","price":"300","currency":"INR","quantity":"1","unit":"bag","quote_date":"2026-12-29"}
    mismatch = {**base, "seller_label":"Seller B", "currency":"USD"}
    response = client.post("/api/v1/modules/mod_57/compare-quotes", json={"quotes":[base,mismatch]})
    future = {**base, "quote_date":"2099-01-01"}
    future_response = client.post("/api/v1/modules/mod_57/compare-quotes", json={"quotes":[base,{**future,"seller_label":"Seller B"}]})
    assert response.status_code == 422
    assert future_response.status_code == 422

def test_module_57_ranks_with_full_precision_before_rounding_display():
    response = client.post("/api/v1/modules/mod_57/compare-quotes", json={"quotes": [
        {"product":"Urea","market":"Local market","location":"Nadia","seller_label":"Seller A","price":"0.01","currency":"INR","quantity":"0.999","unit":"kg","quote_date":"2026-12-29"},
        {"product":"Urea","market":"Local market","location":"Nadia","seller_label":"Seller B","price":"0.01","currency":"INR","quantity":"1.000","unit":"kg","quote_date":"2026-12-29"}
    ]})
    assert response.status_code == 200
    quotes = response.json()["quotes"]
    assert [item["seller_label"] for item in quotes] == ["Seller B", "Seller A"]
    assert [item["price_per_unit"] for item in quotes] == ["0.0100", "0.0100"]
    assert [item["price_rank"] for item in quotes] == [1, 2]

def test_module_57_marks_quotes_stale_after_thirty_days():
    from datetime import date, timedelta

    today = date.today()
    base = {"product":"Urea","market":"Local market","location":"Nadia","seller_label":"Seller A","price":"300","currency":"INR","quantity":"1","unit":"bag"}
    recent = {**base, "quote_date":(today - timedelta(days=30)).isoformat()}
    stale = {**base, "seller_label":"Seller B", "quote_date":(today - timedelta(days=31)).isoformat()}
    response = client.post("/api/v1/modules/mod_57/compare-quotes", json={"quotes":[recent, stale]})

    assert response.status_code == 200
    quotes = {item["seller_label"]: item for item in response.json()["quotes"]}
    assert quotes["Seller A"]["quote_age_days"] == 30
    assert quotes["Seller A"]["freshness"] == "fresh_within_30_days"
    assert quotes["Seller B"]["quote_age_days"] == 31
    assert quotes["Seller B"]["freshness"] == "stale_over_30_days"


def test_module_57_rejects_duplicate_seller_quotes_for_same_date():
    from datetime import date

    quote = {"product":"Urea","market":"Local market","location":"Nadia","seller_label":"Seller A","price":"300","currency":"INR","quantity":"1","unit":"bag","quote_date":date.today().isoformat()}
    duplicate = {**quote, "price":"310"}
    response = client.post("/api/v1/modules/mod_57/compare-quotes", json={"quotes":[quote, duplicate]})
    assert response.status_code == 422


def test_module_57_comparison_is_explicitly_non_persistent_and_unverified():
    response = client.post("/api/v1/modules/mod_57/compare-quotes", json={"quotes": [
        {"product":"Urea","market":"Local market","location":"Nadia","seller_label":"Seller A","price":"300","currency":"INR","quantity":"1","unit":"bag","quote_date":"2026-12-29"},
        {"product":"Urea","market":"Local market","location":"Nadia","seller_label":"Seller B","price":"310","currency":"INR","quantity":"1","unit":"bag","quote_date":"2026-12-29"}
    ]})
    assert response.status_code == 200
    body = response.json()
    assert body["persisted"] is False
    assert body["market_data_fetched"] is False
    assert body["seller_verified"] is False
    assert body["quality_or_registration_verified"] is False
    assert body["purchase_recommended"] is False
    assert body["formal_acceptance"] == "not_accepted"

def test_module_57_routes_are_mounted_in_the_production_fastapi_app():
    from dainik_sahayak_api.main import app as production_app

    # FastAPI's OpenAPI schema resolves included routers without depending on
    # internal route wrapper attributes that vary across FastAPI versions.
    documented_paths = production_app.openapi()["paths"]
    assert "/api/v1/modules/mod_57/compare-quotes" in documented_paths
    assert "/api/v1/modules/mod_57/prepare" in documented_paths
