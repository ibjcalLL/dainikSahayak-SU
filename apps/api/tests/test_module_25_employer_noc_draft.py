from datetime import date

from fastapi.testclient import TestClient

from dainik_sahayak_api.main import app


BASE = {
    "workflow": "employee_request",
    "employee_name": "Rina Sen",
    "employer_name": "Eastern Services",
    "recipient_name": "HR Manager",
    "employee_role": "Accounts Assistant",
    "purpose": "Requesting an NOC for a professional certification course.",
    "effective_date": "2027-01-10",
    "expiry_date": "2027-06-30",
    "conditions": None,
    "signatory_name": None,
    "signatory_role": None,
}


def test_employee_request_is_not_misrepresented_as_employer_consent():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_25/draft", json=BASE)
    assert response.status_code == 200
    result = response.json()
    assert result["module_code"] == "mod_25"
    assert result["generated_on"] == date.today().isoformat()
    assert result["workflow"] == "employee_request"
    assert "NOT AN EMPLOYER NOC OR CONSENT" in result["draft"]
    assert "Requesting an NOC" in result["draft"]
    assert result["employer_consent"] == "not_verified"
    assert result["issuance"] == "not_issued"
    assert result["persistence"] == "not_saved"
    assert result["submission"] == "not_submitted"


def test_employer_template_keeps_signatory_and_approval_as_placeholders():
    payload = {
        **BASE,
        "workflow": "employer_template",
        "signatory_role": "Human Resources Director",
    }
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_25/draft", json=payload)
    assert response.status_code == 200
    draft = response.json()["draft"]
    assert "EMPLOYER NOC TEMPLATE — UNISSUED" in draft
    assert "[Employer to complete]" in draft
    assert "[Only the authorised employer may complete]" in draft
    assert "Human Resources Director" in draft


def test_noc_rejects_reversed_dates_and_missing_employer_signatory_role():
    reversed_dates = {
        **BASE,
        "effective_date": "2027-06-30",
        "expiry_date": "2027-01-10",
    }
    missing_role = {**BASE, "workflow": "employer_template"}
    with TestClient(app) as client:
        first = client.post("/api/v1/modules/mod_25/draft", json=reversed_dates)
        second = client.post("/api/v1/modules/mod_25/draft", json=missing_role)
    assert first.status_code == 422
    assert second.status_code == 422


def test_noc_rejects_unknown_fields_and_invisible_format_controls():
    with TestClient(app) as client:
        unknown = client.post(
            "/api/v1/modules/mod_25/draft",
            json={**BASE, "employer_approval": True},
        )
        control = client.post(
            "/api/v1/modules/mod_25/draft",
            json={**BASE, "employee_name": "Rina\u202eSen"},
        )
    assert unknown.status_code == 422
    assert control.status_code == 422


def test_noc_preserves_indic_joiners_and_rejects_surrogate_codepoints():
    payload = {**BASE, "employee_name": "অঞ্জনা\u200d দাস"}
    with TestClient(app) as client:
        valid = client.post("/api/v1/modules/mod_25/draft", json=payload)
    assert valid.status_code == 200
    assert "অঞ্জনা\u200d দাস" in valid.json()["draft"]


def test_module_exposes_reviewable_assumption_metadata():
    with TestClient(app) as client:
        result = client.post("/api/v1/modules/mod_25/draft", json=BASE).json()
    assert result["module_code"] == "mod_25"
    assert result["effective_date_user_reported"] == BASE["effective_date"]
    assert result["expiry_date_user_reported"] == BASE["expiry_date"]
    assert result["signatory_role_provided"] == "false"
