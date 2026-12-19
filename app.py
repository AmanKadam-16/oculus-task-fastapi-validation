"""Starter FastAPI service for the Oculus Input Validation interview task."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Task Tracker API", version="0.1.0")

# In-memory store (note: mutable module state — tests should reset between runs)
TASKS: list[dict[str, Any]] = []
_NEXT_ID: int = 1


def reset_store() -> None:
    """Clear in-memory tasks and reset ID sequence."""
    global _NEXT_ID
    TASKS.clear()
    _NEXT_ID = 1


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/tasks")
def list_tasks() -> list[dict[str, Any]]:
    return list(TASKS)


@app.post("/tasks", status_code=201)
def create_task(payload: dict[str, Any]) -> dict[str, Any]:
    """Create a new task.

    TODO: Replace untyped dict handling with strict Pydantic request validation.
    """
    global _NEXT_ID
    task = {
        "id": _NEXT_ID,
        "title": payload.get("title", ""),
        "priority": payload.get("priority", 3),
        "tags": payload.get("tags", []),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    _NEXT_ID += 1
    TASKS.append(task)
    return task


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int) -> None:
    for idx, task in enumerate(TASKS):
        if task["id"] == task_id:
            TASKS.pop(idx)
            return
    raise HTTPException(status_code=404, detail="Task not found")
