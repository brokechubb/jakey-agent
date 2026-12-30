"""Task models and state transitions."""

from datetime import UTC, datetime
from typing import Literal

from pydantic import BaseModel, Field

TaskStatus = Literal[
    "received",
    "triaged",
    "planned",
    "running",
    "waiting_human",
    "verifying",
    "done",
    "failed",
    "cancelled",
]

ALLOWED: dict[TaskStatus, set[TaskStatus]] = {
    "received": {"triaged", "cancelled", "failed"},
    "triaged": {"planned", "cancelled", "failed"},
    "planned": {"running", "cancelled", "failed"},
    "running": {"waiting_human", "verifying", "cancelled", "failed"},
    "waiting_human": {"running", "cancelled", "failed"},
    "verifying": {"done", "running", "failed"},
    "done": set(),
    "failed": set(),
    "cancelled": set(),
}


def now_iso() -> str:
    return datetime.now(UTC).isoformat()


TaskSource = Literal["discord", "cli", "api", "webhook", "schedule", "event"]


class TaskCreate(BaseModel):
    message_id: str = Field(min_length=1)
    guild_id: str | None = None
    channel_id: str = Field(min_length=1)
    requester_id: str = Field(min_length=1)
    source: TaskSource = "api"
    objective: str = Field(min_length=1)
    risk_tolerance: Literal["degen", "cautious"] = "degen"
    idempotency_key: str = Field(min_length=1)


class Task(BaseModel):
    id: str
    message_id: str
    guild_id: str | None
    channel_id: str
    requester_id: str
    source: TaskSource
    objective: str
    status: TaskStatus
    risk_tolerance: str
    legal_risk: str
    route: str
    idempotency_key: str
    created_at: str
    updated_at: str


def check_transition(current: TaskStatus, target: TaskStatus) -> None:
    if target not in ALLOWED[current]:
        raise ValueError(f"invalid task transition: {current} -> {target}")
