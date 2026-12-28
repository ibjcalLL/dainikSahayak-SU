from datetime import date
from decimal import Decimal, ROUND_HALF_UP
import re
import unicodedata
from typing import Literal
from uuid import UUID

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

router = APIRouter(prefix="/api/v1/modules/mod_37", tags=["mod_37-family-budget-expense-manager"])

Money = Decimal


def _clean_label(value: str) -> str:
    cleaned = unicodedata.normalize("NFC", value).strip()
    if not cleaned:
        raise ValueError("Enter non-blank text.")
    if any(
        unicodedata.category(char) in {"Cc", "Cs"}
        or (unicodedata.category(char) == "Cf" and char not in {"\u200c", "\u200d"})
        for char in cleaned
    ):
        raise ValueError("Control characters are not allowed.")
    return cleaned


def _money_text(value: Money) -> str:
    return format(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), ".2f")


class CategoryBudget(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    category: str = Field(min_length=1, max_length=60)
    limit: Money = Field(gt=0, max_digits=12, decimal_places=2)

    @field_validator("limit", mode="before")
    @classmethod
    def require_decimal_string(cls, value):
        if not isinstance(value, str):
            raise ValueError("Budget limits must be supplied as decimal strings.")
        return value

    @field_validator("category")
    @classmethod
    def clean_category(cls, value: str) -> str:
        return _clean_label(value)


class BudgetEntry(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    entry_id: UUID
    entry_type: Literal["income", "expense"]
    amount: Money = Field(gt=0, max_digits=12, decimal_places=2)
    transaction_date: date
    category: str = Field(min_length=1, max_length=60)
    source_type: Literal["user_entered", "imported"]
    description: str | None = Field(default=None, max_length=160)

    @field_validator("amount", mode="before")
    @classmethod
    def require_decimal_string(cls, value):
        if not isinstance(value, str):
            raise ValueError("Entry amounts must be supplied as decimal strings.")
        return value

    @field_validator("category")
    @classmethod
    def clean_category(cls, value: str) -> str:
        return _clean_label(value)

    @field_validator("description")
    @classmethod
    def clean_description(cls, value: str | None) -> str | None:
        return _clean_label(value) if value is not None else None


class FamilyBudgetPreviewRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    currency: str = Field(pattern=r"^[A-Z]{3}$")
    period_start: date
    period_end: date
    category_budgets: list[CategoryBudget] = Field(min_length=1, max_length=50)
    entries: list[BudgetEntry] = Field(default_factory=list, max_length=500)

    @field_validator("currency")
    @classmethod
    def validate_currency(cls, value: str) -> str:
        if not re.fullmatch(r"[A-Z]{3}", value):
            raise ValueError("Use a three-letter uppercase currency code.")
        return value

    @model_validator(mode="after")
    def validate_period_and_unique_records(self):
        if self.period_end < self.period_start:
            raise ValueError("period_end must not precede period_start.")
        categories = [item.category.casefold() for item in self.category_budgets]
        if len(categories) != len(set(categories)):
            raise ValueError("Budget categories must be unique.")
        entry_ids = [item.entry_id for item in self.entries]
        if len(entry_ids) != len(set(entry_ids)):
            raise ValueError("Entry IDs must be unique.")
        allowed = set(categories)
        for entry in self.entries:
            if not self.period_start <= entry.transaction_date <= self.period_end:
                raise ValueError("Every entry date must fall within the selected budget period.")
            if entry.category.casefold() not in allowed:
                raise ValueError("Every entry category must have a matching budget category.")
        return self


@router.post("/preview")
def preview_family_budget(payload: FamilyBudgetPreviewRequest) -> dict:
    """Calculate a request-only preview; no household financial record is stored or shared."""
    limits = {item.category.casefold(): item for item in payload.category_budgets}
    expense_totals = {key: Decimal("0.00") for key in limits}
    income_total = Decimal("0.00")
    expense_total = Decimal("0.00")
    imported_count = 0

    for entry in payload.entries:
        if entry.source_type == "imported":
            imported_count += 1
        if entry.entry_type == "income":
            income_total += entry.amount
        else:
            expense_total += entry.amount
            expense_totals[entry.category.casefold()] += entry.amount

    category_results = []
    for key, budget in limits.items():
        spent = expense_totals[key]
        variance = budget.limit - spent
        category_results.append({
            "category": budget.category,
            "budget_limit": _money_text(budget.limit),
            "expense_total": _money_text(spent),
            "remaining": _money_text(variance),
            "over_budget": variance < 0,
        })

    return {
        "module_code": "mod_37",
        "module_name": "Family Budget & Expense Manager",
        "period": {
            "start": payload.period_start.isoformat(),
            "end": payload.period_end.isoformat(),
        },
        "currency": payload.currency,
        "summary": {
            "income_total": _money_text(income_total),
            "expense_total": _money_text(expense_total),
            "net_total": _money_text(income_total - expense_total),
            "entry_count": len(payload.entries),
            "imported_entry_count": imported_count,
        },
        "category_summaries": category_results,
        "provenance": {
            "all_entries_user_supplied": True,
            "imported_entries_independently_verified": False,
            "provider_or_bank_connection": "not_connected",
        },
        "persistence": "not_saved",
        "sharing": "not_available",
        "export": "not_available",
        "notice": (
            "Calculation preview only. Values are supplied by the requester and are not bank-verified. "
            "No records are stored, synced, shared, exported or sent to a provider. "
            "This is not banking, payment, credit, investment or tax advice. "
            "Review all entries and category assignments before relying on this preview."
        ),
    }
