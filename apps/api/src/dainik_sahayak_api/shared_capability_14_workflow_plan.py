from dataclasses import dataclass


@dataclass(frozen=True)
class WorkflowStep:
    step_id: str
    service_id: str
    action: str
    depends_on: tuple[str, ...] = ()
    consequential: bool = False


def plan_multi_service_workflow(steps: list[WorkflowStep], *, authorised_services: set[str],
                                confirmed_step_ids: set[str] | None = None) -> dict:
    """Validate and plan a workflow; never executes steps or treats AI intent as consent."""
    if not isinstance(steps, list) or not 1 <= len(steps) <= 50:
        raise ValueError("Workflow must contain 1 to 50 steps.")
    confirmed = set() if confirmed_step_ids is None else confirmed_step_ids
    by_id = {}
    for step in steps:
        if (not isinstance(step, WorkflowStep)
                or not isinstance(step.step_id, str) or not step.step_id.strip()
                or not isinstance(step.service_id, str) or not step.service_id.strip()
                or not isinstance(step.action, str) or not step.action.strip()
                or not isinstance(step.depends_on, tuple)
                or not isinstance(step.consequential, bool)):

            raise ValueError("Every workflow step must have valid identifiers and an action.")
        if step.step_id in by_id:
            raise ValueError("Workflow step identifiers must be unique.")
        if step.service_id not in authorised_services:
            raise PermissionError("Workflow includes a service without current authorisation.")
        by_id[step.step_id] = step
    if not isinstance(confirmed, set) or any(not isinstance(item, str) for item in confirmed):
        raise ValueError("Confirmed step identifiers must be a set of strings.")
    if confirmed - set(by_id):
        raise ValueError("Confirmation references an unknown workflow step.")
    for step in steps:
        if any(not isinstance(dep, str) for dep in step.depends_on):
            raise ValueError("Workflow dependencies must be string identifiers.")
        if len(set(step.depends_on)) != len(step.depends_on):
            raise ValueError("A step cannot repeat dependencies.")
        if step.step_id in step.depends_on or any(dep not in by_id for dep in step.depends_on):
            raise ValueError("Workflow dependency is missing or self-referential.")
    ordered, temporary, permanent = [], set(), set()

    def visit(step_id):
        if step_id in temporary:
            raise ValueError("Workflow dependencies contain a cycle.")
        if step_id in permanent:
            return
        temporary.add(step_id)
        for dependency in by_id[step_id].depends_on:
            visit(dependency)
        temporary.remove(step_id)
        permanent.add(step_id)
        ordered.append(by_id[step_id])

    for step in steps:
        visit(step.step_id)
    planned = []
    for step in ordered:
        needs_confirmation = step.consequential
        planned.append({"step_id": step.step_id, "service_id": step.service_id, "action": step.action,
                        "depends_on": list(step.depends_on),
                        "status": "awaiting_explicit_confirmation" if needs_confirmation and step.step_id not in confirmed else "planned_only",
                        "confirmation_valid": bool(needs_confirmation and step.step_id in confirmed)})
    return {"steps": planned, "execution_started": False, "authorization_checked": True,
            "notice": "Planning only. Every consequential action still requires exact-payload review and fresh user confirmation at execution time."}
