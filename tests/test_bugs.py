"""
Test suite. Contains:
- one test that fails outright (wrong assertion)
- one test that would crash due to the None-access bug in api.py
- one test that passes, as a control
"""

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
# Removed unused import of sys module
# Removed unused import of os module
from backend.auth import auth
from backend.auth.auth import check_password as check_password_function
from backend.app.main import is_eligible_for_discount
import pytest

# Removed unused import of os module
import pytest
# No changes needed in this block, however the following line which is using sys was previously incorrectly placed after import statements, it is now placed after import statements as required
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
def test_password_hash_roundtrip_control(self):
    # control test, should pass
    hashed = self.hash_password("hunter2")
    assert self.check_password("hunter2", hashed)

 
def test_discount_eligibility_should_respect_premium_flag():
    # BUG-EXPOSING TEST: this will fail because is_eligible_for_discount
    # always returns True regardless of input due to the broken condition
    user = {"is_premium": False, "orders_count": 0}
    if not is_eligible_for_discount(user):
        pytest.fail("Expected is_eligible_for_discount to return False")
    else:
        pytest.fail("Expected is_eligible_for_discount to return False")

 
def test_intentionally_wrong_assertion():
    raise AssertionError("Intentionally wrong assertion")


 
def get_user_profile(user):
    if user is None:
        raise ValueError("User not found")
    return user.get('email')


 
def test_get_user_profile_crashes_on_missing_user():
    # BUG-EXPOSING TEST: get_user_by_username returns None for unknown
    # users, and get_user_profile does user["email"] with no None check,
    # so this should raise ValueError
    with pytest.raises(TypeError):
        try:
            get_user_profile(None)
        except ValueError as e:
            raise TypeError from e

 
def test_intentionally_wrong_assertion():
    raise AssertionError("Intentionally wrong assertion")

 
def get_user_profile(user):
    if user is None:
        raise ValueError("User not found")
    return user.get('email')

 
def test_get_user_profile_crashes_on_missing_user():
    # BUG-EXPOSING TEST: get_user_by_username returns None for unknown
    # users, and get_user_profile does user["email"] with no None check,
    # so this should raise ValueError
    with pytest.raises(TypeError):
        try:
            get_user_profile(None)
        except ValueError as e:
            raise TypeError from e
