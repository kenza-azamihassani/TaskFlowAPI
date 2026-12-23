from unittest.mock import Mock
from fastapi import HTTPException
from app.main import find_user_task

db = Mock()
user = Mock(id=1)
db.query.return_value.filter.return_value.first.return_value = None

try:
    find_user_task(1, db, user)
except HTTPException as error:
    assert error.status_code == 404
    print("PASS: Task not accessible")
else:
    raise AssertionError("Ownership check failed")