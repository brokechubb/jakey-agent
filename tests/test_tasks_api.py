from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from jakey_agent.api.app import create_app


@pytest.fixture
def client(tmp_path: Path) -> Iterator[TestClient]:
    with TestClient(create_app(tmp_path / "tasks.db")) as test_client:
        yield test_client


def payload(message_id: str = "msg_1", source: str = "api") -> dict[str, str]:
    return {
        "message_id": message_id,
        "guild_id": "guild_1",
        "channel_id": "channel_1",
        "requester_id": "user_1",
        "source": source,
        "objective": "Find the current fees and report them.",
        "idempotency_key": f"key_{message_id}",
    }


def test_create_and_get(client: TestClient) -> None:
    response = client.post("/tasks", json=payload())

    assert response.status_code == 201
    task = response.json()
    assert task["status"] == "received"
    assert client.get(f"/tasks/{task['id']}").json()["objective"] == payload()["objective"]


def test_source_recorded(client: TestClient) -> None:
    task = client.post("/tasks", json=payload("msg_cli", "cli")).json()

    assert task["source"] == "cli"


def test_duplicate_webhook_returns_existing(client: TestClient) -> None:
    first = client.post("/tasks", json=payload("delivery_1", "webhook"))
    second = client.post("/tasks", json=payload("delivery_1", "webhook"))

    assert first.status_code == 201
    assert second.status_code == 200
    assert first.json()["id"] == second.json()["id"]


def test_duplicate_message_returns_existing(client: TestClient) -> None:
    first = client.post("/tasks", json=payload())
    second = client.post("/tasks", json=payload())

    assert first.status_code == 201
    assert second.status_code == 200
    assert first.json()["id"] == second.json()["id"]


def test_valid_transition(client: TestClient) -> None:
    task_id = client.post("/tasks", json=payload()).json()["id"]

    response = client.post(f"/tasks/{task_id}/status", params={"target": "triaged"})

    assert response.status_code == 200
    assert response.json()["status"] == "triaged"


def test_invalid_transition(client: TestClient) -> None:
    task_id = client.post("/tasks", json=payload()).json()["id"]

    response = client.post(f"/tasks/{task_id}/status", params={"target": "done"})

    assert response.status_code == 409


def test_missing_task(client: TestClient) -> None:
    assert client.get("/tasks/task_nope").status_code == 404
