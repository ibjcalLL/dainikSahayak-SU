from fastapi import FastAPI
from fastapi.testclient import TestClient

from dainik_sahayak_api.modules.salary_slip_preview import router

app = FastAPI()
app.include_router(router)


def test_salary_slip_preview_calculates_itemised_gross_deductions_and_net():
    with TestClient(app) as client:
        response = client.post("/api/v1/modules/mod_09/preview", json={
            "employee_label": "Worker A", "pay_period_start": "2026-12-01", "pay_period_end": "2026-12-31",
            "earnings": [{"label": "Basic", "amount_inr": "20000.00"}, {"label": "Allowance", "amount_inr": "2500.00"}],
            "deductions": [{"label": "Advance", "amount_inr": "1000.00"}],
        })
    assert response.status_code == 200
    data = response.json()
    assert data["gross_earnings_inr"] == "22500.00"
    assert data["total_deductions_inr"] == "1000.00"
    assert data["net_pay_inr"] == "21500.00"
    assert data["payment_status"] == "not_verified"
    assert data["persisted"] is False


def test_salary_slip_rejects_duplicate_components_and_excess_deductions():
    with TestClient(app) as client:
        duplicate = client.post("/api/v1/modules/mod_09/preview", json={
            "employee_label": "A", "pay_period_start": "2026-12-01", "pay_period_end": "2026-12-31",
            "earnings": [{"label": "Basic", "amount_inr": "100.00"}],
            "deductions": [{"label": " basic ", "amount_inr": "10.00"}],
        })
        excess = client.post("/api/v1/modules/mod_09/preview", json={
            "employee_label": "A", "pay_period_start": "2026-12-01", "pay_period_end": "2026-12-31",
            "earnings": [{"label": "Basic", "amount_inr": "100.00"}],
            "deductions": [{"label": "Deduction", "amount_inr": "101.00"}],
        })
    assert duplicate.status_code == 422
    assert excess.status_code == 422
