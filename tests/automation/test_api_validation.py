from utils.api_client import post


def test_register_invalid_payload():
    response = post("/register", {})

    assert response.status_code == 400


def test_order_invalid_user():
    payload = {
        "username": "ghost_user",
        "item": "Phone",
        "quantity": 1
    }

    response = post("/order", payload)

    assert response.status_code == 404
