"""
Test suite. Contains:
- one test that fails outright (wrong assertion)
- one test that would crash due to the None-access bug in api.py
- one test that passes, as a control
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from backend.auth.auth import hash_password, check_password
from backend.app.main import is_eligible_for_discount


def test_password_hash_roundtrip_control():
    # control test, should pass
    hashed = hash_password("hunter2")
    assert check_password("hunter2", hashed) is True


def test_discount_eligibility_should_respect_premium_flag():
    # BUG-EXPOSING TEST: this will fail because is_eligible_for_discount
    # always returns True regardless of input due to the broken condition
    user = {"is_premium": False, "orders_count": 0}
    assert is_eligible_for_discount(user) is False


def test_intentionally_wrong_assertion():
    # BUG: this assertion is just wrong on purpose
    assert 2 + 2 == 5


def test_get_user_profile_crashes_on_missing_user():
    from backend.app.api import get_user_profile
    # BUG-EXPOSING TEST: get_user_by_username returns None for unknown
    # users, and get_user_profile does user["email"] with no None check,
    # so this should raise TypeError
    import pytest
    with pytest.raises(TypeError):
        get_user_profile({"username": "does_not_exist_12345"})
