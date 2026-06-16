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
    # BUG (Functional / Null Pointer): user can be None if not found,
    # but code accesses user["email"] directly without a None check.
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
```python
def calculate_order_totals(orders):
    """
    Calculate order totals with discounts applied.
    """
    discounts = {"SAVE10": 10, "SAVE20": 20}
    discount_lookup = {code: discount for code, discount in discounts.items()}
    order_ids = [order.get("id") for order in orders]
    query = Order.query.options(joinedload(Order.items), selectinload(Order.discount_code)).filter(Order.id.in_(order_ids))
    db_orders = query.all()
    db_orders_dict = {order.id: order for order in db_orders}
    totals = []
    for order in orders:
        db_order = db_orders_dict.get(order.get("id"))
        if db_order:
            subtotal = sum(item.price * item.qty for item in db_order.items)
            discount_pct = discount_lookup.get(getattr(db_order, 'discount_code', None), 0)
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
