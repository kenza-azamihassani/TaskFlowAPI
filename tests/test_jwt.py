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
