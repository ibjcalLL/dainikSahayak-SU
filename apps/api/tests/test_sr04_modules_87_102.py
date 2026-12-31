from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.modules.sr04_modules_87_102 import router

app = FastAPI()
app.include_router(router)
client = TestClient(app)

CASES = {
    "mod_87": {"plot_label":"Plot A","area_value":2.5,"area_unit":"acre","crop_label":"paddy","season_label":"kharif"},
    "mod_88": {"plot_label":"Plot A","irrigation_method":"drip","water_source_label":"well","observation_date":"2026-12-29"},
    "mod_89": {"task_label":"Weeding","assignment_date":"2026-12-29","attendance_status":"present"},
    "mod_90": {"policy_reference_masked":"POL-***42","event_date":"2026-12-20","observation_note":"Farmer-entered observation"},
    "mod_91": {"group_label":"Village Growers","locality":"Village A","purpose":"Shared planning"},
    "mod_92": {"agency_label":"District Office","application_category":"certificate","status_label":"submitted by applicant","observation_date":"2026-12-29"},
    "mod_93": {"public_authority":"Public Information Officer","subject":"Road repair records","question_text":"Please provide approved work details.","response_language":"en","applicant_reviewed":True},
    "mod_94": {"seller_or_provider_label":"Seller A","issue_category":"defective_item","issue_summary":"Item arrived damaged","desired_resolution":"Replacement"},
    "mod_95": {"document_type":"reply_draft","sender_role":"consumer","recipient_role":"business","issue_summary":"Disputed charge"},
    "mod_96": {"listing_name":"Public Library","service_category":"education","locality":"Village A","listing_status":"unverified"},
    "mod_97": {"purpose":"Appointment request","audience":"Clinic","tone":"polite","language":"en","draft_text":"Please share available dates."},
    "mod_98": {"source_label":"local image","operation":"rotate","output_format":"jpeg"},
    "mod_99": {"format":"QR","payload_text":"https://example.org/info","human_label":"Information page"},
    "mod_100": {"service_nickname":"Email account","account_category":"email","safety_task":"Enable MFA"},
    "mod_101": {"source_label":"document.pdf","input_format":"pdf","output_format":"pdf","operation":"compress"},
    "mod_102": {"seller_display_label":"Artisan A","locality":"Village A","product_label":"Handwoven basket","category":"craft","listing_state":"draft"},
}

def test_all_sixteen_module_preview_routes_are_registered_and_fail_closed():
    for module, fields in CASES.items():
        response = client.post(f"/api/v1/modules/{module}/prepare", json={"fields": fields})
        assert response.status_code == 200, (module, response.text)
        body = response.json()
        assert body["module_code"] == module
        assert body["persisted"] is False
        assert body["provider_connected"] is False
        assert body["external_action_performed"] is False
        assert body["formal_acceptance"] == "not_accepted"

def test_unknown_fields_and_invalid_dates_are_rejected():
    unknown = client.post("/api/v1/modules/mod_87/prepare", json={"fields": {**CASES["mod_87"], "land_title_verified": True}})
    bad_date = client.post("/api/v1/modules/mod_92/prepare", json={"fields": {**CASES["mod_92"], "observation_date":"tomorrow"}})
    assert unknown.status_code == 422
    assert bad_date.status_code == 422

def test_rti_draft_requires_applicant_review_and_credential_secrets_are_rejected():
    no_review = client.post("/api/v1/modules/mod_93/prepare", json={"fields": {**CASES["mod_93"], "applicant_reviewed":False}})
    secret = client.post("/api/v1/modules/mod_100/prepare", json={"fields": {**CASES["mod_100"], "password":"never-accept"}})
    assert no_review.status_code == 422
    assert secret.status_code == 422

def test_critical_external_actions_are_not_claimed():
    redaction = client.post("/api/v1/modules/mod_98/prepare", json={"fields": {**CASES["mod_98"], "redaction_requested":True}})
    assert redaction.status_code == 422
    marketplace = client.post("/api/v1/modules/mod_102/prepare", json={"fields": {**CASES["mod_102"], "price_amount":100,"currency":"USD"}})
    assert marketplace.status_code == 422


def test_date_fields_require_exact_iso_calendar_dates():
    compact_date = client.post(
        "/api/v1/modules/mod_92/prepare",
        json={"fields": {**CASES["mod_92"], "observation_date": "20261229"}},
    )
    impossible_date = client.post(
        "/api/v1/modules/mod_92/prepare",
        json={"fields": {**CASES["mod_92"], "observation_date": "2026-02-30"}},
    )
    assert compact_date.status_code == 422
    assert impossible_date.status_code == 422


def test_non_finite_measurements_are_rejected():
    for invalid in (float("nan"), float("inf"), float("-inf")):
        response = client.post(
            "/api/v1/modules/mod_87/prepare",
            json={"fields": {**CASES["mod_87"], "area_value": invalid}},
        )
        assert response.status_code == 422
