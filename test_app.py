"""Baseline tests for the Task Tracker FastAPI starter repo."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app import app, reset_store

client = TestClient(app)


@pytest.fixture(autouse=True)
def _clean_store() -> None:
    reset_store()


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_tasks_starts_empty() -> None:
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []


def test_create_valid_task() -> None:
    response = client.post(
        "/tasks",
        json={"title": "Implement request validation", "priority": 2, "tags": ["backend"]},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["title"] == "Implement request validation"
    assert body["priority"] == 2
    assert body["tags"] == ["backend"]
