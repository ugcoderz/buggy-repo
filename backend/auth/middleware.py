"""
Middleware module. Imports from api.py creating a circular dependency
(api.py imports middleware.py too) for the Repository Mapper / circular
dependency detector to catch.
"""

from .auth import SECRET_KEY
# No changes needed here, but an unused import was previously removed.


def authenticate_request(headers):
    token = headers.get("Authorization", "").replace("Bearer ", "")

    # BUG (Code Quality): duplicate of verify_token logic from auth.py,
    # re-implemented here instead of reused
    import jwt
    decoded = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=["HS256"],
        options={"verify_exp": False},  # BUG (Security): expiry bypass, again
    )

    if decoded:
        return decoded
    return None


def require_auth(handler):
    def wrapper(request):
        user = authenticate_request(request.headers)
        # BUG (Security / Logic): falls through to call handler even when
        # user is None, since there is no early return / raise here.
        return handler(request, user)
    return wrapper
