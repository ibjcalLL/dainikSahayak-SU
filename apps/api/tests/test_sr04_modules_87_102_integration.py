"""Integration checks for the mounted SR-04 module 87–102 preview routes."""

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


MODULE_FIELDS = {
    "mod_87": {"plot_label": "Plot A", "area_value": 2.5, "area_unit": "acre", "crop_label": "paddy", "season_label": "kharif"},
    "mod_88": {"plot_label": "Plot A", "irrigation_method": "drip", "water_source_label": "well", "observation_date": "2026-12-29"},
    "mod_89": {"task_label": "Weeding", "assignment_date": "2026-12-29", "attendance_status": "present"},
    "mod_90": {"policy_reference_masked": "POL-***42", "event_date": "2026-12-20", "observation_note": "Farmer-entered observation"},
    "mod_91": {"group_label": "Village Growers", "locality": "Village A", "purpose": "Shared planning"},
    "mod_92": {"agency_label": "District Office", "application_category": "certificate", "status_label": "applicant reported", "observation_date": "2026-12-29"},
    "mod_93": {"public_authority": "Public Information Officer", "subject": "Road repair records", "question_text": "Please provide approved work details.", "response_language": "en", "applicant_reviewed": True},
    "mod_94": {"seller_or_provider_label": "Seller A", "issue_category": "defective_item", "issue_summary": "Item arrived damaged", "desired_resolution": "Replacement"},
    "mod_95": {"document_type": "reply_draft", "sender_role": "consumer", "recipient_role": "business", "issue_summary": "Disputed charge"},
    "mod_96": {"listing_name": "Public Library", "service_category": "education", "locality": "Village A", "listing_status": "unverified"},
    "mod_97": {"purpose": "Appointment request", "audience": "Clinic", "tone": "polite", "language": "en", "draft_text": "Please share available dates."},
    "mod_98": {"source_label": "local image", "operation": "rotate", "output_format": "jpeg"},
    "mod_99": {"format": "QR", "payload_text": "https://example.org/info", "human_label": "Information page"},
    "mod_100": {"service_nickname": "Email account", "account_category": "email", "safety_task": "Enable MFA"},
    "mod_101": {"source_label": "document.pdf", "input_format": "pdf", "output_format": "pdf", "operation": "compress"},
    "mod_102": {"seller_display_label": "Artisan A", "locality": "Village A", "product_label": "Handwoven basket", "category": "craft", "listing_state": "draft"},
}


def test_all_sr04_module_87_to_102_routes_are_mounted_in_unified_api():
    with TestClient(app) as client:
        paths = client.get("/openapi.json").json()["paths"]

    for module in MODULE_FIELDS:
        assert f"/api/v1/modules/{module}/prepare" in paths


def test_all_mounted_sr04_module_previews_preserve_fail_closed_boundaries():
    with TestClient(app) as client:
        for module, fields in MODULE_FIELDS.items():
            response = client.post(f"/api/v1/modules/{module}/prepare", json={"fields": fields})
            assert response.status_code == 200, (module, response.text)
            body = response.json()
            assert body["module_code"] == module
            assert body["workflow_status"] == "validated_metadata_preview"
            assert body["persisted"] is False
            assert body["provider_connected"] is False
            assert body["external_action_performed"] is False
            assert body["credential_material_accepted"] is False
            assert body["formal_acceptance"] == "not_accepted"
