from datetime import date
from decimal import Decimal, ROUND_HALF_UP
import unicodedata
from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_09", tags=["mod_09-salary-slip"])


def _label(value: str) -> str:
    value = unicodedata.normalize("NFC", value).strip()
    if not value or any(unicodedata.category(c) in {"Cc", "Cs"} for c in value):
        raise ValueError("Enter a valid non-blank label without control characters.")
    return value


class PayComponent(BaseModel):
    model_config = ConfigDict(extra="forbid")
    label: str = Field(min_length=1, max_length=80)
    amount_inr: Decimal = Field(gt=0, max_digits=12, decimal_places=2)

    @field_validator("amount_inr", mode="before")
    @classmethod
    def decimal_string_only(cls, value):
        if not isinstance(value, str):
            raise ValueError("Amounts must be decimal strings.")
        return value

    @field_validator("label")
    @classmethod
    def clean_label(cls, value):
        return _label(value)


class SalarySlipPreviewRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    employee_label: str = Field(min_length=1, max_length=120)
    pay_period_start: date
    pay_period_end: date
    earnings: list[PayComponent] = Field(min_length=1, max_length=30)
    deductions: list[PayComponent] = Field(default_factory=list, max_length=30)

    @field_validator("employee_label")
    @classmethod
    def clean_employee(cls, value):
        return _label(value)

    @model_validator(mode="after")
    def validate_period_and_components(self):
        if self.pay_period_end < self.pay_period_start:
            raise ValueError("Pay period end must not precede its start.")
        labels = [c.label.casefold() for c in self.earnings + self.deductions]
        if len(labels) != len(set(labels)):
            raise ValueError("Component labels must be unique across earnings and deductions.")
        gross = sum((c.amount_inr for c in self.earnings), Decimal("0.00"))
        deductions = sum((c.amount_inr for c in self.deductions), Decimal("0.00"))
        if deductions > gross:
            raise ValueError("Total deductions cannot exceed gross earnings.")
        return self


@router.post("/preview")
def preview_salary_slip(payload: SalarySlipPreviewRequest) -> dict:
    gross = sum((c.amount_inr for c in payload.earnings), Decimal("0.00"))
    deductions = sum((c.amount_inr for c in payload.deductions), Decimal("0.00"))
    net = (gross - deductions).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    money = lambda value: format(value.quantize(Decimal("0.01")), ".2f")
    return {
        "module_code": "mod_09",
        "employee_label": payload.employee_label,
        "pay_period": {"start": payload.pay_period_start.isoformat(), "end": payload.pay_period_end.isoformat()},
        "earnings": [{"label": c.label, "amount_inr": money(c.amount_inr)} for c in payload.earnings],
        "deductions": [{"label": c.label, "amount_inr": money(c.amount_inr)} for c in payload.deductions],
        "gross_earnings_inr": money(gross),
        "total_deductions_inr": money(deductions),
        "net_pay_inr": money(net),
        "statement_status": "draft_preview",
        "payment_status": "not_verified",
        "persisted": False,
        "notice": "Calculation preview only. No payroll is paid and no statutory deduction or compliance determination is made.",
    }
