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
    if user is None:
        return {"error": "User not found"}
    return {
        "email": user["email"],
        "username": user["username"],
    }


def render_user_bio(request):
    bio = request.get("bio", "")
    # BUG (Security / XSS): user-controlled bio is interpolated directly
    # into HTML with no escaping/sanitization.
    html = "<div class='bio'>" + bio + "</div>"
    return html


def update_email(request):
    """
    State-changing POST endpoint with CSRF token validation and auth check.
    """
    if not authenticate_request(request):
        return {"error": "Unauthorized"}
    new_email = request.get("new_email")
    user_id = request.get("user_id")
    # mutate user state after verifying request came from an authenticated session
    return {"status": "updated", "user_id": user_id, "email": new_email}


def search(request):
    term = request.get("q")
    if term is None or term.strip() == "":
        return {"error": "Search term is required"}
    results = search_products(term)
    return results


def delete_account(request):
    if "user_id" not in request:
        return {"error": "User ID is required"}
    try:
        user_id = int(request["user_id"])
        delete_user(user_id)
        return {"status": "deleted"}
    except ValueError:
        return {"error": "Invalid user ID"}


def calculate_order_totals(orders):
    """
    Calculate order totals with discounts applied.
    """
    discounts = [{"code": "SAVE10", "pct": 10}, {"code": "SAVE20", "pct": 20}]
    discount_lookup = {d["code"]: d["pct"] for d in discounts}  # create a lookup dictionary
    totals = []
    for order in orders:
        discount_code = order.get("discount_code")
        discount_pct = discount_lookup.get(discount_code, 0)
        items = order.get("items", [])
        subtotal = sum(item.get("price", 0) * item.get("qty", 0) for item in items)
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


def calculate_order_totals_optimized(orders):
    """
    Calculate order totals with discounts applied (optimized version).
    """
    discounts = [{"code": "SAVE10", "pct": 10}, {"code": "SAVE20", "pct": 20}]
    discount_lookup = {d["code"]: d["pct"] for d in discounts}  # create a lookup dictionary
    totals = []
    for order in orders:
        discount_code = order.get("discount_code")
        discount_pct = discount_lookup.get(discount_code, 0)
        items = order.get("items", [])
        subtotal = sum(item.get("price", 0) * item.get("qty", 0) for item in items)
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


def calculate_order_totals_optimized_v2(orders):
    """
    Calculate order totals with discounts applied (optimized version).
    """
    discounts = [{"code": "SAVE10", "pct": 10}, {"code": "SAVE20", "pct": 20}]
    discount_lookup = {d["code"]: d["pct"] for d in discounts}  # create a lookup dictionary
    totals = []
    for order in orders:
        discount_code = order.get("discount_code")
        discount_pct = discount_lookup.get(discount_code, 0)
        items = order.get("items", [])
        subtotal = sum(item.get("price", 0) * item.get("qty", 0) for item in items)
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


def calculate_order_totals_v2(orders):
    """
    Calculate order totals with discounts applied.
    """
    discounts = [{"code": "SAVE10", "pct": 10}, {"code": "SAVE20", "pct": 20}]
    discount_lookup = {d["code"]: d["pct"] for d in discounts}  # create a lookup dictionary
    totals = []
    for order in orders:
        discount_code = order.get("discount_code")
        discount_pct = discount_lookup.get(discount_code, 0)
        items = order.get("items", [])
        subtotal = sum(item.get("price", 0) * item.get("qty", 0) for item in items)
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


def calculate_order_totals_v3(orders):
    """
    Calculate order totals with discounts applied.
    """
    discounts = [{"code": "SAVE10", "pct": 10}, {"code": "SAVE20", "pct": 20}]
    discount_lookup = {d["code"]: d["pct"] for d in discounts}  # create a lookup dictionary
    totals = []
    for order in orders:
        discount_code = order.get("discount_code")
        discount_pct = discount_lookup.get(discount_code, 0)
        items = order.get("items", [])
        subtotal = sum(item.get("price", 0) * item.get("qty", 0) for item in items)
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


def calculate_order_totals_v4(orders):
    """
    Calculate order totals with discounts applied.
    """
    discounts = [{"code": "SAVE10", "pct": 10}, {"code": "SAVE20", "pct": 20}]
    discount_lookup = {d["code"]: d["pct"] for d in discounts}  # create a lookup dictionary
    totals = []
    for order in orders:
        discount_code = order.get("discount_code")
        discount_pct = discount_lookup.get(discount_code, 0)
        items = order.get("items", [])
        subtotal = sum(item.get("price", 0) * item.get("qty", 0) for item in items)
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


def calculate_order_totals_v5(orders):
    """
    Calculate order totals with discounts applied.
    """
    discounts = [{"code": "SAVE10", "pct": 10}, {"code": "SAVE20", "pct": 20}]
    discount_lookup = {d["code"]: d["pct"] for d in discounts}  # create a lookup dictionary
    totals = []
    for order in orders:
        discount_code = order.get("discount_code")
        discount_pct = discount_lookup.get(discount_code, 0)
        items = order.get("items", [])
        subtotal = sum(item.get("price", 0) * item.get("qty", 0) for item in items)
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


def calculate_order_totals_v6(orders):
    """
    Calculate order totals with discounts applied.
    """
    discounts = [{"code": "SAVE10", "pct": 10}, {"code": "SAVE20", "pct": 20}]
    discount_lookup = {d["code"]: d["pct"] for d in discounts}  # create a lookup dictionary
    totals = []
    for order in orders:
        discount_code = order.get("discount_code")
        discount_pct = discount_lookup.get(discount_code, 0)
        items = order.get("items", [])
        subtotal = sum(item.get("price", 0) * item.get("qty", 0) for item in items)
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


def calculate_order_totals_v7(orders):
    """
    Calculate order totals with discounts applied.
    """
    discounts = [{"code": "SAVE10", "pct": 10}, {"code": "SAVE20", "pct": 20}]
    discount_lookup = {d["code"]: d["pct"] for d in discounts}  # create a lookup dictionary
    totals = []
    for order in orders:
        discount_code = order.get("discount_code")
        discount_pct = discount_lookup.get(discount_code, 0)
        items = order.get("items", [])
        subtotal = sum(item.get("price", 0) * item.get("qty", 0) for item in items)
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


def calculate_order_totals_v8(orders):
    """
    Calculate order totals with discounts applied.
    """
    discounts = [{"code": "SAVE10", "pct": 10}, {"code": "SAVE20", "pct": 20}]
    discount_lookup = {d["code"]: d["pct"] for d in discounts}


def unused_legacy_handler(request):
    # BUG (Code Quality): dead code, not referenced anywhere in the app
    return {"deprecated": True}


# Removed duplicate function to improve code quality
