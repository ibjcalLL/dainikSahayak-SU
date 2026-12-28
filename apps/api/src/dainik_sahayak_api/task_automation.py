"""Deterministic, preview-only task automation proposals."""
from datetime import datetime, timezone
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/platform/task-automation", tags=["sr03-20-task-automation"])

class AutomationTask(BaseModel):
    model_config = ConfigDict(extra="forbid")
    task_id: int = Field(ge=0)
    title: str = Field(min_length=1, max_length=160)
    due_at: datetime
    completed: bool = False

    @field_validator("due_at")
    @classmethod
    def require_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Task due_at must include a timezone.")
        return value

class AutomationRule(BaseModel):
    model_config = ConfigDict(extra="forbid")
    rule_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
    enabled: bool = True
    window_minutes: int = Field(ge=1, le=10080)
    action: Literal["suggest_reminder"] = "suggest_reminder"

class AutomationPreviewRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tasks: list[AutomationTask] = Field(max_length=200)
    rules: list[AutomationRule] = Field(max_length=50)
    now: datetime | None = None

    @field_validator("now")
    @classmethod
    def require_timezone_for_now(cls, value: datetime | None) -> datetime | None:
        if value is not None and (value.tzinfo is None or value.utcoffset() is None):
            raise ValueError("Preview time must include a timezone.")
        return value

    @field_validator("tasks")
    @classmethod
    def require_unique_task_ids(cls, value: list[AutomationTask]) -> list[AutomationTask]:
        ids = [task.task_id for task in value]
        if len(ids) != len(set(ids)):
            raise ValueError("Task identifiers must be unique.")
        return value

    @field_validator("rules")
    @classmethod
    def require_unique_rule_ids(cls, value: list[AutomationRule]) -> list[AutomationRule]:
        ids = [rule.rule_id for rule in value]
        if len(ids) != len(set(ids)):
            raise ValueError("Rule identifiers must be unique.")
        return value

@router.post("/preview")
def preview_task_automation(payload: AutomationPreviewRequest) -> dict[str, object]:
    now = payload.now or datetime.now(timezone.utc)
    now_utc = now.astimezone(timezone.utc)
    proposals: list[dict[str, object]] = []
    for task in payload.tasks:
        if task.completed:
            continue
        due = task.due_at.astimezone(timezone.utc)
        minutes_until_due = (due - now_utc).total_seconds() / 60
        for rule in payload.rules:
            if rule.enabled and 0 <= minutes_until_due <= rule.window_minutes:
                proposals.append({
                    "rule_id": rule.rule_id,
                    "task_id": task.task_id,
                    "task_title": task.title,
                    "due_at": due.isoformat(),
                    "action": "suggest_reminder",
                })
    return {
        "capability_id": "SR03-20",
        "proposals": proposals,
        "proposal_count": len(proposals),
        "execution": "not_executed",
        "scheduling": "not_configured",
        "persistence": "not_saved",
        "notice": "Preview only. No notification is scheduled or delivered and no task is modified.",
    }
