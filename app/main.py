from typing import Dict, List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="CI/CD Demo Service", version="0.1.0")

tasks_db: List[Dict[str, object]] = []


class TaskCreate(BaseModel):
    title: str


def add_numbers(a: int, b: int) -> int:
    return a + b


@app.get("/health")
def health_check() -> Dict[str, str]:
    return {"status": "ok"}


@app.get("/tasks")
def list_tasks() -> List[Dict[str, object]]:
    return tasks_db


@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate) -> Dict[str, object]:
    title = task.title.strip()
    if not title:
        raise HTTPException(status_code=400, detail="Task title cannot be empty")
    item = {"id": len(tasks_db) + 1, "title": title, "done": False}
    tasks_db.append(item)
    return item
