"""
Task API — a small in-memory CRUD API built with FastAPI.

FlyRank Internship · Backend Track · Week 2 · Assignment A1

Run:
    pip install fastapi uvicorn
    uvicorn main:app --reload

Then open:
    http://localhost:8000/         (API description)
    http://localhost:8000/health   (health check)
    http://localhost:8000/docs     (Swagger UI)
"""

from typing import Optional, List
from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Task API",
    version="1.0",
    description="A small in-memory to-do list API — create, read, update and delete tasks.",
)


# ---------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------

class Task(BaseModel):
    id: int
    title: str
    done: bool = False


class TaskCreate(BaseModel):
    # Optional here on purpose: we want a missing title to hit our own
    # 400 handler below instead of FastAPI's automatic 422.
    title: Optional[str] = Field(None, description="Title of the task")


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None


def seed_tasks() -> List[dict]:
    return [
        {"id": 1, "title": "Buy milk", "done": False},
        {"id": 2, "title": "Write README", "done": False},
        {"id": 3, "title": "Learn FastAPI", "done": True},
    ]


tasks: List[dict] = seed_tasks()
next_id: int = 4


# ---------------------------------------------------------------------------
# Stage 1 — root & health
# ---------------------------------------------------------------------------

@app.get("/", summary="API description")
def read_root():
    """Describes the API and lists its main endpoints."""
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"],
    }


@app.get("/health", summary="Health check")
def health():
    """Used to check that the server is alive."""
    return {"status": "ok"}


# ---------------------------------------------------------------------------
# Stage 2 — Read
# ---------------------------------------------------------------------------

@app.get("/tasks", summary="List tasks (with optional filter/search)")
def list_tasks(done: Optional[bool] = None, search: Optional[str] = None):
    """
    List all tasks.

    - `done`: filter by completion status, e.g. /tasks?done=true
    - `search`: only tasks whose title contains this text, e.g. /tasks?search=milk
    """
    result = tasks
    if done is not None:
        result = [t for t in result if t["done"] == done]
    if search:
        needle = search.lower()
        result = [t for t in result if needle in t["title"].lower()]
    return result


@app.get("/tasks/{task_id}", summary="Get a single task")
def get_task(task_id: int):
    for t in tasks:
        if t["id"] == task_id:
            return t
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")


# ---------------------------------------------------------------------------
# Stage 3 — Create
# ---------------------------------------------------------------------------

@app.post("/tasks", status_code=status.HTTP_201_CREATED, summary="Create a task")
def create_task(payload: TaskCreate):
    global next_id
    title = payload.title.strip() if payload.title else ""
    if not title:
        raise HTTPException(status_code=400, detail="title is required and cannot be empty")

    new_task = {"id": next_id, "title": title, "done": False}
    tasks.append(new_task)
    next_id += 1
    return new_task


# ---------------------------------------------------------------------------
# Stage 4 — Update & Delete
# ---------------------------------------------------------------------------

@app.put("/tasks/{task_id}", summary="Update a task")
def update_task(task_id: int, payload: TaskUpdate):
    for t in tasks:
        if t["id"] == task_id:
            if payload.title is not None:
                title = payload.title.strip()
                if not title:
                    raise HTTPException(status_code=400, detail="title cannot be empty")
                t["title"] = title
            if payload.done is not None:
                t["done"] = payload.done
            if payload.title is None and payload.done is None:
                raise HTTPException(status_code=400, detail="provide title and/or done to update")
            return t
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete a task")
def delete_task(task_id: int):
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            tasks.pop(i)
            return Response(status_code=status.HTTP_204_NO_CONTENT)
    raise HTTPException(status_code=404, detail=f"Task {task_id} not found")


# ---------------------------------------------------------------------------
# Extras
# ---------------------------------------------------------------------------

@app.get("/stats", summary="Task stats")
def stats():
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    return {"total": total, "done": done, "open": total - done}


@app.post("/reset", summary="Reset to the 3 seed tasks")
def reset():
    global tasks, next_id
    tasks = seed_tasks()
    next_id = 4
    return {"status": "reset", "tasks": tasks}
