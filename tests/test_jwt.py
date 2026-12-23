from datetime import datetime, timedelta, timezone
import jwt
import pytest

from app.auth import SECRET_KEY, ALGORITHM


def test_expired_jwt_is_rejected():
    payload = {
        "sub": "1",
        "exp": datetime.now(timezone.utc) - timedelta(minutes=5)
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    with pytest.raises(jwt.ExpiredSignatureError):
        jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

def test_api_rejects_expired_jwt():
    from fastapi.testclient import TestClient
    from app.main import app

    client = TestClient(app)

    token = jwt.encode(
        {
            "sub": "1",
            "exp": datetime.now(timezone.utc) - timedelta(minutes=5)
        },
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    response = client.get(
        "/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 401
