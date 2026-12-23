from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_task_requires_authentication():
    response = client.post(
        "/tasks",
        json={"title": "Academic test"}
    )
    assert response.status_code == 401


def test_update_task_requires_authentication():
    response = client.patch(
        "/tasks/1",
        json={"completed": True}
    )
    assert response.status_code == 401


def test_delete_task_requires_authentication():
    response = client.delete("/tasks/1")
    assert response.status_code == 401


def test_register_rejects_invalid_input():
    response = client.post(
        "/register",
        json={
            "username": "a",
            "password": "123"
        }
    )
    assert response.status_code == 422