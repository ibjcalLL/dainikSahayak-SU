import pytest

from dainik_sahayak_api.metrics_policy import sanitize_metric_labels


def test_allowlisted_metric_and_bounded_labels_are_preserved():
    assert sanitize_metric_labels(
        "module_workflow_total",
        {"module_code": "mod_03", "outcome": "success", "environment": "test"},
    ) == {"module_code": "mod_03", "outcome": "success", "environment": "test"}


@pytest.mark.parametrize("metric", ["", "users_by_email", "api_request_total{user=1}", None])
def test_unknown_metric_names_are_rejected(metric):
    with pytest.raises(ValueError, match="metric name"):
        sanitize_metric_labels(metric, {})


@pytest.mark.parametrize("labels", [
    {"user_id": "user-123"},
    {"route_code": "https://example.com/path"},
    {"reason_code": "customer email person@example.com"},
    {"module_code": "mod_9999"},
    {"environment": "prod"},
    {"outcome": "approved"},
])
def test_unknown_or_high_cardinality_labels_are_rejected(labels):
    with pytest.raises(ValueError):
        sanitize_metric_labels("module_workflow_total", labels)


def test_metric_label_count_is_bounded():
    with pytest.raises(ValueError, match="bounded mapping"):
        sanitize_metric_labels("api_request_total", {f"label_{i}": "x" for i in range(10)})
