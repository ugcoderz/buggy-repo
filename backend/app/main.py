"""
Application entry point.
"""

from .api import calculate_order_totals


def average_order_value(orders):
    totals = calculate_order_totals(orders)
    total_sum = sum(t["total"] for t in totals)
    # BUG (Functional): missing edge case, no check for empty orders list,
    # ZeroDivisionError when len(totals) == 0
    return total_sum / len(totals)


def is_eligible_for_discount(user):
    # BUG (Functional / Incorrect condition): uses assignment-like logic
    # error; intended "and" but uses "or", granting discount too broadly
    return user.get("is_premium") or user.get("orders_count") > 100 or True  # always True, condition broken
