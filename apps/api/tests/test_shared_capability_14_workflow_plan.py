import pytest

from dainik_sahayak_api.shared_capability_14_workflow_plan import WorkflowStep, plan_multi_service_workflow


def test_workflow_plan_orders_dependencies_and_marks_consequential_step_for_confirmation():
    steps = [
        WorkflowStep("pay", "payments", "transfer", ("review",), True),
        WorkflowStep("review", "documents", "show_preview"),
    ]
    result = plan_multi_service_workflow(steps, authorised_services={"payments", "documents"})
    assert [item["step_id"] for item in result["steps"]] == ["review", "pay"]
    assert result["steps"][1]["status"] == "awaiting_explicit_confirmation"
    assert result["execution_started"] is False


def test_workflow_rejects_unauthorised_services_and_dependency_cycles():
    with pytest.raises(PermissionError):
        plan_multi_service_workflow([WorkflowStep("a", "private", "read")], authorised_services=set())
    with pytest.raises(ValueError):
        plan_multi_service_workflow([
            WorkflowStep("a", "x", "read", ("b",)), WorkflowStep("b", "x", "read", ("a",)),
        ], authorised_services={"x"})


def test_explicit_confirmation_is_recorded_but_does_not_execute():
    result = plan_multi_service_workflow(
        [WorkflowStep("submit", "forms", "submit", consequential=True)],
        authorised_services={"forms"}, confirmed_step_ids={"submit"},
    )
    assert result["steps"][0]["confirmation_valid"] is True
    assert result["execution_started"] is False


def test_workflow_rejects_unknown_confirmation_and_non_string_step_identifiers():
    with pytest.raises(ValueError, match="unknown workflow step"):
        plan_multi_service_workflow([WorkflowStep("review", "docs", "read")], authorised_services={"docs"}, confirmed_step_ids={"ghost"})
    with pytest.raises(ValueError, match="valid identifiers"):
        plan_multi_service_workflow([WorkflowStep(7, "docs", "read")], authorised_services={"docs"})


def test_workflow_rejects_empty_non_set_confirmation_container():
    with pytest.raises(ValueError, match="set of strings"):
        plan_multi_service_workflow([WorkflowStep("review", "docs", "read")], authorised_services={"docs"}, confirmed_step_ids=[])
