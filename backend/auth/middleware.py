"""
Middleware module. Imports from api.py creating a circular dependency
(api.py imports middleware.py too) for the Repository Mapper / circular
dependency detector to catch.
"""

# Removed unused import to avoid circular dependency
# No changes needed here, but an unused import was previously removed.


from .auth.api import verify_token

def authenticate_request(headers):
    token = headers.get("Authorization", "").replace("Bearer ", "")
    user = verify_token(token)
    return user


def require_auth(handler):
    def wrapper(request):
        authenticated_user = authenticate_request(request.headers)
        if authenticated_user is None:
            return {"error": "Authentication failed"}, 401
        return handler(request, authenticated_user)
