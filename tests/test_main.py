from fastapi.testclient import TestClient

from app.main import add_numbers, app, tasks_db

client = TestClient(app)


def setup_function() -> None:
    tasks_db.clear()


def test_add_numbers() -> None:
    assert add_numbers(2, 3) == 5
    assert add_numbers(-1, 1) == 0


def test_health_check() -> None:
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_create_and_list_tasks() -> None:
    create_resp = client.post("/tasks", json={"title": "Learn Jenkins Day 1"})
    assert create_resp.status_code == 201
    assert create_resp.json()["title"] == "Learn Jenkins Day 1"

    list_resp = client.get("/tasks")
    assert list_resp.status_code == 200
    assert len(list_resp.json()) == 1


def test_create_empty_task_rejected() -> None:
    resp = client.post("/tasks", json={"title": "   "})
    assert resp.status_code == 400
