import pytest

from datetime import date, timedelta

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


def _payload(**overrides):
    data = {
        "enterprise_name": "  Bengal Handloom Works  ",
        "enterprise_type": "proprietorship",
        "activity": "manufacturing",
        "state": "West Bengal",
        "district": "Kolkata",
        "commencement_date": "2022-04-01",
        "employee_count": 4,
        "proprietor_or_authorised_person_has_pan": True,
        "gst_registration_applicable_or_obtained": None,
    }
    data.update(overrides)
    return data


def test_udyam_prepare_returns_user_reported_summary_and_safe_checklist():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_33/prepare", json=_payload())

    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_33"
    assert result["enterprise_summary"]["enterprise_name"] == "Bengal Handloom Works"
    assert result["enterprise_summary"]["employee_count"] == 4
    assert {item["id"] for item in result["checklist"]} >= {
        "confirm_enterprise_details",
        "verify_official_identity_requirements",
        "verify_activity_classification",
        "verify_gst_requirements",
        "review_official_declaration",
    }
    assert result["provenance"]["reference_status"] == "link_only_not_live_verified"
    assert result["persistence"] == "not_saved"
    assert result["external_submission"] == "not_available"
    assert "does not determine MSME eligibility" in result["notice"]


def test_udyam_prepare_flags_missing_pan_without_collecting_pan_number():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_33/prepare",
            json=_payload(proprietor_or_authorised_person_has_pan=False),
        )

    assert response.status_code == 200
    item = next(x for x in response.json()["checklist"] if x["id"] == "resolve_pan_requirement")
    assert item["status"] == "attention_required"
    assert "pan_number" not in response.json()["enterprise_summary"]


def test_udyam_prepare_rejects_invalid_enum_and_employee_count():
    with TestClient(app) as client:
        bad_type = client.post(
            "/api/v1/modules/mod_33/prepare",
            json=_payload(enterprise_type="unknown"),
        )
        bad_count = client.post(
            "/api/v1/modules/mod_33/prepare",
            json=_payload(employee_count=-1),
        )

    assert bad_type.status_code == 422
    assert bad_count.status_code == 422


def test_udyam_prepare_rejects_future_commencement_date():
    future = (date.today() + timedelta(days=1)).isoformat()
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_33/prepare",
            json=_payload(commencement_date=future),
        )

    assert response.status_code == 422


def test_udyam_prepare_rejects_control_characters_and_blank_fields():
    with TestClient(app) as client:
        unsafe = client.post(
            "/api/v1/modules/mod_33/prepare",
            json=_payload(enterprise_name="Bengal\u0085Works"),
        )
        blank = client.post(
            "/api/v1/modules/mod_33/prepare",
            json=_payload(district="   "),
        )

    assert unsafe.status_code == 422
    assert blank.status_code == 422
    assert "Bengal" not in unsafe.text


def test_udyam_prepare_rejects_unsupported_language():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_33/prepare",
            json=_payload(language="ta"),
        )

    assert response.status_code == 422


def test_udyam_prepare_rejects_undeclared_sensitive_fields():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_33/prepare",
            json=_payload(pan_number="0000000000"),
        )
    assert response.status_code == 422
    assert "0000000000" not in response.text


def test_udyam_prepare_rejects_coerced_employee_count_types():
    for invalid_count in (True, False, 1.5, "4"):
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/modules/mod_33/prepare",
                json=_payload(employee_count=invalid_count),
            )
        assert response.status_code == 422


@pytest.mark.parametrize("field", ["proprietor_or_authorised_person_has_pan", "gst_registration_applicable_or_obtained"])
@pytest.mark.parametrize("value", ["true", "false", 1, 0])
def test_udyam_prepare_rejects_coerced_boolean_declarations(field, value):
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_33/prepare", json=_payload(**{field: value}))
    assert response.status_code == 422


@pytest.mark.parametrize(
    ("language", "expected_fragment"),
    [
        ("en", "Review the enterprise name"),
        ("hi", "उद्यम का नाम"),
        ("bn", "উদ্যোগের নাম"),
    ],
)
def test_udyam_checklist_is_localized_for_supported_languages(language, expected_fragment):
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_33/prepare", json=_payload(language=language))

    assert response.status_code == 200
    result = response.json()
    assert expected_fragment in result["checklist"][0]["label"]
    assert result["enterprise_summary"]["enterprise_name"] == "Bengal Handloom Works"


@pytest.mark.parametrize(
    ("language", "expected_fragment"),
    [
        ("hi", "PAN की आवश्यकता"),
        ("bn", "PAN-এর প্রয়োজনীয়তা"),
    ],
)
def test_missing_pan_attention_is_localized(language, expected_fragment):
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/modules/mod_33/prepare",
            json=_payload(language=language, proprietor_or_authorised_person_has_pan=False),
        )

    assert response.status_code == 200
    item = next(x for x in response.json()["checklist"] if x["id"] == "resolve_pan_requirement")
    assert expected_fragment in item["label"]
    assert item["status"] == "attention_required"

 
def test_udyam_prepare_preserves_user_reported_boolean_declarations_without_collecting_identifiers():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_33/prepare", json=_payload(
            proprietor_or_authorised_person_has_pan=False,
            gst_registration_applicable_or_obtained=True,
        ))
    assert response.status_code == 200
    result = response.json()
    assert result["reported_declarations"] == {
        "proprietor_or_authorised_person_has_pan": False,
        "gst_registration_applicable_or_obtained": True,
    }
    assert "pan_number" not in result["enterprise_summary"]
    assert "pan_number" not in result["reported_declarations"]


def test_udyam_prepare_preserves_unanswered_declarations_as_null():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_33/prepare", json=_payload(
            proprietor_or_authorised_person_has_pan=None,
            gst_registration_applicable_or_obtained=None,
        ))
    assert response.status_code == 200
    result = response.json()
    assert result["reported_declarations"] == {
        "proprietor_or_authorised_person_has_pan": None,
        "gst_registration_applicable_or_obtained": None,
    }
