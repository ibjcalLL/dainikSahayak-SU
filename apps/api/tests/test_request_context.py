import pytest

from dainik_sahayak_api.request_context import resolve_request_id


@pytest.mark.parametrize("candidate", [
    "req-123", "trace_ABC.9", "a", "0" * 64,
])
def test_valid_request_ids_are_preserved(candidate):
    assert resolve_request_id(candidate) == (candidate, False)


@pytest.mark.parametrize("candidate", [
    "", "has space", "x" * 65, "line\nbreak", "bad/segment", "বাংলা-id", None, 42,
])
def test_invalid_request_ids_are_replaced(candidate):
    request_id, generated = resolve_request_id(candidate)
    assert generated
    assert len(request_id) == 32
    assert all(character in "0123456789abcdef" for character in request_id)


def test_missing_or_invalid_ids_get_distinct_random_values():
    first, _ = resolve_request_id(None)
    second, _ = resolve_request_id(None)
    assert first != second


def test_request_id_context_restores_previous_value_after_nested_binding():
    from dainik_sahayak_api.request_context import (
        get_current_request_id, reset_current_request_id, set_current_request_id,
    )

    assert get_current_request_id() is None
    outer = set_current_request_id("req-outer")
    try:
        assert get_current_request_id() == "req-outer"
        inner = set_current_request_id("req-inner")
        try:
            assert get_current_request_id() == "req-inner"
        finally:
            reset_current_request_id(inner)
        assert get_current_request_id() == "req-outer"
    finally:
        reset_current_request_id(outer)
    assert get_current_request_id() is None


def test_request_id_log_filter_never_exposes_unbound_request_data():
    import logging
    from dainik_sahayak_api.request_context import RequestIdLogFilter

    record = logging.LogRecord("test", logging.INFO, __file__, 1, "safe event", (), None)
    assert RequestIdLogFilter().filter(record)
    assert record.request_id == "-"
