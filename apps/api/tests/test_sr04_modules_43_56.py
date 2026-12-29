from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.modules.sr04_modules_43_56 import router

app = FastAPI()
app.include_router(router)


def post(path, payload):
    with TestClient(app) as client:
        return client.post(path, json=payload)


def test_module_43_expiry_offsets_and_no_delivery_claim():
    response = post("/api/v1/modules/mod_43/prepare", {
        "document_type": "Driving licence", "owner_label": "Self",
        "masked_reference": "XXXX1234", "issue_date": "2020-01-01",
        "expiry_date": "2027-01-01", "reminder_offsets_days": [30, 7, 1]
    })
    assert response.status_code == 200
    assert response.json()["reminder_status"] == "not_scheduled"
    assert response.json()["document_authenticity"] == "not_verified"
    assert response.json()["persisted"] is False


def test_module_43_rejects_full_reference_and_invalid_date():
    full = post("/api/v1/modules/mod_43/prepare", {
        "document_type": "Licence", "owner_label": "Self",
        "masked_reference": "123456789012", "expiry_date": "2027-01-01"
    })
    invalid = post("/api/v1/modules/mod_43/prepare", {
        "document_type": "Licence", "owner_label": "Self",
        "issue_date": "2027-02-01", "expiry_date": "2027-01-01"
    })
    assert full.status_code == 422 and invalid.status_code == 422


def test_module_44_complaint_is_draft_not_submission():
    response = post("/api/v1/modules/mod_44/prepare", {
        "department": "Municipal Office", "jurisdiction": "Kolkata",
        "incident_date": "2026-12-01", "facts": "Street light has not worked for several days.",
        "desired_remedy": "Please inspect and repair the street light.",
        "evidence_checklist": ["Location photo"]
    })
    assert response.status_code == 200
    assert response.json()["complaint_submitted"] is False
    assert response.json()["facts_provenance"] == "user_supplied_unverified"


def test_module_45_requires_explicit_contact_opt_in():
    no_consent = post("/api/v1/modules/mod_45/plan", {
        "assistance_topics": ["daily_tasks"], "trusted_contact_label": "Daughter"
    })
    consented = post("/api/v1/modules/mod_45/plan", {
        "assistance_topics": ["daily_tasks"], "trusted_contact_opt_in": True,
        "trusted_contact_label": "Daughter", "trusted_contact_relationship": "family"
    })
    assert no_consent.status_code == 422
    assert consented.status_code == 200
    assert consented.json()["emergency_dispatch"] is False


def test_module_46_filters_user_listings_and_flags_fee_requests():
    response = post("/api/v1/modules/mod_46/filter", {
        "query": "assistant", "location": "Kolkata",
        "listings": [{"title": "Office Assistant", "employer": "Example Ltd",
                      "location": "Kolkata", "source_url": "https://example.org/jobs/1",
                      "asks_for_fee": True}]
    })
    assert response.status_code == 200
    assert response.json()["results"][0]["risk_flags"] == ["upfront_fee_requested"]
    assert response.json()["results"][0]["source_status"] == "user_supplied_unverified"


def test_module_47_exam_milestones_and_masked_candidate_id():
    response = post("/api/v1/modules/mod_47/prepare", {
        "exam_name": "Board Exam", "board_or_institution": "State Board",
        "application_deadline": "2027-01-01", "admit_card_expected": "2027-02-01",
        "exam_date": "2027-03-01", "candidate_reference_masked": "XXXX1234"
    })
    assert response.status_code == 200
    assert response.json()["admit_card_issued"] == "not_verified"
    assert response.json()["reminder_status"] == "not_scheduled"


def test_module_48_study_plan_budget_is_calculated():
    response = post("/api/v1/modules/mod_48/plan", {
        "grade_level": "Class 10", "daily_available_minutes": 90,
        "tasks": [{"subject": "Maths", "topic": "Algebra", "minutes": 45},
                  {"subject": "Science", "topic": "Electricity", "minutes": 30}]
    })
    assert response.status_code == 200
    assert response.json()["total_planned_minutes"] == 75
    assert response.json()["fits_daily_budget"] is True


def test_module_49_checklist_does_not_submit_application():
    response = post("/api/v1/modules/mod_49/checklist", {
        "application_name": "Scholarship", "issuing_authority": "Education Department",
        "jurisdiction": "West Bengal", "requirements": ["Identity proof", "Income certificate"]
    })
    assert response.status_code == 200
    assert len(response.json()["checklist"]) == 2
    assert response.json()["application_submitted"] is False


def test_module_50_letter_is_not_claimed_as_translation():
    response = post("/api/v1/modules/mod_50/draft", {
        "letter_type": "Leave request", "recipient": "The Head Teacher",
        "language": "bn", "user_facts": "I was unable to attend school due to illness.",
        "requested_action": "Kindly grant leave for the stated period."
    })
    assert response.status_code == 200
    assert response.json()["translation_performed"] is False


def test_module_51_requires_review_and_does_not_claim_ocr():
    response = post("/api/v1/modules/mod_51/review-extraction", {
        "extracted_text": "Name: A. Example", "source_label": "User selected document"
    })
    assert response.status_code == 200
    assert response.json()["ocr_engine_invoked"] is False
    assert response.json()["review_required"] is True


