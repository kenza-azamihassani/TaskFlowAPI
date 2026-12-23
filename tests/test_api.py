from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_database_health():
    response = client.get("/health/db")
    assert response.status_code == 200


def test_profile_without_token():
    response = client.get("/me")
    assert response.status_code == 401


def test_tasks_without_token():
    response = client.get("/tasks")
    assert response.status_code == 401
