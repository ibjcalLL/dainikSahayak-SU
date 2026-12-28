"""User-controlled dashboard layout validation.

This endpoint validates a proposed layout only. It does not persist preferences,
rank users, infer sensitive traits, or expose another account's dashboard.
"""
from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field, field_validator

router = APIRouter(prefix="/api/v1/platform/dashboard", tags=["sr03-19-dashboard-personalization"])

WidgetId = Literal[
    "tasks", "reminders", "recent_activity", "service_shortcuts",
    "saved_drafts", "help", "weather_summary", "budget_summary",
]

class DashboardLayoutRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    widgets: list[WidgetId] = Field(min_length=1, max_length=8)
    hidden_widgets: list[WidgetId] = Field(default_factory=list, max_length=8)
    compact_mode: bool = False

    @field_validator("widgets", "hidden_widgets")
    @classmethod
    def require_unique_widgets(cls, value: list[WidgetId]) -> list[WidgetId]:
        if len(value) != len(set(value)):
            raise ValueError("Dashboard widget identifiers must be unique.")
        return value

    @field_validator("hidden_widgets")
    @classmethod
    def prevent_visible_hidden_overlap(cls, value: list[WidgetId], info):
        visible = info.data.get("widgets", [])
        if set(value).intersection(visible):
            raise ValueError("A widget cannot be both visible and hidden.")
        return value

@router.post("/layout/validate")
def validate_dashboard_layout(payload: DashboardLayoutRequest) -> dict[str, object]:
    return {
        "capability_id": "SR03-19",
        "layout": {
            "widgets": payload.widgets,
            "hidden_widgets": payload.hidden_widgets,
            "compact_mode": payload.compact_mode,
        },
        "personalisation": "user_selected",
        "persistence": "not_saved",
        "cross_account_access": "not_available",
        "notice": "Preview only. Save and cross-device synchronisation are not provided by this endpoint.",
    }
