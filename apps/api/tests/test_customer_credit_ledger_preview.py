from pydantic import ValidationError
import pytest

from dainik_sahayak_api.modules.customer_credit_ledger_preview import (
    CreditLedgerPreviewRequest,
    preview_credit_ledger,
)


def test_credit_ledger_preview_uses_decimal_arithmetic_and_returns_running_balances():
    payload = CreditLedgerPreviewRequest.model_validate(
        {
            "customer_alias": "Local customer",
            "entries": [
                {"entry_type": "credit", "amount_inr": "100.10", "entry_date": "2026-12-29"},
                {"entry_type": "repayment", "amount_inr": "25.05", "entry_date": "2026-12-29"},
                {"entry_type": "credit", "amount_inr": "10.00", "entry_date": "2026-12-30"},
            ],
        }
    )

    result = preview_credit_ledger(payload)

    assert result["valid"] is True
    assert result["total_credit_inr"] == "110.10"
    assert result["total_repayment_inr"] == "25.05"
    assert result["outstanding_balance_inr"] == "85.05"
    assert [item["running_balance_inr"] for item in result["history"]] == [
        "100.10",
        "75.05",
        "85.05",
    ]
    assert result["persistence"] == "not_saved"
    assert result["reminder_status"] == "not_sent"


def test_credit_ledger_preview_fails_closed_when_repayment_exceeds_balance():
    payload = CreditLedgerPreviewRequest.model_validate(
        {
            "customer_alias": "Local customer",
            "entries": [
                {"entry_type": "credit", "amount_inr": "20.00", "entry_date": "2026-12-29"},
                {"entry_type": "repayment", "amount_inr": "20.01", "entry_date": "2026-12-29"},
            ],
        }
    )

    result = preview_credit_ledger(payload)

    assert result["valid"] is False
    assert result["error_code"] == "repayment_exceeds_outstanding_balance"
    assert result["entry_index"] == 2
    assert result["persistence"] == "not_saved"
    assert "history" not in result


@pytest.mark.parametrize("amount", ["0", "-0.01", "10000000000.00", "1.001"])
def test_credit_ledger_preview_rejects_non_positive_or_out_of_contract_amounts(amount):
    with pytest.raises(ValidationError):
        CreditLedgerPreviewRequest.model_validate(
            {
                "customer_alias": "Local customer",
                "entries": [
                    {"entry_type": "credit", "amount_inr": amount, "entry_date": "2026-12-29"}
                ],
            }
        )


def test_credit_ledger_preview_rejects_unexpected_fields_and_excessive_history():
    entry = {"entry_type": "credit", "amount_inr": "1.00", "entry_date": "2026-12-29"}
    with pytest.raises(ValidationError):
        CreditLedgerPreviewRequest.model_validate(
            {"customer_alias": "Local customer", "entries": [entry], "persist": True}
        )
    with pytest.raises(ValidationError):
        CreditLedgerPreviewRequest.model_validate(
            {"customer_alias": "Local customer", "entries": [entry] * 501}
        )
