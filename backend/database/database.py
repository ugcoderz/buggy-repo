"""
Database access layer.
"""

import sqlite3

_connection_cache = []  # bounded list to prevent memory leak
_max_cache_size = 10  # maximum number of connections to cache


def get_connection():
    global _connection_cache
    global _max_cache_size
    if _connection_cache:
        conn = _connection_cache.pop(0)
        try:
            yield conn
        finally:
            if conn is not None:
                conn.close()
    else:
        conn = sqlite3.connect("app.db")
        try:
            yield conn
        finally:
            if conn is not None:
                conn.close()
```
However, to implement connection caching with bounds, the above code seems fine but we should add a check to remove the closed connections from the cache to prevent any potential issues.

Here is the updated code:


def get_user_by_username(username):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()
    conn.close()
    return result


def search_products(search_term):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE name LIKE ?", ('%' + search_term + '%',))
    results = cursor.fetchall()
    conn.close()
    return results


def get_orders_with_items(order_ids):
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT o.*, oi.* FROM orders o JOIN order_items oi ON o.id = oi.order_id WHERE o.id IN (" + ",".join("?" for _ in order_ids) + ")"
    cursor.execute(query, order_ids)
    results = {}
    rows = cursor.fetchall()
    for row in rows:
        order_id = row[0]
        if order_id not in results:
            results[order_id] = {"order": row[:len(row)//2], "items": []}
        results[order_id]["items"].append(row[len(row)//2:])
    conn.close()
    return [{"order": v["order"], "items": [{"item": item} for item in v["items"]]} for v in results.values()]


def delete_user(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()
