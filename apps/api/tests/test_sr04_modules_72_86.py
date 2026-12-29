import json

from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.modules.sr04_modules_72_86 import router

app = FastAPI()
app.include_router(router)
client = TestClient(app)

CASES = {
 "mod_72":{"period_label":"FY 2026-27","record_kind":"income","record_date":"2026-12-29"},
 "mod_73":{"item_label":"Rice","quantity":10,"unit":"kg"},
 "mod_74":{"vendor_label":"Vendor A","category":"supplies"},
 "mod_75":{"customer_label":"Customer A","segment":"retail","consent_to_contact":True},
 "mod_76":{"period_label":"2026-Q4","metric_name":"sales","metric_value":1200},
 "mod_77":{"course_label":"Course A","start_date":"2026-12-01"},
 "mod_78":{"exam_label":"Exam A","subject_label":"Math","study_date":"2026-12-29"},
 "mod_79":{"role_label":"Analyst","practice_topic":"Introduction"},
 "mod_80":{"skill_label":"Python","target_role":"Developer"},
 "mod_81":{"class_label":"Class 8A","session_date":"2026-12-29","attendance_status":"present"},
 "mod_82":{"provider_label":"Clinic A","appointment_date":"2027-01-02","appointment_mode":"in_person"},
 "mod_83":{"document_label":"Report envelope","document_kind":"medical_report"},
 "mod_84":{"vaccine_label":"Vaccine schedule","planned_date":"2027-01-02","status":"planned"},
 "mod_85":{"policy_label":"Policy A","claim_stage":"draft"},
 "mod_86":{"activity_label":"Walking","activity_date":"2026-12-29"},
}

def test_all_fifteen_metadata_routes_are_registered_and_fail_closed():
    for module, fields in CASES.items():
        response = client.post(f"/api/v1/modules/{module}/prepare", json={"fields": fields})
        assert response.status_code == 200, (module, response.text)
        body = response.json()
        assert body["module_code"] == module
        assert body["persisted"] is False
        assert body["provider_connected"] is False
        assert body["formal_acceptance"] == "not_accepted"

def test_unknown_fields_and_invalid_dates_are_rejected():
    unknown = client.post("/api/v1/modules/mod_72/prepare", json={"fields": {**CASES["mod_72"], "pan_number":"123"}})
    bad_date = client.post("/api/v1/modules/mod_82/prepare", json={"fields": {**CASES["mod_82"], "appointment_date":"tomorrow"}})
    assert unknown.status_code == 422
    assert bad_date.status_code == 422

def test_customer_contact_requires_explicit_consent():
    response = client.post("/api/v1/modules/mod_75/prepare", json={"fields": {**CASES["mod_75"], "consent_to_contact":False}})
    assert response.status_code == 422

def test_attendance_and_progress_bounds_are_enforced():
    attendance = client.post("/api/v1/modules/mod_81/prepare", json={"fields": {**CASES["mod_81"], "attendance_status":"maybe"}})
    progress = client.post("/api/v1/modules/mod_80/prepare", json={"fields": {**CASES["mod_80"], "progress_percent":120}})
    assert attendance.status_code == 422
    assert progress.status_code == 422


def test_non_finite_measurements_and_quantities_are_rejected():
    cases = [
        ("mod_73", {**CASES["mod_73"], "quantity": float("inf")}),
        ("mod_86", {**CASES["mod_86"], "water_ml": float("nan")}),
        ("mod_86", {**CASES["mod_86"], "duration_minutes": float("inf")}),
    ]
    for module, fields in cases:
        # HTTPX's json= encoder rejects NaN/Infinity before the API receives them.
        # Send standards-tolerant raw JSON so the API boundary itself is exercised.
        response = client.post(
            f"/api/v1/modules/{module}/prepare",
            content=json.dumps({"fields": fields}, allow_nan=True),
            headers={"content-type": "application/json"},
        )
        assert response.status_code == 422


def test_date_fields_require_exact_iso_calendar_format():
    response = client.post(
        "/api/v1/modules/mod_82/prepare",
        json={"fields": {**CASES["mod_82"], "appointment_date": "20261229"}},
    )
    assert response.status_code == 422


def test_sensitive_tax_and_health_payloads_are_not_accepted():
    tax = client.post(
        "/api/v1/modules/mod_72/prepare",
        json={"fields": {**CASES["mod_72"], "pan_number": "ABCDE1234F"}},
    )
    health = client.post(
        "/api/v1/modules/mod_85/prepare",
        json={"fields": {**CASES["mod_85"], "diagnosis": "example"}},
    )
    assert tax.status_code == 422
    assert health.status_code == 422
