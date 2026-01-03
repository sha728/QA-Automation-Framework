from utils.api_client import post
from utils.db_utils import fetch_user, fetch_orders_for_user


def test_user_persisted_in_database():
    username = "sql_user"
    password = "sqlpass123"

    post("/register", {"username": username, "password": password})

    user = fetch_user(username)

    assert user is not None
    assert user[1] == username


def test_order_persisted_in_database():
    username = "sql_user"

    post("/order", {
        "username": username,
        "item": "Keyboard",
        "quantity": 2
    })

    orders = fetch_orders_for_user(username)

    assert len(orders) >= 1
    assert orders[-1][0] == "Keyboard"
    assert orders[-1][1] == 2
    assert orders[-1][2] == "CREATED"
