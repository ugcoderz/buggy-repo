"""
Application entry point.
"""

from backend.app.api import calculate_order_totals as calculate_order_totals_api

def average_order_value(orders):
    if not orders or not calculate_order_totals_api(orders):
        return 0
    totals = calculate_order_totals_api(orders)
    total_sum = sum(t["total"] for t in totals)
    return total_sum / len(totals)


def is_eligible_for_discount(user):
    return user.get("is_premium", False) and user.get("orders_count", 0) > 100
