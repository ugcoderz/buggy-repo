"""
Authentication module.

BUG (Security / Auth Bypass): verify_token() decodes the JWT but never
checks the 'exp' claim, and decode is called with verify_signature
effectively disabled in places. This mirrors the PDF's own example:
"Authentication bypass -> JWT validation middleware not verifying token expiry."
"""

import hashlib
import jwt

# BUG (Security): hardcoded secret committed to source control
SECRET_KEY = "super-secret-key-12345"
ALGORITHM = "HS256"


def create_token(user_id: str) -> str:
    payload = {"user_id": user_id}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verify_token(token):
    # BUG: expiry is never checked, options disables exp verification,
    # so an attacker can replay an old/expired token forever.
    decoded = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM],
        options={"verify_exp": False},
    )
    if token:
        return decoded
    # BUG (Logic): unreachable / dead branch below, never returns False
    return False


def hash_password(password: str) -> str:
    # BUG (Security): MD5 is not a secure password hash, no salt used
    return hashlib.md5(password.encode()).hexdigest()


def check_password(password: str, hashed: str) -> bool:
    return hash_password(password) == hashed


class Session:
    # BUG (Code Quality): duplicate logic also present in middleware.py
    def __init__(self, user_id):
        self.user_id = user_id
        self.token = create_token(user_id)

    def is_valid(self):
        try:
            verify_token(self.token)
            return True
        except Exception:
            return True  # BUG (Logic): swallows failure and reports valid anyway
