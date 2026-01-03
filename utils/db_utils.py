import sqlite3

DB_PATH = "database.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def fetch_user(username):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, username FROM users WHERE username = ?",
        (username,)
    )
    result = cursor.fetchone()
    conn.close()
    return result


def fetch_orders_for_user(username):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT o.item, o.quantity, o.status
        FROM orders o
        JOIN users u ON o.user_id = u.id
        WHERE u.username = ?
    """, (username,))

    results = cursor.fetchall()
    conn.close()
    return results
