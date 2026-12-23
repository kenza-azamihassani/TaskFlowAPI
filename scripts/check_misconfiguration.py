from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

assert client.get("/docs").status_code == 404
assert client.get("/redoc").status_code == 404
assert client.get("/openapi.json").status_code == 404
assert client.get("/health").status_code == 200

print("PASS: Documentation disabled in production")
print("PASS: API remains operational")