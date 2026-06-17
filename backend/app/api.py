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
    BUG (Security / CSRF): state-changing POST endpoint with no CSRF
    token validation, no origin check, and no auth check before mutating
    user state.
    """
    new_email = request.get("new_email")
    user_id = request.get("user_id")
    # directly mutates without verifying request came from an authenticated
    # session or carries a valid CSRF token
    return {"status": "updated", "user_id": user_id, "email": new_email}


def search(request):
    term = request.get("q")
    # BUG (Functional): missing edge case, no check for None/empty term,
    # will raise downstream or return wrong results for empty queries
    results = search_products(term)
    return results


def delete_account(request):
    # BUG (Functional / Broken API): no validation that user_id is present
    # or that it's numeric; will throw an unhandled exception on bad input
    user_id = request["user_id"]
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


def unused_legacy_handler(request):
    # BUG (Code Quality): dead code, not referenced anywhere in the app
    return {"deprecated": True}


def get_user_profile_duplicate(request):
    # BUG (Code Quality): duplicate of get_user_profile with same null bug
    username = request.get("username")
    user = get_user_by_username(username)
    return {
        "email": user["email"],
        "username": user["username"],
    }
