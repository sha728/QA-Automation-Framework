from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)
DB_NAME = "database.db"


# -------------------- DB UTILS --------------------
def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            item TEXT,
            quantity INTEGER,
            status TEXT,
            created_at TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()


# -------------------- API ENDPOINTS --------------------

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "UP"}), 200


@app.route("/register", methods=["POST"])
def register_user():
    data = request.json

    if not data or "username" not in data or "password" not in data:
        return jsonify({"error": "Invalid payload"}), 400

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users (username, password, created_at) VALUES (?, ?, ?)",
            (data["username"], data["password"], datetime.utcnow())
        )

        conn.commit()
        conn.close()
        return jsonify({"message": "User registered successfully"}), 201

    except sqlite3.IntegrityError:
        return jsonify({"error": "User already exists"}), 409


@app.route("/login", methods=["POST"])
def login():
    data = request.json

    if not data:
        return jsonify({"error": "Invalid payload"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (data.get("username"), data.get("password"))
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        return jsonify({"message": "Login successful"}), 200
    else:
        return jsonify({"error": "Invalid credentials"}), 401


@app.route("/order", methods=["POST"])
def place_order():
    data = request.json

    required_fields = {"username", "item", "quantity"}
    if not data or not required_fields.issubset(data):
        return jsonify({"error": "Invalid payload"}), 400
        # Quantity validation (FIX for defect)
    if data["quantity"] <= 0:
        return jsonify({"error": "Invalid quantity"}), 400


    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM users WHERE username=?", (data["username"],))
    user = cursor.fetchone()

    if not user:
        conn.close()
        return jsonify({"error": "User not found"}), 404

    cursor.execute(
        """
        INSERT INTO orders (user_id, item, quantity, status, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (user["id"], data["item"], data["quantity"], "CREATED", datetime.utcnow())
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Order placed successfully"}), 201


@app.route("/orders/<username>", methods=["GET"])
def get_orders(username):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT o.id, o.item, o.quantity, o.status
        FROM orders o
        JOIN users u ON o.user_id = u.id
        WHERE u.username = ?
    """, (username,))

    orders = cursor.fetchall()
    conn.close()

    return jsonify([dict(order) for order in orders]), 200


# -------------------- MAIN --------------------
if __name__ == "__main__":
    init_db()
    app.run(debug=False)