def test_module_52_transcript_review_does_not_claim_speech_recognition():
    response = post("/api/v1/modules/mod_52/review-transcript", {
        "transcript": "Please remind me tomorrow.", "language": "en"
    })
    assert response.status_code == 200
    assert response.json()["speech_recognition_invoked"] is False


def test_module_53_flags_otp_and_payment_exposure():
    response = post("/api/v1/modules/mod_53/assess", {
        "topic": "payment_scam", "description": "A caller asked me to share a payment OTP.",
        "clicked_link_or_shared_otp": True
    })
    assert response.status_code == 200
    assert response.json()["risk_signal"] == "urgent_account_or_financial_exposure"
    assert response.json()["report_submitted"] is False


def test_module_54_guidance_is_reversible_and_no_remote_control():
    response = post("/api/v1/modules/mod_54/guide", {
        "category": "wifi", "symptom": "Wi-Fi connects but there is no internet."
    })
    assert response.status_code == 200
    assert response.json()["remote_control_used"] is False
    assert len(response.json()["recommended_steps"]) >= 2


def test_module_55_abstains_without_validated_diagnostic_model():
    response = post("/api/v1/modules/mod_55/observe", {
        "crop": "Rice", "growth_stage": "Tillering", "coarse_location": "Nadia",
        "observed_date": "2026-12-20", "symptoms": "Brown lesions are visible on several leaves."
    })
    assert response.status_code == 200
    assert response.json()["candidate_diagnoses"] == []
    assert response.json()["diagnostic_model_invoked"] is False
    assert response.json()["expert_referral_required"] is True


def test_module_56_does_not_invent_forecast_or_schedule_alert():
    response = post("/api/v1/modules/mod_56/prepare-alert", {
        "location_label": "Nadia", "forecast_horizon_days": 3, "rainfall_threshold_mm": 25
    })
    assert response.status_code == 200
    assert response.json()["data_status"] == "unavailable_no_provider"
    assert response.json()["forecast"] is None
    assert response.json()["notification_status"] == "not_scheduled"


def test_all_fourteen_module_routes_are_registered():
    expected = {
        "/api/v1/modules/mod_43/prepare", "/api/v1/modules/mod_44/prepare",
        "/api/v1/modules/mod_45/plan", "/api/v1/modules/mod_46/filter",
        "/api/v1/modules/mod_47/prepare", "/api/v1/modules/mod_48/plan",
        "/api/v1/modules/mod_49/checklist", "/api/v1/modules/mod_50/draft",
        "/api/v1/modules/mod_51/review-extraction", "/api/v1/modules/mod_52/review-transcript",
        "/api/v1/modules/mod_53/assess", "/api/v1/modules/mod_54/guide",
        "/api/v1/modules/mod_55/observe", "/api/v1/modules/mod_56/prepare-alert"
    }
    with TestClient(app) as client:
        paths = set(client.get("/openapi.json").json()["paths"])
    assert expected <= paths


def test_module_43_rejects_boolean_reminder_offsets_and_unicode_bidi_controls():
    boolean_offset = post("/api/v1/modules/mod_43/prepare", {"document_type": "Licence", "owner_label": "Self", "expiry_date": "2027-01-01", "reminder_offsets_days": [True]})
    bidi = post("/api/v1/modules/mod_43/prepare", {"document_type": "Licence" + chr(0x202e), "owner_label": "Self", "expiry_date": "2027-01-01"})
    assert boolean_offset.status_code == 422 and bidi.status_code == 422


def test_module_44_rejects_unmasked_references_and_duplicate_evidence():
    base = {"department": "Municipal Office", "jurisdiction": "Kolkata", "incident_date": "2026-12-01", "facts": "Street light has not worked for several days.", "desired_remedy": "Please inspect and repair the street light."}
    assert post("/api/v1/modules/mod_44/prepare", {**base, "reference_masked": "123456789012"}).status_code == 422
    assert post("/api/v1/modules/mod_44/prepare", {**base, "evidence_checklist": ["Photo", "Photo"]}).status_code == 422


def test_module_45_rejects_duplicate_preferences_and_topics():
    assert post("/api/v1/modules/mod_45/plan", {"assistance_topics": ["daily_tasks"], "accessibility_preferences": ["large_text", "large_text"]}).status_code == 422
    assert post("/api/v1/modules/mod_45/plan", {"assistance_topics": ["daily_tasks", "daily_tasks"]}).status_code == 422


def test_module_46_rejects_coerced_fee_flag_and_bidi_listing_text():
    listing = {"title": "Office Assistant", "employer": "Example Ltd", "location": "Kolkata", "source_url": "https://example.org/jobs/1"}
    assert post("/api/v1/modules/mod_46/filter", {"query": "assistant", "listings": [{**listing, "asks_for_fee": "true"}]}).status_code == 422
    assert post("/api/v1/modules/mod_46/filter", {"query": "assistant", "listings": [{**listing, "title": "Office" + chr(0x202e) + "Assistant"}]}).status_code == 422


def test_module_47_rejects_unmasked_candidate_reference():
    response = post("/api/v1/modules/mod_47/prepare", {"exam_name": "Board Exam", "board_or_institution": "State Board", "candidate_reference_masked": "123456789012"})
    assert response.status_code == 422
