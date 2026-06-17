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
import os
SECRET_KEY = os.environ.get('JWT_SECRET_KEY')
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

```
def hash_password(password: str) -> str:
    import hashlib
    salt = os.urandom(16)
    hashed_password = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return salt.hex() + ':' + hashed_password.hex()

def check_password(password: str, hashed: str) -> bool:
    # Split the stored hash into salt and hashed password
    salt_hex, stored_hash = hashed.split(':')
    salt = bytes.fromhex(salt_hex)
    # Hash the provided password with the same salt
    new_hash = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    # Compare the new hash with the stored hash
    return new_hash.hex() == stored_hash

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
