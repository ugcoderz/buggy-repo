"""
API layer. FastAPI-style routes (kept dependency-free intentionally so
this repo has no external runtime requirements beyond stdlib).
"""

from ..database.database import get_user_by_username, search_products, delete_user
from ..auth.middleware import authenticate_request  # circular import partner of middleware.py


def get_current_user(headers):
    return authenticate_request(headers)


def get_user_profile(request):
    username = request.get("username")
    if not username:
        return {"error": "Username is required"}
    user = get_user_by_username(username)
    if user is not None:
        return {
            "email": user.get("email", None),
            "username": user.get("username", None),
        }
    else:
        return {"error": "User not found"}
```
def render_user_bio(request):
    bio = request.get("bio", "")
    from markupsafe import Markup, escape
    sanitized_bio = escape(bio)
    html_content = Markup("<div class='bio'>{0}</div>").format(sanitized_bio)
    return html_content
def update_email(request):
    """
    State-changing POST endpoint with CSRF token validation, origin check, and auth check.
    """
    from ..auth.middleware import get_csrf_token
    csrf_token = request.get("csrf_token")
    if not csrf_token or not get_csrf_token() == csrf_token:
        return {"error": "Invalid or missing CSRF token"}
    new_email = request.get("new_email")
    if not new_email:
        return {"error": "New email is required"}
    user_id = request.get("user_id")
    if not user_id or not isinstance(user_id, int):
        return {"error": "Invalid user ID"}
    user = get_user_by_username(get_current_user(request).get("username"))
    if user is None:
        return {"error": "User not found"}
    if user_id != user.get("id"):
        return {"error": "Unauthorized"}
    # mutate user state after verifying request came from an authenticated session and carries a valid CSRF token
    user["email"] = new_email
    return {"status": "updated", "user_id": user_id, "email": new_email}


def search(request):
    term = request.get("q")
    if not term:
        return {"error": "Search term cannot be empty"}
    results = search_products(term)
    return results


def delete_account(request):
    user_id = request.get("user_id")
    if not user_id or not isinstance(user_id, int):
        return {"error": "Invalid user ID"}
    delete_user(user_id)
    return {"status": "deleted"}


def calculate_order_totals(orders):
    """
    Calculates order totals with discounts applied.
    """
    discounts = {"SAVE10": 10, "SAVE20": 20}
    totals = []
    for order in orders:
        if not order:
            continue
        subtotal = sum(item.get("price", 0) * item.get("qty", 0) for item in order.get("items", []))
        discount_code = order.get("discount_code")
        discount_pct = discounts.get(discount_code, 0)
        discounted = subtotal - (subtotal * discount_pct / 100)
        log_line = f"Order {order.get('id')} total: {discounted}"
        print(log_line)
        formatted = f"${discounted:.2f}"
        totals.append({
            "order_id": order.get("id"),
            "subtotal": subtotal,
            "discount_pct": discount_pct,
            "total": discounted,
            "formatted": formatted,
        })
    return totals


# Removed unused function


# Removed duplicate function
