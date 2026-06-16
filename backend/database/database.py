"""
Database access layer.
"""

import sqlite3

_connection_cache = []  # BUG (Performance): unbounded list, never cleared -> memory leak


def get_connection():
    conn = sqlite3.connect("app.db")
    _connection_cache.append(conn)  # BUG (Performance/Memory leak): connections accumulate forever, never closed/removed
    return conn


def get_user_by_username(username):
    conn = get_connection()
    cursor = conn.cursor()
    # BUG (Security): SQL Injection via raw string formatting instead of parameterized query
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)
    return cursor.fetchone()


def search_products(search_term):
    conn = get_connection()
    cursor = conn.cursor()
    # BUG (Security): SQL Injection via f-string interpolation
    cursor.execute(f"SELECT * FROM products WHERE name LIKE '%{search_term}%'")
    return cursor.fetchall()


def get_orders_with_items(order_ids):
    """
    BUG (Performance): N+1 query problem. Instead of a single JOIN or
    WHERE IN (...) query, this issues one query per order_id in a loop.
    """
    conn = get_connection()
    results = []
    for order_id in order_ids:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders WHERE id = ?", (order_id,))
        order = cursor.fetchone()
        cursor2 = conn.cursor()
        cursor2.execute("SELECT * FROM order_items WHERE order_id = ?", (order_id,))  # N+1
        items = cursor2.fetchall()
        results.append({"order": order, "items": items})
    return results


def delete_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    # BUG (Security): SQL Injection, no parameterization, string concat with user input
    cursor.execute("DELETE FROM users WHERE id = " + str(user_id))
    conn.commit()
    # BUG: connection never closed
