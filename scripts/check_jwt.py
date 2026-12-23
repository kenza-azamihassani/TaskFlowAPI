import jwt
from app.auth import (
    create_access_token,
    SECRET_KEY,
    ALGORITHM
)

token = create_access_token(1)

payload = jwt.decode(
    token,
    SECRET_KEY,
    algorithms=[ALGORITHM],
    options={"require": ["sub", "exp"]}
)

assert payload["sub"] == "1"
assert "exp" in payload

print("PASS: JWT contains an expiration date")
print("PASS: JWT signature verified")